"""Resolve PubMed titles for the candidate index. Keep abstracts in local cache only."""
from retrieve import cache
import csv,time,hashlib,xml.etree.ElementTree as ET
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
ids=sorted({r['accession'] for name in ('results.csv','extra.csv') for r in csv.DictReader(open(name)) if r['source']=='MED' and r['accession'].isdigit()})
def batch(group):
    key=','.join(group)
    f=cache/(hashlib.sha256(key.encode()).hexdigest()[:15]+'.xml')
    if not f.exists():
        for i in range(2):
            try:
                with urlopen('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id='+key,timeout=55) as a:
                    data=a.read()
                ET.fromstring(data)
                f.write_bytes(data)
                break
            except Exception as e:
                print(str(e),flush=True)
                time.sleep(2)
    if not f.exists():return []
    rows=[]
    for p in ET.parse(f).findall('PubmedArticle'):
        a=p.find('MedlineCitation/Article')
        def field(path):
            return ' '.join(''.join(node.itertext()) for node in a.findall(path)).strip()
        rows.append([p.findtext('MedlineCitation/PMID'),field('Language'),field('Journal/JournalIssue/PubDate/Year'),p.findtext('PubmedData/ArticleIdList/ArticleId[@IdType="doi"]','').lower(),field('ArticleTitle')])
    print(len(rows),flush=True)
    return rows
with ThreadPoolExecutor(2) as pool:
    tasks=[]
    for i in range(0,len(ids),180):
        tasks.append(pool.submit(batch,ids[i:i+180]))
        time.sleep(0.5)
    with open('pubmed.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['pmid','language','year','doi','title'])
        for task in tasks:w.writerows(task.result())
known={r['pmid'] for r in csv.DictReader(open('pubmed.csv'))}
missing=sorted(set(ids)-known)
if missing:
    with open('pubmed.csv','a') as f:
        csv.writer(f,lineterminator='\n').writerows(batch(missing))
