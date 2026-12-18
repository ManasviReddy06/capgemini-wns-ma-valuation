import numpy as np
import pandas as pd
import pytest
from scipy.stats import triang,kstest
from src import risk as r
from validation.reconciliation import equal
from validation.validation_config import SEED

@pytest.mark.parametrize('case',['Central','Independent','Stress','Uniform'])
def test_dependence_and_marginals(case):
    z=np.random.default_rng(SEED).normal(size=(20000,len(r.spec)))
    rho=r.corr(case)
    equal(rho,rho.T)
    equal(rho.diagonal(),np.ones(len(rho)))
    assert np.linalg.eigvalsh(rho).min()>0
    latent=z@np.linalg.cholesky(rho).T
    equal(np.corrcoef(latent.T),rho,tol=.04)
    draws=r.sample(z,case)
    pd.testing.assert_frame_equal(draws,r.sample(z.copy(),case))
    assert (draws.g<draws.wacc).all()
    for name,row in r.spec.iterrows():
        x=draws[name]
        lo,m,hi=row.iloc[:3]
        assert x.between(lo,hi).all()
        if name=='delay':
            equal(np.bincount(x.astype(int))/len(x),[.6,.3,.1],tol=.02)
        else:
            u=(x-lo)/(hi-lo)
            if case!='Uniform': u=triang.cdf(u,(m-lo)/(hi-lo))
            assert kstest(u,'uniform').statistic<.02

def test_convergence_and_tail():
    paths=pd.read_parquet(r.O/'draws.parquet')
    assert len(paths)==100000
    a=paths.npv.to_numpy()
    assert np.isfinite(a).all()
    log=pd.read_csv(r.O/'convergence.csv')
    assert log.n.is_monotonic_increasing and log.n.iloc[-1]==len(a)
    for row in log.itertuples():
        x=a[:row.n]
        p=np.mean(x>0)
        equal([row.positive,row.se,row.mean],[p,np.sqrt(p*(1-p)/row.n),np.mean(x)])
        equal([row.p05,row.median,row.p95],np.percentile(x,[5,50,95]))
        equal(row.tail_loss,-x[x<=np.percentile(x,5)].mean())
        equal(row.loss,-x[x<0].mean())
    assert row.se<.002
    l,h=np.split(a,2)
    assert abs((l>0).mean()-(h>0).mean())<=4*np.sqrt(4*p*(1-p)/len(a))
    assert abs(l.mean()-h.mean())<=4*np.sqrt((l.var()+h.var())/len(l))

@pytest.mark.parametrize('key,bad',[('fx',-1),('delay',.5),('margin',1.1),('coupon',-.1),('g',.12),('cm',1.2),('intcost',-1),('growth',np.nan)])
def test_invalid_path(key,bad):
    with pytest.raises(ValueError): r.simulate(r.spec[['mode']].T.assign(**{key:bad}))

def test_bad_statistics():
    with pytest.raises(ValueError): r.corr('Typo')
    y=r.simulate(r.spec[['mode']].T)
    with pytest.raises(ValueError): r.stats(y.assign(npv=np.nan))
    assert r.stats(y.assign(npv=1.))['loss'] is None
    equal(r.stats(pd.concat([y]*5).assign(npv=[-100,-10,0,20,40]))['loss'],55)
