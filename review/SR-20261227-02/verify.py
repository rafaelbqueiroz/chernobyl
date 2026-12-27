"""Audit archived inputs, identifiers, queue coverage and report arithmetic."""
import csv, hashlib
from pathlib import Path
from collections import Counter

def read(name):
    with open(name+'.csv',encoding='utf-8') as f:
        return list(csv.DictReader(f))

for line in Path('SHA256SUMS').read_text().splitlines():
    expected,name=line.split('  ')
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==expected,name
hits=read('results')+read('extra')
keys=read('candidates')
queue=read('queue')
occ={r['query']+'#'+r['rank'] for r in hits}
linked=[h for r in keys for h in r['hits'].split()]
missing={'16628547-references#'+r['returned_rank'] for r in read('unresolved')}
assert len(occ)==len(hits)==5568
assert len(missing)==24 and set(linked).isdisjoint(missing)
assert set(linked)|missing==occ and len(linked)==len(set(linked))
assert len(linked)-len(keys)==2135
assert len(keys)==len(queue)==len(set(r['key'] for r in keys))==3409
assert {r['key'] for r in keys}=={r['key'] for r in queue}
assert sum(bool(r['pilot']) for r in keys)==35
assert Counter(r['priority'] for r in queue)==dict(A=552,B=628,C=2224,M=5)
assert len(read('web'))==80 and len({r['url'].split('#')[0] for r in read('web')})==76
assert len(read('pubmed'))==3197
for q in read('queries')+read('extra_queries'):
    assert int(q['retrieved'])==sum(h['query']==q['query'] for h in hits)
print('Verified hashes, query counts, candidate keys, pilot overlap and queue.')
