# Crop vector figures to content, set final print size, write vector PDF and a PNG above 4K
import fitz,os,sys,glob
from PIL import Image,ImageChops
Image.MAX_IMAGE_PIXELS=None
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
F=R+'/analysis/figures_build'; OUT=R+'/analysis/figures_build'; os.makedirs(OUT,exist_ok=True)
MM=72/25.4
def content_box(page,clip,pad=1.5):
    z=4; pix=page.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    b=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>8 else 0).getbbox()
    return fitz.Rect(clip.x0+b[0]/z-pad,clip.y0+b[1]/z-pad,clip.x0+b[2]/z+pad,clip.y0+b[3]/z+pad)&page.rect
def make(src,name,maxw,maxh,px,clip=None):
    d=fitz.open(src); pg=d[0]; box=content_box(pg,clip or pg.rect)
    wmm=min(maxw,maxh*box.width/box.height); w=wmm*MM; h=w*box.height/box.width
    o=fitz.open(); n=o.new_page(width=w,height=h); n.show_pdf_page(n.rect,d,0,clip=box)
    o.set_metadata({}); o.save(f'{OUT}/{name}.pdf',garbage=4,deflate=True); o.close()
    q=fitz.open(f'{OUT}/{name}.pdf')[0]; s=px/max(q.rect.width,q.rect.height)
    pix=q.get_pixmap(matrix=fitz.Matrix(s,s),alpha=False)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples); dpi=pix.width/(wmm/25.4)
    im.save(f'{OUT}/{name}.png',dpi=(dpi,dpi),optimize=True)
    a=os.path.getsize(f'{OUT}/{name}.pdf')/1e6; b=os.path.getsize(f'{OUT}/{name}.png')/1e6
    fonts=q.parent.get_page_fonts(0,full=True)
    assert a<10 and b<10 and max(im.size)>=px-2,(name,a,b,im.size)
    print(f'{name:34s} {wmm:.0f}x{h/MM:.0f}mm png {im.size[0]}x{im.size[1]} {dpi:.0f}dpi pdf {a:.2f}MB png {b:.2f}MB images_in_pdf={len(q.get_images(full=True))} fonts={len(fonts)}')
main=['Figure_ROBINS_I','forest_LOS_DC_vs_FC','Figure_Harvest_DC_vs_FC','forest_LOS_SL_vs_FC','forest_VD_SL_vs_FC','Figure_Harvest_SL_vs_FC']
make(F+'/Figure_PRISMA.pdf','Figure_1',170,210,7200)
for i,f in enumerate(main,2): make(f'{F}/{f}.pdf',f'Figure_{i}',170,210,7200)
for f in sorted(glob.glob(F+'/*.pdf')):
    n=os.path.basename(f)[:-4]
    if n=='Figure_PRISMA': continue
    make(f,'s_'+n,80 if 'nma_graph' in n else 120 if 'nma_forest' in n else 160,200,4800)
