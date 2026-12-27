"""Rebuild the candidate index from the archived CSVs. No keyword exclusions."""
import csv, re
from collections import Counter, defaultdict

def read(name):
    with open(name+'.csv',encoding='utf-8') as f:
        return list(csv.DictReader(f))

hits=read('results')+read('extra')
counts=Counter(r['query'] for r in hits)
for q in read('queries')+read('extra_queries'):
    assert counts[q['query']]==int(q['retrieved'])
meta={r['pmid']:r for r in read('pubmed')}
pilot={r['pmid']:r['record'] for r in read('../records')}
bydoi=defaultdict(set)
for pm,r in meta.items():
    if r['doi']:bydoi[r['doi']].add(pm)
for r in hits:
    if r['source']=='MED' and r['doi']:bydoi[r['doi'].lower()].add(r['accession'])
index={}
empty=0
for r in hits:
    src,x,d=r['source'],r['accession'],r['doi'].lower()
    if not x and not d:
        empty+=1
        continue
    pm=x if src=='MED' else next(iter(bydoi[d])) if d and len(bydoi[d])==1 else ''
    m=meta.get(pm,{})
    key='PMID:'+pm if pm else 'DOI:'+d if d else src+':'+x
    row=index.setdefault(key,[key,m.get('language',''),m.get('year','') or r.get('year',''),m.get('doi','') or d,pilot.get(pm,''),[],m.get('title','') or r['title']])
    row[5].append(r['query']+'#'+r['rank'])
    if not row[6]:row[6]=r['title']
with open('candidates.csv','w',encoding='utf-8') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['key','language','year','doi','pilot','hits','title'])
    for r in index.values():out.writerow(r[:5]+[' '.join(r[5]),r[6]])
print('Hits, unresolved, duplicate occurrences, keys, pilot links:',len(hits),empty,len(hits)-empty-len(index),len(index),sum(bool(r[4]) for r in index.values()))
print('Missing titles',sum(not r[6] for r in index.values()),'DOIs with multiple PMIDs',sum(len(v)>1 for v in bydoi.values()))
print('Languages',Counter(r[1] for r in index.values()).most_common(10))
print('MED metadata',len(meta))
print('Unlinked pilot',set(pilot)-{x[5:] for x in index if x.startswith('PMID:')})
print('Web hits',len(read('web')))
print('No accession',Counter(r['query'] for r in hits if not r['accession']))
print('Unresolved EFetch IDs',set(r['accession'] for r in hits if r['source']=='MED')-set(meta))
