"""Run from this directory with Python 3.12. Store source responses outside Git."""
import csv, json, os, re, time, hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

cache = Path(os.environ.get('REVIEW_CACHE','/tmp/sr02'))
cache.mkdir(exist_ok=True)
terms = [
    ('Chernobyl Chornobyl','cancer carcinoma leukemia leukaemia neoplasm* malignan* lymphoma dosimetry deposition'),
    ('Чернобыль* Чернобыл*','рак опухол* лейкоз* смертност* доз*'),
    ('Чорнобиль* Чорнобил*','рак пухлин* лейкем* смертніст* доз*'),
]
def get(key,url,args):
    link = url+'?'+urlencode(args)
    file = cache/(key+'-'+hashlib.sha256(link.encode()).hexdigest()[:12])
    if file.exists():
        return json.loads(file.read_text())
    for attempt in range(2):
        try:
            with urlopen(link,timeout=45) as response:
                data = json.load(response)
            file.write_text(json.dumps(data))
            return data
        except Exception as exc:
            if attempt or getattr(exc,'code',0)==429:
                raise
            time.sleep(2)

def query(source,i):
    tag = source+str(i+1)
    rows, total, status, cursor = [], None, 'complete', '*'
    loc, outcome = terms[i]
    def group(s):
        return '('+' OR '.join(s.split())+')'
    q = group(loc)+' AND '+group(outcome)
    try:
        if source=='PM':
            q = ' AND '.join('('+' OR '.join(w+'[tiab]' for w in s.split())+')' for s in (loc,outcome))
            d = get(tag,'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',
                    dict(db='pubmed',retmode='json',term=q,retmax=9999))['esearchresult']
            total = int(d['count'])
            rows = [('MED',x,'','','') for x in d['idlist']]
            if d.get('warninglist') or d.get('errorlist'):
                print(tag,d.get('warninglist'),d.get('errorlist'),flush=True)
        elif source=='EP':
            q = 'TITLE_ABS:'+group(loc)+' AND TITLE_ABS:'+group(outcome)
            while True:
                d = get(tag,'https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                        dict(query=q,format='json',pageSize=500,cursorMark=cursor))
                total = int(d['hitCount'])
                for r in d['resultList']['result']:
                    rows.append((r['source'],r['id'],r.get('doi'),r.get('title'),r.get('pubYear')))
                if len(rows)>=total or not d.get('nextCursorMark') or cursor==d['nextCursorMark']:
                    break
                cursor=d['nextCursorMark']
        elif source=='OA':
            q = terms[0][0].split()[i]+' cancer'
            d=get(tag,'https://api.openalex.org/works',{'search':q,'per_page':100,'select':'id,doi,title,publication_year,ids'})
            total=d['meta']['count']
            for r in d['results']:
                pm=(r.get('ids',{}).get('pmid') or '').rstrip('/').split('/')[-1]
                rows.append(('MED' if pm else 'OA',pm or r['id'].split('/')[-1],r.get('doi'),r['title'],r['publication_year']))
        else:
            q = terms[0][0].split()[i]+' cancer'
            d=get(tag,'https://api.crossref.org/works',{'query.title':q,'rows':100,'select':'DOI,title,published'})['message']
            total=d['total-results']
            for r in d['items']:
                rows.append(('DOI',r['DOI'],r['DOI'],(r.get('title') or [''])[0],r.get('published',{}).get('date-parts',[[None]])[0][0]))
        if len(rows)!=total:
            status='ranked subset' if source in ('OA','CR') else 'partial'
    except Exception as exc:
        status=str(exc)[:110]
    print(tag,total,len(rows),status,flush=True)
    return (tag,q,total,len(rows),status),rows

def run(source):
    return [query(source,i) for i in range(3 if source in ('EP','PM') else 2)]

if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        batches=sum(pool.map(run,['PM','EP','CR','OA']),[])
    with open('queries.csv','w') as f,open('results.csv','w') as g:
        log, out=csv.writer(f,lineterminator='\n'),csv.writer(g,lineterminator='\n')
        log.writerow(['query','expression','reported','retrieved','status'])
        out.writerow(['query','rank','source','accession','doi','year','title'])
        for meta,rows in batches:
            log.writerow(meta)
            for rank,(s,x,d,t,y) in enumerate(rows,1):
                out.writerow([meta[0],rank,s,x,(d or '').lower().removeprefix('https://doi.org/'),y,' '.join((t or '').split())])
