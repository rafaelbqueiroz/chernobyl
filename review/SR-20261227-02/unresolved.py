"""Retain ordered citation clues when Europe PMC provides no persistent ID."""
import csv
from retrieve import get
url='https://www.ebi.ac.uk/europepmc/webservices/rest/MED/16628547/references'
refs=get('16628547-references',url,dict(format='json',pageSize=100,page=1))['referenceList']['reference']
with open('unresolved.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['returned_rank','cited_order','authors','year','title','journal'])
    for i,r in enumerate(refs,1):
        if not r.get('id') and not r.get('doi'):
            w.writerow([i,r.get('citedOrder'),r.get('authorString'),r.get('pubYear'),r.get('title'),r.get('journalAbbreviation')])
