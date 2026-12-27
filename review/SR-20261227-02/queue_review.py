"""Create an ordering aid, never an automated exclusion or final decision."""
import re,csv
from collections import Counter
with open('candidates.csv') as f:
    rows=list(csv.DictReader(f))
out=[]
for row in rows:
    title=row['title'].casefold()
    exposure=bool(re.search(r'ch[eo]rnob|черноб|чорноб|liquidator|clean.up worker',title))
    outcome=bool(re.search(r'cancer|carcinom|neoplas|leuk[ae]|lymphoma|malignan|mortalit|tumou?r|рак|пухлин|опухол',title))
    method=bool(re.search(r'dosimetr|dose|exposure|deposition|screening|registry|fallout|incidence|cohort|доз|скрин',title))
    priority='A' if exposure and outcome else 'B' if outcome or (exposure and method) else 'C'
    if not title:priority='M'
    out.append([priority,row['key'],row['language'],'pending','pending',''])
with open('queue.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['priority','key','language','reviewer_1','reviewer_2','reason'])
    writer.writerows(sorted(out))
print(Counter(a[0] for a in out))
