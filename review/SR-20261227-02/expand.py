"""Supplement Cyrillic searches using PubMed language indexing and trace citations."""
from retrieve import get,terms
import csv,time
from concurrent.futures import ThreadPoolExecutor

def search(tag):
    records=[]
    count=None
    status='complete'
    try:
        if tag in ('rus','ukr'):
            q='(Chernobyl[tiab] OR Chornobyl[tiab] OR "Chernobyl Nuclear Accident"[mh]) AND '+tag+'[la]'
            d=get(tag,'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',dict(db='pubmed',term=q,retmax=9999,retmode='json'))['esearchresult']
            count=int(d['count'])
            records=[('MED',x,'','') for x in d['idlist']]
            time.sleep(0.5)
        else:
            pm,kind=tag.split('-')
            q='https://www.ebi.ac.uk/europepmc/webservices/rest/MED/'+pm+'/'+kind
            d=get(tag,q,dict(format='json',pageSize=100,page=1))
            count=int(d['hitCount'])
            for r in d[kind[:-1]+'List'][kind[:-1]]:
                records.append((r.get('source'),r.get('id'),r.get('doi'),r.get('title')))
            if count>100:
                for page in range(2,(count+99)//100+1):
                    d=get(tag,q,dict(format="json",pageSize=100,page=page))
                    for r in d[kind[:-1]+"List"][kind[:-1]]:
                        records.append((r.get("source"),r.get("id"),r.get("doi"),r.get("title")))
        if count!=len(records):
            status='first page'
    except Exception as e:
        status=str(e)
    print(tag,count,len(records),status,flush=True)
    return (tag,q,count,len(records),status),records

with ThreadPoolExecutor(3) as pool:
    tasks=[pool.submit(search,pm+'-'+k) for pm in ('21406336','16628547','24811728') for k in ('citations','references')]
    runs=[search('rus'),search('ukr')]+[t.result() for t in tasks]
with open('extra.csv','w') as f,open('extra_queries.csv','w') as g:
    a,b=csv.writer(f,lineterminator='\n'),csv.writer(g,lineterminator='\n')
    a.writerow(['query','rank','source','accession','doi','title'])
    b.writerow(['query','expression','reported','retrieved','status'])
    for meta,rows in runs:
        b.writerow(meta)
        for rank,row in enumerate(rows,1):
            a.writerow([meta[0],rank,*row])
