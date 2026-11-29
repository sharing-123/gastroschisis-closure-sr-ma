# ROBINS-I traffic light and summary plot, vector output, from the judgement table
import csv,os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
plt.rcParams.update({'pdf.fonttype':42,'font.family':'Arial'})
rows=list(csv.reader(open(R+'/analysis/ROBINS_I_judgements.csv',encoding='utf-8-sig')))[1:]
assert len(rows)==35
STY={'L':('#1a9641','+','Low'),'M':('#f2e205','−','Moderate'),'S':('#c00000','×','Serious')}
DOM=['Bias due to confounding','Bias in selection of participants','Bias in classification of interventions','Bias due to deviations from intended interventions','Bias due to missing data','Bias in measurement of outcomes','Bias in selection of the reported result']
W,Ht=170.0,214.0   # drawing units equal millimetres at final size
fig=plt.figure(figsize=(W/25.4,Ht/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(Ht,0); ax.axis('off')
def text(x,y,s,size=8,ha='left',**k): ax.text(x,y,s,fontsize=size,ha=ha,va='center',**k)
def mark(x,y,j,r=1.65):
    c,sym,_=STY[j]; ax.add_patch(Circle((x,y),r,fc=c,ec='black',lw=.5))
    text(x,y+.05,sym,8.5,'center',color='black' if j=='M' else 'white',fontweight='bold')
x0,nw,cw,rh,top=24.0,42.0,11.5,4.05,6.5
heads=['D1','D2','D3','D4','D5','D6','D7','Overall']; right=x0+nw+cw*7+14
for i,h in enumerate(heads):
    xc=x0+nw+cw*i+(cw/2 if i<7 else 7); text(xc,top-3,h,8.5,'center',fontweight='bold')
text(x0+1,top-3,'Study',8.5,fontweight='bold')
for k in range(len(rows)+1): ax.plot([x0,right],[top+k*rh]*2,color='#999999',lw=.4)
for xx in [x0,x0+nw]+[x0+nw+cw*i for i in range(1,8)]+[right]: ax.plot([xx,xx],[top,top+rh*len(rows)],color='#999999',lw=.4)
for k,r in enumerate(rows):
    y=top+rh*(k+.5); text(x0+1,y,r[0],8)
    for i,j in enumerate(r[1:]):
        mark(x0+nw+cw*i+(cw/2 if i<7 else 7),y,j)
yk=top+rh*len(rows)+4
for i,d in enumerate(DOM): text(x0,yk+i*3.4,f'D{i+1}  {d}',7.5)
text(134,yk,'Judgment',8,fontweight='bold')
for i,j in enumerate('SML'):
    y=yk+4.2+i*4.4; mark(136,y,j); text(139.5,y,STY[j][2],7.5)
yb=yk+7*3.4+2.5; bx,bw=64.0,100.0
for i,d in enumerate(DOM+['Overall risk of bias']):
    y=yb+i*3.5; text(bx-2,y,d,7.2,'right'); cur=bx
    col=i+1
    for j in 'LMS':
        n=sum(r[col]==j for r in rows); w=bw*n/len(rows)
        if n: ax.add_patch(Rectangle((cur,y-1.3),w,2.6,fc=STY[j][0],ec='black',lw=.5)); cur+=w
ya=yb+8*3.5-1
ax.plot([bx,bx+bw],[ya,ya],color='black',lw=.6)
for p in (0,25,50,75,100):
    ax.plot([bx+bw*p/100]*2,[ya,ya+.8],color='black',lw=.6); text(bx+bw*p/100,ya+2.6,f'{p}%',7.2,'center')
assert ya+4<=Ht,ya
fig.savefig(R+'/analysis/figures_build/Figure_ROBINS_I.pdf'); print('rob ok',round(ya+4,1))
