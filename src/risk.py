"""Announcement-date risk analysis. Run python -m src.risk --draws 100000."""
import argparse
from pathlib import Path
import re
from functools import reduce
import numpy as np
import pandas as pd
from scipy.special import ndtr
from scipy.stats import triang
from src import merger as m, valuation as d

O=Path('outputs/risk')
SEED=20250707
V,A,L=m.model()
C=d.cases.loc['Base']
W=m.dcf.wacc
# bounds, mode, upper, demand, execution, funding pressure loadings
spec=pd.DataFrame.from_dict(dict(
 growth=(-.02,.05,.12,.72,.1,0),
 margin=(.105,.14,.165,.45,.32,0),
 savecap=(.25,1,70/60,0,.7,0),
 salescap=(0,1,140/120,.35,.65,0),
 cm=(.15,.30,.45,.25,.4,0),
 intcost=(70,120,220,0,-.7,.1),
 coupon=(.025,.0375,.06,0,0,.8),
 g=(.01,.025,.035,.3,0,0),
 wacc=(.07,W,.11,-.22,0,.65),
 hurdle=(.075,.09,.125,0,-.25,.64),
 fx=(1,1.1767,1.35,0,0,0),
 delay=(0,0,2,0,-.72,0)
),orient='index',columns='low mode high demand execution rates'.split())
def corr(case):
    if case not in ('Central','Independent','Stress','Uniform'):
        raise ValueError('Unknown dependence scenario')
    b=spec.iloc[:,3:].to_numpy().copy()
    if case=='Independent': b*=0
    if case=='Stress':
        # Recession combines funding stress, lower demand and poor delivery
        b=(b@np.array([1,1,-1]))[:,None]*.85
    r=b@b.T
    np.fill_diagonal(r,1)
    np.linalg.cholesky(r)
    return r

def sample(z,case):
    u=ndtr(z@np.linalg.cholesky(corr(case)).T)
    out={}
    for i,(k,(a,b,c,*_)) in enumerate(spec.iterrows()):
        p=u[:,i]
        if k=='delay': y=np.searchsorted([.60,.90],p)
        elif case=='Uniform': y=a+(c-a)*p
        else: y=triang.ppf(p,(b-a)/(c-a),loc=a,scale=c-a)
        out[k]=y
    return pd.DataFrame(out)

# Compile only internally generated Phase 5 expressions. No external formulas.
lookup={a:k for k,a in A.items()}
def compile_cell(f):
    s=re.sub(r'[A-Za-z]+![A-Z]+\d+',lambda t:lookup[t[0]],f).replace('^','**')
    return compile(s,'phase5','eval')
expr={r.key:compile_cell(r.formula) for r in L.itertuples() if r.formula}
ops={'__builtins__':{},'MIN':lambda *x:reduce(np.minimum,x),
     'MAX':lambda *x:reduce(np.maximum,x),'ABS':np.abs}

def simulate(x, *, offer=None, debt_share=None):
    if x.empty or not x.columns.is_unique or not set(spec.index)<=set(x.columns):
        raise ValueError('Incomplete driver matrix')
    extra = set(x.columns) - set(spec.index)
    if extra:
        raise ValueError(f"Unexpected simulation columns {extra}. Pass offer and debt_share as keyword arguments.")
    if offer is not None and (not np.isfinite(offer) or offer<=0):
        raise ValueError('Invalid offer')
    if debt_share is not None and not 0<=debt_share<=1:
        raise ValueError('Invalid debt share')
    if ((x[['fx','hurdle','wacc']]<=0).any().any() or
        (x[['intcost','coupon','savecap','salescap','g']]<0).any().any() or
        not x.delay.isin([0,1,2]).all() or not x.cm.between(0,1).all() or
        not x.margin.between(0,1,inclusive='neither').all() or (x.growth<=-1).any()):
        raise ValueError('Economically invalid simulation driver')
    if not np.isfinite(x).all().all() or (x.g>=np.minimum(x.wacc,C.roic)).any():
        raise ValueError('Invalid draw or terminal growth')
    v=V.copy()
    if offer is not None:
        v['price']=offer
    v.update({k:x[k].to_numpy() for k in spec.index if k not in ('growth','margin')})
    # FY26 unchanged. This preserves the July cash bridge.
    prev=d.last.REV
    pv=0
    for j,t in enumerate(d.times):
        rev=(V['fysales0']-d.last.REV+d.last.REV_NET)*(1+x.growth.values)**j+d.last.REV-d.last.REV_NET
        op=rev*(C.initial_margin+(x.margin.values-C.initial_margin)*j/5)
        wc=(rev-prev)*C.wc
        prev=rev
        for k,y in dict(sales=rev,op=op,wc=wc,cx=rev*C.capex,dep=rev*C.da).items():
            v[f'fy{k}{j}']=y
        nopat=op*(1-C.tax)
        pv+=(nopat+rev*(C.da-C.capex)-wc)*(1 if j else d.stub)/(1+v['wacc'])**t
    g,w=v['g'],v['wacc']
    v['dcfeq']=pv+nopat*(1+g)*(1-g/C.roic)/(w-g)/(1+w)**t+m.dcf.bridge
    for j in range(1,4):
        for key,first in [('cost',.5),('ramp',.3)]:
            v[key+str(j)]=np.interp(j-v['delay'],[0,1,2],[0,first,1])
    for k,e in expr.items():
        if k=='draw' and debt_share is not None:
            v['cashuse']=v['uses']*(1-debt_share)
        v[k]=eval(e,ops,v)
        if 'check' in k or k.startswith('parts'):
            if not np.allclose(v[k],0,atol=1e-7): raise ArithmeticError(k)
    y=pd.DataFrame({k:v[k] for k in 'dcfeq npv finite g26 g27 capture needed maxprice lev1 capacity benefits requiredpv'.split()})
    y['peak']=np.maximum.reduce([v[f'lev{i}'] for i in range(1,6)])
    if offer is not None:
        y['funding_alert']=(v['bond']>v['facility'])|(v['draw']<0)|(v['groupcash']<v['floor'])|(np.minimum.reduce([v[f'bank{i}'] for i in range(1,6)])<v['floor'])
    if not np.isfinite(y).all().all(): raise ArithmeticError('Nonfinite result')
    return y

