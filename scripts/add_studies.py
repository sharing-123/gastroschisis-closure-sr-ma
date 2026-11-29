# Adds Singh 2003 and Lin 2021 arm-level data (extracted from the full text, 29 Nov 2026)
import csv,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=R+'/data/'
rd=lambda f:list(csv.reader(open(P+f,encoding='utf-8-sig')))
def wr(f,rows): csv.writer(open(P+f,'w',encoding='utf-8-sig',newline='')).writerows(rows)
a=rd('arms.csv'); h=a[0]
assert not any(r[0] in('Singh','Lin') for r in a), 'already added'
def arm(study,year,out,contrast,c_node,pop,stype,source,note,c,e):
    r={k:'' for k in h}; r.update(study=study,year=year,outcome=out,stratum='M',contrast=contrast,e_node='DC',c_node=c_node,design='NRS',population=pop,stat_type=stype,source=source,note=note)
    r.update({'c_'+k:v for k,v in c.items()}); r.update({'e_'+k:v for k,v in e.items()})
    a.append([r[k] for k in h])
S='primary closure 151 vs delayed silo closure 30'
for o,c,e,src,n in [('SEPSIS',19,5,'Table 3',S),('HERNIA',17,4,'Table 3','abdominal herniation; '+S),
                    ('DEATH',4,3,'Table 4','in-hospital deaths from the case list (post-discharge sudden infant death excluded); Table 3 reports 7 vs 1 and conflicts with Table 4')]:
    arm('Singh',2003,o,'DC_vs_FC','FC','unrestricted','events',src,n,{'n':151.0,'ev':float(c)},{'n':30.0,'ev':float(e)})
L='comparator successful primary closure (37 sutureless, 8 sutured) vs silo after failed primary closure; table header gives 44 and 24 but flow chart and percentages give 45 and 23'
for o,cm,cs,em,es in [('LOS',28.7,10.9,58.3,42.4),('VD',2.5,2.3,8.6,11.7),('FF',23.7,9.9,45.1,29.8)]:
    arm('Lin',2021,o,'DC_vs_TC','TC','unrestricted','mean±SD','Table 2',L,{'n':45.0,'mean':cm,'sd':cs},{'n':23.0,'mean':em,'sd':es})
for o,c,e in [('SEPSIS',0,3),('DEATH',1,0),('NEC',2,4)]:
    arm('Lin',2021,o,'DC_vs_TC','TC','unrestricted','events','Table 2',L,{'n':45.0,'ev':float(c)},{'n':23.0,'ev':float(e)})
wr('arms.csv',a)
d=rd('data.csv'); hd=d[0]
for r in a[1:]:
    q=dict(zip(h,r))
    if q['study'] in('Singh','Lin'):
        ev=q['stat_type']=='events'
        d.append([q['study'],q['year'],q['outcome'],'M','FC' if q['c_node']=='FC' else 'TC',int(float(q['c_n'])),q['c_ev'] if ev else q['c_mean'],'' if ev else q['c_sd'],'DC',int(float(q['e_n'])),q['e_ev'] if ev else q['e_mean'],'' if ev else q['e_sd'],q['stat_type'],q['source'],q['note']])
wr('data.csv',d)
x=rd('decisions.csv')
x+= [['Singh','2003','12682747','pooled binary','FC vs DC; continuous outcomes reported as medians with interquartile range width only'],
     ['Lin','2021','33151349','described, not pooled','comparator mixes sutured and sutureless primary closure; silo used after failed primary closure'],
     ['Gilliam','2021','32920278','narrative','before-and-after feeding protocol, closure subgroups report time from feed initiation to full feeds only']]
wr('decisions.csv',x); print('added',len(a),len(d),len(x))
