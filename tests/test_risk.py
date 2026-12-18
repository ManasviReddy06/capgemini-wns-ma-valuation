import pytest
from src.risk import sample,simulate,spec,V,C,d,m,SEED,corr,stats,O
import numpy as np
import pandas as pd

def generate():
    return sample(np.random.default_rng(SEED).standard_normal((100,len(spec))),'Central')

def test_seed_and_bounds():
    x=generate()
    pd.testing.assert_frame_equal(x,generate())
    assert (x>=spec.low).all().all() and (x<=spec.high).all().all()
    for case in ['Independent','Stress','Central','Uniform']:
        a=corr(case)
        assert np.linalg.eigvalsh(a).min()>0
        np.testing.assert_allclose(np.diag(a),1)

def test_invalid_growth():
    with pytest.raises(ValueError):
        simulate(generate().assign(g=.15))

def test_scalar_replay():
    x=generate().iloc[:8]
    y=simulate(x)
    for i,r in x.iterrows():
        c=dict(C,growth=r.growth,margin=r.margin,g=r.g)
        res,f=d.value(c,w_override=r.wacc)
        change={k:r[k] for k in 'coupon cm intcost hurdle fx salescap savecap'.split()}
        change['dcfeq']=res['equity']
        for j,row in enumerate(f.itertuples()):
            for k,col in zip(['sales','op','dep','cx','wc'],['revenue','ebit','da','capex','delta_wc']):
                change['wcleft' if k=='wc' and j==0 else 'fy'+k+str(j)]=getattr(row,col)/row.fraction
        for k,first in [('cost',.5),('ramp',.3)]:
            for j in range(1,4):
                change[k+str(j)]=0 if j<=r.delay else first if j==1+r.delay else 1
        v=m.model(change=change)[0]
        for k in y.columns.drop('peak'):
            assert y.loc[i,k]==pytest.approx(v[k],abs=1e-7)

def test_baseline_and_funding():
    x=spec[['mode']].T
    a=simulate(x).iloc[0]
    b=simulate(x.assign(coupon=.06)).iloc[0]
    assert a.npv==pytest.approx(V['npv']) and a.npv==b.npv and b.g26<a.g26
    assert simulate(x.assign(delay=2)).npv.iloc[0]<a.npv

def test_publication():
    y=pd.read_parquet(O/'draws.parquet')
    assert len(y)>=10000 and (y.g<y.wacc).all()
    np.testing.assert_allclose(y.npv,y.benefits-y.requiredpv,atol=1e-7)
    s=pd.read_csv(O/'summary.csv',index_col=0).loc['Central']
    np.testing.assert_allclose(s,pd.Series(stats(y))[s.index],atol=1e-9)
    assert (O/'risk.html').read_text(encoding='utf8').count('<section>')==6