def stats(y):
    if y.empty or not np.isfinite(y).all().all():
        raise ValueError('Risk summary requires complete finite paths')
    a=y.npv
    p=(a>0).mean()
    se=np.sqrt(p*(1-p)/len(a))
    l=y.g26>=V['goal26']
    h=y.g27>=V['goal27']
    return dict(n=len(a),positive=p,negative=(a<0).mean(),se=se,mean=a.mean(),median=a.median(),
        p05=a.quantile(.05),p95=a.quantile(.95),loss=(-a[a<0].mean() if (a<0).any() else None),tail_loss=-a[a<=a.quantile(.05)].mean(),
        eps26=l.mean(),eps27=h.mean(),both=(l&h).mean(),both_loss=(l&h&(a<0)).mean(),
        over115=(y.peak>1.15).mean(),over125=(y.peak>1.25).mean(),over150=(y.peak>1.5).mean(),
        capture=y.capture.median(),required=y.needed.median(),above100=(y.capture>1).mean(),
        maxprice=y.maxprice.median(),finite_positive=(y.finite>0).mean(),capacity_flag=(y.capacity<0).mean())

def run(n=100000):
    if n<10000: raise ValueError('Minimum 10000')
    O.mkdir(parents=True,exist_ok=True)
    base=simulate(spec[['mode']].T).iloc[0]
    from openpyxl import load_workbook
    book=load_workbook(m.O/'Capgemini_WNS_merger.xlsx',data_only=True)
    keys=base.index.drop('peak')
    ref={k:book[A[k].split('!')[0]][A[k].split('!')[1]].value for k in keys}
    book.close()
    audit=pd.DataFrame(dict(risk=base[keys],python=pd.Series(V)[keys],excel=pd.Series(ref)))
    np.testing.assert_allclose(audit.risk,audit.python,rtol=0,atol=1e-7)
    np.testing.assert_allclose(audit.risk,audit.excel,rtol=0,atol=1e-7)
    audit.to_csv(O/'base_check.csv')
    spec.to_csv(O/'drivers.csv')
    z=np.random.default_rng(SEED).standard_normal((n,len(spec)))
    results={}
    for case in ['Central','Independent','Stress','Uniform']:
        x=sample(z,case)
        y=pd.concat([simulate(x.iloc[i:i+2500]) for i in range(0,n,2500)],ignore_index=True)
        results[case]=stats(y)
        pd.DataFrame(corr(case),index=x.columns,columns=x.columns).to_csv(O/f'{case}_latent.csv')
        if case=='Central':
            draws=pd.concat([x,y],axis=1)
            draws.to_parquet(O/'draws.parquet',index=False)
            ranks=draws.corr(method='spearman').loc[x.columns]
            ranks.to_csv(O/'spearman.csv')
            conv=pd.DataFrame([stats(y.iloc[:i]) for i in sorted({i for i in [1000,2500,5000,10000,20000,40000,80000,n] if i<=n})])
            conv.to_csv(O/'convergence.csv',index=False)
            tor={}
            for k in x:
                t=pd.concat([spec['mode']]*2,axis=1).T
                t[k]=x[k].quantile([.1,.9]).values
                tor[k]=list(simulate(t).npv-base.npv)
            tornado=pd.DataFrame(tor,index=['P10','P90']).T
            tornado.to_csv(O/'tornado.csv')
    s=pd.DataFrame(results).T
    s.to_csv(O/'summary.csv')
    print(s.T.round(5))
    from src.risk_plot import report
    report(O,draws,ranks,tornado,conv,s)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--draws',type=int,default=100000)
    run(parser.parse_args().draws)
