"""SE01. Swedish registry baseline only. No environmental or later outcome inputs."""
import csv
import hashlib
import html
import json
import re
import sys
import time
from urllib.error import HTTPError
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import numpy as np

CODES = [0,1,3,4,5,6,7,8,9,10,12,13,14,17,18,19,20,21,22,23,24,25]
NAMES = ['Riket','Stockholms','Uppsala','Södermanlands','Östergötlands',
         'Jönköpings','Kronobergs','Kalmar','Gotlands','Blekinge','Skåne',
         'Hallands','Västra Götalands','Värmlands','Örebro','Västmanlands',
         'Dalarnas','Gävleborgs','Västernorrlands','Jämtlands','Västerbottens','Norrbottens']
YEARS = list(range(1970,1986))
AGES = [f'{i}-{i+4}' for i in range(0,85,5)]+['85+']
COUNTIES = [f'{x:02}' for x in CODES]
MUNI = ['0331','0642','0643']
SCB = 'https://api.scb.se/OV0104/v1/doris/en/ssd/BE/BE0101/BE0101A/BefolkningNy'
SOS = 'https://sdb.socialstyrelsen.se/if_can/resultat.aspx'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def codes(values):
    return ''.join(f';{v};' for v in values)


def registry_request(metric):
    args=dict(TYP='TABELL',vMETOD=';IARC;',vAGI_IND=';1;',haDIA=1,hvDIA=';194;',
              hvDIA2=';i_194_1;',haPAD=1,hvPAD=';0;',hvPAD2=';p_0_1;',haOMR=len(CODES),
              hvOMR=codes(CODES),vKON=codes([1,2]),vMATT=codes([metric]),
              vAR=codes(reversed(YEARS)),vAGI=codes(range(1,19)),visaAG='on',
              clientScreenWidth=1280,clientScreenHeight=900)
    return Request(SOS,data=urlencode(args).encode())


def axes(regions):
    return {'Region':regions,'Alder':list(map(str,range(100)))+['100+'],
            'Kon':['1','2'],'ContentsCode':['BE0101N1'],'Tid':list(map(str,[1969]+YEARS))}


def population_request(regions):
    body={'query':[{'code':k,'selection':{'filter':'item','values':v}}
                   for k,v in axes(regions).items()],'response':{'format':'json-stat2'}}
    return Request(SCB,json.dumps(body).encode(),{'Content-Type':'application/json'})


def fetch(folder):
    folder.mkdir(exist_ok=True,parents=True)
    for file,req in [('0.html',registry_request(0)),('1.html',registry_request(1)),
                     ('pop.json',population_request(COUNTIES)),('municipal.json',population_request(MUNI))]:
        for attempt in range(3):
            try:
                with urlopen(req,timeout=150) as response:
                    data=response.read()
                break
            except HTTPError as error:
                if error.code not in (502,503,504) or attempt==2:
                    raise
                time.sleep(3*(attempt+1))
        (folder/file).write_bytes(data)


def parse(source,metric):
    title=source.split('lblTableTitle">')[1].split('</span>')[0]
    require(all(x in title for x in ('194 Sköldkörtel','IARC/IACR/ENCR','oavsett tumörtyp'))
            and ('crude rate' in title)==bool(metric),'Wrong endpoint or metric')
    rows=[[html.unescape(re.sub('<.*?>','',v)).strip()
           for v in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',row,re.S)]
          for row in re.findall(r'<tr[^>]*>(.*?)</tr>',source,re.S)]
    require(rows[0]==['År','Region','Kön']+AGES+['Totalt'],'Unexpected age bands')
    require(len(rows)==705,'Incomplete registry table')
    values=[]
    for i,row in enumerate(rows[1:]):
        year=YEARS[::-1][i//44]
        region=(i//2)%22
        label=NAMES[region]+(' län' if region else '')
        require(row[:3]==[str(year),label,['Män','Kvinnor'][i%2]],'Unexpected year, region or sex')
        values.append([float(x.replace(',','.')) for x in row[3:]])
    a=np.array(values).reshape(16,22,2,19)[::-1].transpose(1,0,2,3)
    require(np.isfinite(a).all() and a.min()>=0,'Missing or negative value')
    if not metric:
        require((a==np.floor(a)).all() and (a[...,:18].sum(-1)==a[...,18]).all(),'Count total')
    return a


def stocks(data,regions):
    dims=axes(regions)
    require(data['id']==list(dims),'Axis order')
    for k,labels in dims.items():
        require(data['dimension'][k]['category']['index']=={x:j for j,x in enumerate(labels)},k)
    p=np.array(data['value'],float).reshape(len(regions),101,2,17).transpose(0,3,2,1)
    require(np.isfinite(p).all() and p.min()>=0,'Missing population')
    groups=np.add.reduceat(p,list(range(0,86,5)),axis=-1)
    return (groups[:,1:]+groups[:,:-1])/2


def wrong(n,r,p):
    return np.abs(n*100000/p-r)>.005001


def audit(folder):
    n,r=[parse((folder/f'{k}.html').read_text(),k) for k in [0,1]]
    pop=stocks(json.loads((folder/'pop.json').read_text()),COUNTIES)
    heby,mullsjo,habo=stocks(json.loads((folder/'municipal.json').read_text()),MUNI)
    count=n[...,:18]
    rates=r[...,:18]
    base=wrong(count,rates,pop)
    i,j=CODES.index(3),CODES.index(19)
    pop[i]+=heby
    pop[j]-=heby
    require((pop>0).all() and np.array_equal(pop[0],pop[1:].sum(0)),'Population mismatch')
    require(not wrong(count,rates,pop).any(),'Age-specific rates incompatible')
    require(not wrong(n[...,18],r[...,18],pop.sum(-1)).any(),'Total rates incompatible')
    diff=count[0]-count[1:].sum(0)
    require((diff>=0).all() and diff.sum()==2,'National reconciliation changed')
    for code in [3,19,12,14,6]:
        k=CODES.index(code)
        print('Boundary check',code,'nonzero',int((count[k]>0).sum()),'original mismatches',int(base[k].sum()))
        if code in [14,6]:
            alt=pop[k]+(1 if code==14 else -1)*(mullsjo+habo)
            print('Alternative boundary mismatches',int(wrong(count[k],rates[k],alt).sum()))
    return count[1:].astype(int),pop[1:]


def extract(folder):
    n,p=audit(folder)
    with (folder/'baseline.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['county','year','sex','age','count','estimated_person_years'])
        for c,y,s,a in np.ndindex(n.shape):
            w.writerow([COUNTIES[c+1],YEARS[y],['male','female'][s],AGES[a],n[c,y,s,a],p[c,y,s,a]])
    print('Normalized data SHA256',hashlib.sha256((folder/'baseline.csv').read_bytes()).hexdigest())


if __name__=='__main__':
    folder=Path(sys.argv[1])
    if '--fetch' in sys.argv:
        fetch(folder)
    extract(folder)
