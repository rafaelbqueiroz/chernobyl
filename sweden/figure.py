"""Draw a forest plot from aggregate results only, with no geographic inputs."""
import csv
from pathlib import Path

base=Path(__file__).parent
rows=sorted(csv.DictReader((base/'counties.csv').read_text().splitlines()),key=lambda r:-float(r['sir']))
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="930" height="978" viewBox="0 0 930 978" role="img">',
       '<title>Swedish thyroid cancer incidence by county, 1970–1985</title>',
       '<rect width="930" height="978" fill="#ffffff"/>',
       '<g font-family="Arial,Helvetica,sans-serif" fill="#142f46">']
def label(x,y,s,size=16,anchor='start',weight='normal'):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def x(v):
    return round(232+337*(v-.4),2)
label(24,40,'Thyroid cancer in Sweden before 1986',28,weight='bold')
label(24,70,'1970–1985   /   21 counties   /   Standardized by age, sex and year',18)
label(24,112,'COUNTY',14,weight='bold')
label(455,112,'OBSERVED / EXPECTED',14,'middle','bold')
label(796,112,'SIR   (95% interval)',15,'middle','bold')
for i in range(0,21,2):
    parts.append(f'<rect x="16" y="{126+i*36}" width="898" height="36" fill="#f1f6f8"/>')
for t in [.5,.75,1,1.25,1.5]:
    color='#1c4966' if t==1 else '#cad7dd'
    parts.append(f'<path d="M{x(t)} 126V882" stroke="{color}" stroke-width="{2 if t==1 else 1}"/>')
    label(x(t),905,f'{t:.2f}',14,'middle')
for i,r in enumerate(rows):
    y=144+i*36
    l,m,h=[float(r[k]) for k in ('low95','sir','high95')]
    label(26,y+6,r['county'].removesuffix(' län'),17)
    parts.append(f'<path d="M{x(l)} {y}H{x(h)}" stroke="#367994" stroke-width="3"/>')
    parts.append(f'<circle cx="{x(m)}" cy="{y}" r="5.5" fill="#084865"/>')
    label(797,y+6,f'{m:.2f}   ({l:.2f}–{h:.2f})',16,'middle')
label(24,941,'1.00 = expected incidence. Pointwise Poisson intervals, without multiplicity adjustment.',15)
label(24,963,'Sources: Socialstyrelsen and Statistics Sweden. SE01. Descriptive comparison only.',14)
parts.append('</g></svg>')
(base/'forest.svg').write_text('\n'.join(parts)+'\n')
