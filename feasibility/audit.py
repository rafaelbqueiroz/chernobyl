"""Audit availability only. Run in a private working directory with Python 3.12."""
import csv, hashlib, html, io, json, math, re, sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from zipfile import ZipFile

CI='https://gco.iarc.who.int/media/ci5/data/ci5plus/CI5plus_'
MET='https://archive-api.open-meteo.com/v1/archive?latitude=60.67&longitude=17.14&start_date=1986-04-26&end_date=1986-06-30&hourly=precipitation,wind_speed_10m,wind_direction_10m&models=era5&timezone=GMT'
SE='https://sdb.socialstyrelsen.se/if_can/resultat.aspx'
def codes(values):
    return ''.join(f';{v};' for v in values)

def fetch():
    for name,link in [('summary.zip',CI+'Summary.zip'),('detailed.zip',CI+'Detailed.zip'),('weather.json',MET)]:
        with urlopen(link,timeout=180) as response:
            Path(name).write_bytes(response.read())
    for metric in (0,1):
        args=dict(TYP='TABELL',vMETOD=';IARC;',vAGI_IND=';1;',haDIA=1,hvDIA=';194;',hvDIA2=';i_194_1;',haPAD=1,hvPAD=';0;',hvPAD2=';p_0_1;',haOMR=1,hvOMR=';21;',vKON=';3;',vMATT=codes([metric]),vAR=codes(range(2017,1975,-1)),vAGI=codes(range(1,19)),visaAG='on',clientScreenWidth=1280,clientScreenHeight=900)
        with urlopen(SE,data=urlencode(args).encode(),timeout=60) as response:
            Path(f'county{metric}.html').write_bytes(response.read())

def county(metric):
    source=Path(f'county{metric}.html').read_text()
    assert all(x in source for x in ('Gävleborgs län','194 Sköldkörtel','Båda könen','IARC/IACR/ENCR'))
    title=source.split('lblTableTitle">')[1].split('</span>')[0]
    assert ('crude rate' in title)==bool(metric)
    rows=[]
    for row in re.findall(r'<tr[^>]*>(.*?)</tr>',source,re.S):
        cells=[html.unescape(re.sub('<.*?>','',c)).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',row,re.S)]
        if cells:rows.append(cells)
    assert rows[0]==['År']+[f'{i}-{i+4}' for i in range(0,85,5)]+['85+','Totalt']
    assert [x[0] for x in rows[1:]]==list(map(str,range(2017,1975,-1)))
    for row in rows[1:]:
        assert len(row)==20
        vals=[float(x.replace(',','.')) for x in row[1:]]
        assert all(math.isfinite(x) and x>=0 for x in vals)
        if metric==0:assert sum(vals[:-1])==vals[-1]
    return (len(rows)-1)*18

def weather():
    a=json.loads(Path('weather.json').read_text())
    h=a['hourly']
    assert a['utc_offset_seconds']==0
    assert h['time']==[(datetime(1986,4,26)+timedelta(hours=i)).isoformat(timespec='minutes') for i in range(1584)]
    for k in ('precipitation','wind_speed_10m','wind_direction_10m'):
        assert len(h[k])==1584 and all(math.isfinite(v) and v>=0 for v in h[k])
    assert max(h['wind_direction_10m'])<=360
    return a['latitude'],a['longitude'],len(h['time'])

def coverage():
    with ZipFile('summary.zip') as z, ZipFile('detailed.zip') as other:
        raw=z.read('id_dict.csv')
        assert raw==other.read('id_dict.csv')
        print('Registry dictionary SHA-256',hashlib.sha256(raw).hexdigest())
        ids={r['id_code']:r for r in csv.DictReader(io.StringIO(raw.decode()))}
        assert not {'752','246'}.intersection(r['country_code'] for r in ids.values())
        assert b'25,Thyroid,C73,' in z.read('cancer_dict.csv')
        cells=defaultdict(set)
        with z.open('data.csv') as f:
            assert next(f).strip()==b'id_code,sex,cancer_code,age,cases,py,year'
            for line in f:
                code,sex,site,age,cases,py,year=line.strip().split(b',')
                if site!=b'25' or age==b'19':continue
                if cases.isdigit() and py.isdigit() and int(py)>0:
                    cells[code.decode(),int(year)].add((int(sex),int(age)))
    print("Unmapped codes",sorted({k for k,y in cells}-set(ids)))
    expected={(s,a) for s in (1,2) for a in range(1,19)}
    with open('coverage.csv','w',encoding='utf-8') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['registry_id','registry','first_complete','last_complete','baseline_years_1976_1985','followup_years_1991_2017','both_windows_complete'])
        for k,r in sorted(ids.items()):
            years={y for (c,y),v in cells.items() if c==k and v==expected}
            pre=len(years.intersection(range(1976,1986)))
            post=len(years.intersection(range(1991,2018)))
            out.writerow([k,r['id_label'],min(years,default=''),max(years,default=''),pre,post,int(pre==10 and post==27)])
    print('Registry IDs',len(ids))

if __name__=='__main__':
    if '--fetch' in sys.argv:fetch()
    print('County age-year cells, counts and rates',county(0),county(1))
    print('Grid cell and hours',weather())
    coverage()
