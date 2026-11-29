# Adds DeUgarte 2020 arm-level data (full text, Table 3) and records the narrative reports
import csv,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=R+'/data/'
rd=lambda f:list(csv.reader(open(P+f,encoding='utf-8-sig')))
def wr(f,rows): csv.writer(open(P+f,'w',encoding='utf-8-sig',newline='')).writerows(rows)
h=rd('arms.csv')[0]; a=[h]
assert not any(r[0]=='DeUgarte' for r in rd('decisions.csv')), 'already added'
N='skin closure 46 vs fascial closure 24; silo used in 70% and 75%, so the comparator is not fascial closure at the first operation; separate contrast, not in the primary analysis; inborn uncomplicated cases 2015 to 2018'
for out,c,e,note in [('LOS',(27,18,99),(28,15,157),N),('VD',(3,0,11),(1,0,34),N),('FF',(20,12,76),(23,12,151),'age at full feeds; '+N)]:
    r={k:'' for k in h}
    r.update(study='DeUgarte',year=2020,outcome=out,stratum='P',contrast='SKIN_vs_FASC',e_node='SL',c_node='FA',design='NRS',population='simple_only',stat_type='median(range)',source='Table 3',note=note,
             c_n=24.0,c_med=float(c[0]),c_mn=float(c[1]),c_mx=float(c[2]),e_n=46.0,e_med=float(e[0]),e_mn=float(e[1]),e_mx=float(e[2]))
    a.append([r[k] for k in h])
# kept apart from arms.csv so that the simulated Box-Cox conversion of the primary data is unchanged
wr('arms_skin.csv',a)
x=rd('decisions.csv')
x+=[['DeUgarte','2020','31704046','described, not pooled','skin closure against fascial closure mostly after silo placement; the pathway comparison uses the Lusk 2014 cohort'],
    ['Chesley','2015','25776902','narrative','adjusted ratios only; staged silo closure against primary closure with or without sutures'],
    ['Lusk','2014','25487483','narrative','adjusted comparison of centers by routine silo practice'],
    ['Jensen','2009','19528383','narrative','before-and-after introduction of a bedside silo; outcomes by period only']]
wr('decisions.csv',x); print('added',len(a),len(x))
