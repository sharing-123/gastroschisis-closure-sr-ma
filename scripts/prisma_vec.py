# PRISMA 2020 flow diagram redrawn as pure vector art at final print size (170 mm wide, text 7.6 to 8 pt)
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,FancyBboxPatch
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
plt.rcParams.update({'pdf.fonttype':42,'font.family':'Arial'})
db={'PubMed':1912,'Scopus':3375,'Cochrane Library':92,'EBSCOhost':1788,'Europe PMC':1941}
hand=[('Paediatrica Indonesiana',1),('Sari Pediatri',1),('Majalah Obstetri dan Ginekologi',1),('Intisari Sains Medis',1),('Medicina (Udayana)',1),('Jurnal e-CliniC',2),('Medical Scope Journal',1),('Jurnal Ilmu Kedokteran',1),('Journal of Neonatal Surgery',21),('Journal of Pediatric Surgery Case Reports',8)]
registers,dup,screened,excl,sought,assessed=50,3146,6012,5874,138,136
not_retrieved=2
r_db={'Wrong population':22,'No comparison of closure strategies':48,'No extractable arm-level data':17}
h_sought=5; h_excl={'No comparison of closure strategies':4,'No extractable arm-level data':1}
included=49
# arithmetic checks
assert sum(db.values())==9108 and sum(n for _,n in hand)==38
assert sum(db.values())+registers-dup==screened and screened-excl==sought==assessed+not_retrieved
assert assessed-sum(r_db.values())==included and h_sought-sum(h_excl.values())==0
W,Ht=170.0,157.0
fig=plt.figure(figsize=(W/25.4,Ht/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(Ht,0); ax.axis('off')
FS,LH=7.7,3.45
texts=[]
def box(x,y,w,h,lines):
    ax.add_patch(Rectangle((x,y),w,h,fc='white',ec='black',lw=.9))
    y0=y+h/2-LH*(len(lines)-1)/2
    for i,l in enumerate(lines):
        texts.append((ax.text(x+1.4,y0+i*LH,l,fontsize=FS,va='center',ha='left'),x,x+w))
def arrow(x1,y1,x2,y2): ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color='black',lw=.8,shrinkA=0,shrinkB=0,mutation_scale=8))
def head(x,w,s):
    ax.add_patch(FancyBboxPatch((x,1),w,7,boxstyle='round,pad=0,rounding_size=1.5',fc='#ffc000',ec='#bf8f00',lw=.9))
    texts.append((ax.text(x+w/2,4.5,s,fontsize=7.8,fontweight='bold',ha='center',va='center'),x,x+w))
def side(y,h,s):
    ax.add_patch(FancyBboxPatch((0.5,y),5.5,h,boxstyle='round,pad=0,rounding_size=1.2',fc='#9dc3e6',ec='black',lw=.8))
    ax.text(3.25,y+h/2,s,rotation=90,fontsize=8,fontweight='bold',ha='center',va='center')
# columns
A,Aw=8,42; B,Bw=54,35; C,Cw=93,35; D,Dw=132,37.5
head(A,B+Bw-A,'Identification of studies via databases and registers')
head(C,D+Dw-C,'Identification of studies via other methods')
top=11; th=45
box(A,top,Aw,th,['Records identified from:',f'Databases (n = {sum(db.values())})']+[f'  • {k} (n = {v})' for k,v in db.items()]+[f'Registers (n = {registers})',f'  • ClinicalTrials.gov (n = {registers})'])
box(B,top,Bw,th,['Records removed','before screening:','  Duplicate records','  removed',f'  (n = {dup})','  Records marked as','  ineligible by','  automation tools','  (n = 0)','  Records removed','  for other reasons','  (n = 0)'])
wide=D+Dw-C
jl=['Records identified from:',f'Hand-searching of 10 journals (n = {sum(n for _,n in hand)})']+[f'  • {k} (n = {v})' for k,v in hand]
box(C,top,wide,th,jl)
arrow(A+Aw,36,B,36)
y2=62; box(A,y2,Aw,14,['Records screened',f'(n = {screened})']); box(B,y2,Bw,14,['Records excluded',f'(n = {excl})']); arrow(A+Aw/2,top+th,A+Aw/2,y2); arrow(A+Aw,y2+7,B,y2+7)
y3=82;
for x,xw,n in ((A,Aw,sought),(C,Cw,h_sought)): box(x,y3,xw,14,['Reports sought for','retrieval',f'(n = {n})'])
for x,xw,n in ((B,Bw,not_retrieved),(D,Dw,0)): box(x,y3,xw,14,['Reports not retrieved',f'(n = {n})'])
arrow(A+Aw/2,y2+14,A+Aw/2,y3); arrow(C+Cw/2,top+th,C+Cw/2,y3); arrow(A+Aw,y3+7,B,y3+7); arrow(C+Cw,y3+7,D,y3+7)
y4=102; eh=33
for x,xw,n in ((A,Aw,assessed),(C,Cw,h_sought)): box(x,y4,xw,14,['Reports assessed for','eligibility',f'(n = {n})'])
box(B,y4,Bw,eh,['Reports excluded:','Wrong population',f'  (n = {r_db["Wrong population"]})','No comparison of','closure strategies',f'  (n = {r_db["No comparison of closure strategies"]})','No extractable','arm-level data',f'  (n = {r_db["No extractable arm-level data"]})'])
box(D,y4,Dw,eh,['Reports excluded:','No comparison of','closure strategies',f'  (n = {h_excl["No comparison of closure strategies"]})','No extractable','arm-level data',f'  (n = {h_excl["No extractable arm-level data"]})'])
arrow(A+Aw/2,y3+14,A+Aw/2,y4); arrow(C+Cw/2,y3+14,C+Cw/2,y4); arrow(A+Aw,y4+7,B,y4+7); arrow(C+Cw,y4+7,D,y4+7)
y5=139; box(A,y5,Aw,17,['Studies included in',f'review (n = {included})','Reports of included',f'studies (n = {included})'])
arrow(A+Aw/2,y4+14,A+Aw/2,y5)
# no report from hand-searching was included, so no arrow joins that column to the included box
side(top,th,'Identification'); side(y2,y4+eh-y2,'Screening'); side(y5,17,'Included')
fig.canvas.draw(); inv=ax.transData.inverted()
for t,x0,x1 in texts:
    bb=t.get_window_extent().transformed(inv)
    assert bb.x0>=x0-.05 and bb.x1<=x1-.4,(t.get_text(),round(bb.x1,1),x1)
fig.savefig(R+'/analysis/figures_build/Figure_PRISMA.pdf'); print('prisma ok')
