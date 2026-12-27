"""Conditional equal-rate tests and marginal shrinkage for the locked window."""
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gammaln
from scipy.stats import gamma, spearmanr

from baseline import audit, CODES, NAMES, require, COUNTIES, AGES, YEARS

B=19999


def expected(n,p):
    totals=n.reshape(len(n),-1).sum(0)
    x=p.reshape(len(n),-1)
    prob=x/x.sum(0)
    return prob@totals,totals,prob


def shrink(o,e):
    def loss(log_k):
        k=np.exp(log_k)
        return -np.sum(gammaln(k+o)-gammaln(k)-k*np.log1p(e/k)-o*np.log(k+e))
    fit=minimize_scalar(loss,bounds=(-7,16),method='bounded')
    require(fit.success,'Precision optimization failed')
    k=np.exp(fit.x)
    return k,(k+o)/(k+e),gamma.ppf(np.array([[.025],[.975]]),k+o,scale=1/(k+e))


def test(n,p,seed,replicates=B):
    o=n.reshape(len(n),-1).sum(1)
    e,t,prob=expected(n,p)
    require((e>0).all() and np.isclose(e.sum(),o.sum()),'Invalid expected counts')
    rng=np.random.default_rng(seed)
    sim=np.zeros((replicates,len(n)),dtype=np.int32)
    for j in np.flatnonzero(t):
        sim+=rng.multinomial(int(t[j]),prob[:,j],size=replicates).astype(np.int32)
    require((sim.sum(1)==o.sum()).all(),'Conditional totals')
    z=(o-e)/np.sqrt(e)
    null=(sim-e)/np.sqrt(e)
    stat=z@z
    extreme=int(np.count_nonzero((null**2).sum(1)>=stat-1e-10))
    maxz=abs(null).max(1)
    adj=(1+(maxz[:,None]>=abs(z)-1e-10).sum(0))/(replicates+1)
    return o,e,adj,[int(o.sum()),round(stat,4),replicates,extreme,(1+extreme)/(replicates+1)]


def analyze(n,p,out):
    require(n.shape==p.shape==(21,16,2,18),'Unexpected shape')
    print('Cell counts',n.size,'zeros',int((n==0).sum()),'ones',int((n==1).sum()),'PY',p.sum())
    keep=np.array([k not in [3,6,12,14,19] for k in CODES[1:]])
    runs=[]
    for j,(name,idx,sl) in enumerate([('1970-1985',slice(None),slice(None)),
           ('1970-1977',slice(None),slice(8)),('1978-1985',slice(None),slice(8,None)),
           ('exclude_five',keep,slice(None))]):
        seed=197085+j
        runs.append(test(n[idx,sl],p[idx,sl],seed))
        print(name,seed,runs[-1][3])
    with (out/'tests.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['window','seed','observed','pearson','draws','as_extreme','p_plus_one'])
        for i,label in enumerate(['1970-1985','1970-1977','1978-1985','exclude_five']):
            w.writerow([label,197085+i,*runs[i][3]])
    o,e,adj,_=runs[0]
    k,post,interval=shrink(o,e)
    lo=gamma.ppf(.025,o)/e
    hi=gamma.ppf(.975,o+1)/e
    pairs=[a/b for a,b,_,_ in runs[1:3]]
    print('Precision',k,'rank correlation',spearmanr(*pairs).statistic)
    with (out/'counties.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['code','county','observed','expected','sir','low95','high95','max_abs_z_p',
                    'eb_mean','eb_low95','eb_high95','sir_1970_77','sir_1978_85'])
        for i in range(len(o)):
            vals=[e[i],o[i]/e[i],lo[i],hi[i],adj[i],post[i],interval[0,i],interval[1,i],pairs[0][i],pairs[1][i]]
            w.writerow([CODES[i+1],NAMES[i+1]+' län',o[i],*map(lambda x:f'{x:.5f}',vals)])


def archived(path):
    expected_hash="8722180285f119d955511d1f7896b6ca6660cd8a128937a58318837e1b90a1c6"
    require(hashlib.sha256(path.read_bytes()).hexdigest()==expected_hash,"Baseline checksum mismatch")
    n=np.zeros((21,16,2,18),dtype=int)
    p=np.zeros_like(n,dtype=float)
    with path.open() as f:
        for row in csv.DictReader(f):
            code=row["county"]
            require(code in COUNTIES[1:],"Unknown county")
            key=(COUNTIES.index(code)-1,YEARS.index(int(row["year"])),
                 ["male","female"].index(row["sex"]),AGES.index(row["age"]))
            require(p[key]==0,"Duplicate cell")
            n[key]=int(row["count"])
            p[key]=float(row["estimated_person_years"])
    require((p>0).all() and (n>=0).all(),"Invalid archived data")
    return n,p


if __name__=="__main__":
    source=Path(sys.argv[1])
    out=Path(sys.argv[2])
    out.mkdir(parents=True,exist_ok=True)
    analyze(*(archived(source) if source.is_file() else audit(source)),out)
