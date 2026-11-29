# Fetch and verify references (PubMed efetch + Crossref/DataCite). Output refs.json
import json,re,time,html,csv,os,urllib.request,urllib.parse,difflib,unicodedata,xml.etree.ElementTree as ET
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'refcheck/1.0'}),timeout=40).read()
        except Exception as e:
            err=e; time.sleep(2*(i+1))
    raise err
idx={r['PMID']:r for r in csv.DictReader(open(R+'/data/report_index_first_42.csv',encoding='utf-8-sig'))}
inc={}
for r in idx.values():
    k=r['First author'].split('-Sien')[0]
    if k=='vila': k='Avila'
    inc[k+r['Year']]=(r['PMID'],r['DOI'])
extra_ids={'DeUgarte2020':('31704046','10.1016/j.jpedsurg.2019.09.048'),'Chesley2015':('25776902','10.1016/j.amjsurg.2015.01.012'),'Lusk2014':('25487483','10.1016/j.jpedsurg.2014.09.018'),'Jensen2009':('19528383','10.1001/archsurg.2009.63'),'Campbell2022':('35008114','10.1055/s-0041-1741541'),'Singh2003':('12682747','10.1007/s00383-002-0886-0'),'Lin2021':('33151349','10.1007/s00383-020-04772-3'),'Gilliam2021':('32920278','10.1016/j.jss.2020.07.072'),'Driver2001':('11294264','10.1007/s003830000441'),'Thai2005':('16146253','')}
meth={'feldkamp':'10.1002/bdr2.2306','schuh':'10.1542/peds.2024-068696','bhat':'10.3390/children7120302','petrosyan':'10.1053/j.sempedsurg.2018.08.009',
'kunz':'10.1016/j.jpedsurg.2013.01.020','allin':'10.1371/journal.pone.0116908','youssef':'10.1016/j.jpedsurg.2016.02.010','miyake':'10.1007/s00383-018-4381-7',
'diyaolu':'10.21037/tgh-20-185','rao':'10.1016/j.jpedsurg.2025.162867','prisma':'10.1136/bmj.n71','mcgrath':'10.1177/0962280219889080','wan':'10.1186/1471-2288-14-135',
'robins':'10.1136/bmj.i4919','rob2':'10.1136/bmj.l4898','grade':'10.1136/bmj.39489.470347.AD','schunemann':'10.1016/j.jclinepi.2018.01.012','balduzzi':'10.1136/ebmental-2019-300117',
'hartung':'10.1002/sim.1009','inthout':'10.1136/bmjopen-2015-010247','egger':'10.1136/bmj.315.7109.629','netmeta':'10.18637/jss.v106.i02','rucker':'10.1186/s12874-015-0060-8','metafor':'10.18637/jss.v036.i03'}
items={k:(None,d) for k,d in meth.items()}; items.update(inc); items.update(extra_ids)
def pmid_of(doi):
    j=json.loads(get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term='+urllib.parse.quote(f'"{doi}"[doi]')))
    l=j['esearchresult']['idlist']; return l[0] if len(l)==1 else None
for k,(p,d) in items.items():
    if not p: items[k]=(pmid_of(d),d); time.sleep(.4)
ids=[p for p,d in items.values() if p]
x=ET.fromstring(get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id='+','.join(ids)))
pm={}
for a in x.findall('PubmedArticle'):
    c=a.find('MedlineCitation'); art=c.find('Article'); p=c.findtext('PMID')
    au=[]
    for q in art.findall('AuthorList/Author'):
        if q.findtext('CollectiveName'): au.append(q.findtext('CollectiveName').rstrip('.'))
        else: au.append((q.findtext('LastName','')+' '+q.findtext('Initials','')).strip()+((' '+q.findtext('Suffix')) if q.findtext('Suffix') else ''))
    ji=art.find('Journal/JournalIssue'); y=ji.findtext('PubDate/Year') or (ji.findtext('PubDate/MedlineDate') or '')[:4]
    pg=art.findtext('Pagination/MedlinePgn') or ''
    if not pg:
        for e in art.findall('ELocationID'):
            if e.get('EIdType')=='pii' and not e.text.startswith('S'): pg=e.text
    ids_={i.get('IdType'):i.text for i in a.findall('PubmedData/ArticleIdList/ArticleId')}
    pm[p]=dict(au=au,title=''.join(art.find('ArticleTitle').itertext()).strip(),journal=c.findtext('MedlineJournalInfo/MedlineTA'),jfull=art.findtext('Journal/Title'),
        year=y,vol=ji.findtext('Volume') or '',iss=ji.findtext('Issue') or '',pg=pg,doi=ids_.get('doi'),abstract=' '.join(''.join(t.itertext()) for t in art.findall('Abstract/AbstractText')),
        types=[t.text for t in art.findall('PublicationTypeList/PublicationType')],
        corr=[r.get('RefType') for r in c.findall('CommentsCorrectionsList/CommentsCorrections')])
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',html.unescape(re.sub('<[^>]+>','',s or ''))).encode('ascii','ignore').decode().lower())
out={}
for k,(p,d) in items.items():
    m=pm.get(p); cr=None
    if d:
        try: cr=json.loads(get('https://api.crossref.org/works/'+urllib.parse.quote(d)))['message']
        except Exception as e: cr=None
        time.sleep(.2)
    rec=dict(pmid=p,doi=d or (m or {}).get('doi') or '',pm=m)
    chk=[]
    if cr:
        ct=(cr.get('title') or [''])[0]; ca=(cr.get('author') or [{}])[0].get('family','')
        years={str(cr[f]['date-parts'][0][0]) for f in ('published-print','published-online','issued','published') if f in cr}
        rec['cr']=dict(title=ct,first=ca,years=sorted(years),journal=(cr.get('container-title') or [''])[0],vol=cr.get('volume',''),pg=cr.get('page') or cr.get('article-number',''),
            authors=[(a.get('family',''),a.get('given','')) for a in cr.get('author',[])],update=[u.get('type') for u in cr.get('updated-by',[])])
        if m:
            chk.append(('title',round(difflib.SequenceMatcher(None,norm(ct),norm(m['title'].strip('[].'))).ratio(),2)))
            chk.append(('first_author', any(norm(ca) in norm(a) or norm(a.split()[0]) in norm(ca) for a in [m['au'][0]]) or any(norm(ca) in norm(a) for a in m['au'])))
            chk.append(('year', m['year'] in years)); 
            chk.append(('doi', (m['doi'] or '').lower()==(d or '').lower()))
    rec['check']=chk; rec['crossref']=bool(cr); out[k]=rec
    print(k,p,d,bool(m),bool(cr),chk,rec.get('cr',{}).get('update') or '',[c for c in (m or {}).get('corr',[]) if 'Retract' in c or 'Erratum' in c])
json.dump(out,open(H+'/refs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
