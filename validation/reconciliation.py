"""Fail closed on nonnumeric, missing, misaligned or nonfinite observations."""
import numpy as np
import pandas as pd
from .validation_config import ATOL, RATE, CUTOFF

def equal(actual, expected, label='', tol=ATOL):
    a,b = (np.asarray(x,dtype=float) for x in (actual,expected))
    if a.shape!=b.shape or not a.size or not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError(f'{label}: invalid value or shape {a.shape}, {b.shape}')
    np.testing.assert_allclose(a,b,atol=tol,rtol=0,equal_nan=False,err_msg=label)

def require(ok, message):
    if not ok:
        raise ValueError(message)

def facts_check(f):
    require(f.record_id.is_unique and len(f)==671,'missing or duplicate facts')
    require(f.entity.isin(['WNS','Capgemini']).all() and f.layer.eq('standalone').all(),'entity or layer')
    require(f.status.isin(['present','missing']).all(),'status')
    valid=f.status.eq('present')
    require(set(f.loc[~valid,'record_id'])==set(pd.read_csv('data/gaps.csv').gap_id),'unexpected gaps')
    require(f.loc[~valid,'value'].isna().all() and np.isfinite(f.loc[valid,'value']).all(),'invalid value')
    dates=pd.to_datetime(f.published,errors='raise')
    require(((dates<pd.Timestamp(CUTOFF)) & (dates>=pd.to_datetime(f.end))).all(),'look-ahead or early date')
    require(f.currency.eq(np.where(f.unit.eq('ratio'),'NA',np.where(f.entity.eq('WNS'),'USD','EUR'))).all(),'currency')
    ratios='CONV CX FCFM GM GROWTH LEV LIQ NM OPM'.split()
    units=np.select([f.metric.isin(ratios),f.metric.isin(['BASIC','DIL'])],['ratio','money_per_share'],'money')
    require(f.unit.eq(units).all(),'unit')
    scales=np.where(units!='money',1,np.where(f.entity.eq('WNS') & f.metric.ne('REV_NET'),1000,1000000))
    require(f.scale.eq(scales).all(),'scale')
    require(f[['source_id','locator','basis','standard']].notna().all().all(),'missing provenance')
    return f

def history():
    return pd.read_csv('outputs/statements.csv').set_index(['company','end']).sort_index()

def checked_deal(case='Midpoint', **changes):
    from src.merger import model
    from .validation_config import CASES
    require(case in CASES and np.isfinite(list(changes.values())).all(),'case or driver')
    require(all(changes.get(k,1)>0 for k in ('price','fx','close','clife','tlife','blife','hurdle','basic','dil')),'nonpositive input')
    require(all(0<=changes.get(k,0)<=1 for k in ('tax','wtax','ppatax','accel','repay','sweep','cm','pay')),'rate')
    require(all(changes.get(k,0)>=0 for k in ('intcost','cashuse','coupon','scale','salescap','savecap','salesrun','saverun')),'negative input')
    v=model(case,change=changes)[0]
    require(np.isfinite(list(v.values())).all(),'nonfinite model')
    require(0<=v['draw'] and v['bond']<=v['facility'] and v['groupcash']>=v['floor'] and v['cashuse']<=v['ccash'],'funding')
    require(min(v[f'bank{i}'] for i in range(1,6))>=v['floor'],'cash floor')
    for prefix in ['cost','ramp']:
        require(np.all(np.diff([0]+[v[prefix+str(i)] for i in range(1,4)]+[1])>=0),'ramp')
    return v
