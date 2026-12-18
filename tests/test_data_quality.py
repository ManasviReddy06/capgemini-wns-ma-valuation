import pandas as pd
import numpy as np
import pytest
from validation.reconciliation import facts_check, equal, CUTOFF

def facts():
    return pd.read_csv('data/original/facts.csv',keep_default_na=False,na_values=[''])

def test_lineage_and_value_transfer():
    f=facts_check(facts())
    r=pd.read_csv('outputs/source_register.csv',keep_default_na=False,na_values=['']).set_index('record_id')
    a=f.set_index('record_id')
    pd.testing.assert_frame_equal(a.sort_index(),r[a.columns].sort_index(),check_dtype=False)
    assert pd.to_datetime(pd.read_csv('data/post/facts.csv',keep_default_na=False,na_values=['']).published).gt(pd.Timestamp(CUTOFF)).all()
    for name,col in [('valuation_sources','date'),('merger_evidence','date'),('relative/sources','published')]:
        t=pd.read_csv('data/original/'+name+'.csv')
        dates=pd.to_datetime(t[col],format='mixed')
        assert dates.le(pd.Timestamp(CUTOFF)).all()
        if name=='valuation_sources':
            assert set(t.loc[dates.eq(pd.Timestamp(CUTOFF)),'id'])=={'A','A07'}
            inputs=pd.read_csv('data/original/valuation_inputs.csv')
            assert inputs.loc[inputs.iloc[:,3]=='A07','key'].tolist()==['offer']

@pytest.mark.parametrize('key,bad',[('currency','EUR'),('scale',1),('unit','ratio'),('published','2025-07-07'),('value',np.inf),('value',np.nan),('status','missing')])
def test_reject_corruption(key,bad):
    a=facts()
    a.loc[0,key]=bad
    with pytest.raises(ValueError): facts_check(a)

@pytest.mark.parametrize('a,b',[(np.nan,np.nan),(np.inf,np.inf),([],[]),([1],1)])
def test_no_silent_equal(a,b):
    with pytest.raises(ValueError): equal(a,b)
