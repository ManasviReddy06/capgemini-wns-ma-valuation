from src.retrospective import D, verify, check, pd

def test_archive():
    assert verify()>=80

def test_observations():
    df=pd.read_csv(D/'facts.csv',dtype=str,keep_default_na=False)
    refs=pd.read_csv(D/'sources.csv').set_index('id',verify_integrity=True)
    assert df.record_id.is_unique and df.metric.is_unique
    for row in df.to_dict('records'):
        check(row,'post',refs.index)
        assert row['published']==refs.loc[row['source_id'],'published']<='2026-12-15'
        assert (row['kind']=='management_forecast')==row['basis'].startswith('forecast')
        if row['kind']=='reported': assert row['end']<=row['published']
    assert df.set_index('metric').loc['EPS27','kind']=='management_forecast'
    t=df.set_index('metric').value.astype(float)
    assert t.PAID-t.NET0==t.GW0 and t.PAID1-t.NET1==t.GW1
    assert t.GW0-t.GW1==t.TECHNOLOGY+t.CUSTOMER+t.PROVISIONS+t.TAX1-t.TAX0+t.OTHER1-t.OTHER0
    assert t.M9_REV==t.H1_REV+t.Q3_REV
    assert t.SEP_COUPONS+t.SEP_AMORT==62

def test_matrix_and_deltas():
    a=pd.read_csv(D/'matrix.csv')
    ids=set(pd.read_csv(D/'sources.csv').id)
    assert all(set(x.split())<=ids for x in a.source_ids)
    assert set(a.classification)=={'Supported by available evidence','Partially supported','Below expectations','Not yet measurable','Not publicly disclosed'}
    t=pd.read_csv(D/'variances.csv').set_index('ledger_key')
    assert abs(t.loc['cost','later_minus_model']-t.loc['netfair','later_minus_model']-t.loc['good','later_minus_model'])<1e-7
    assert pd.read_csv(D/'checks.csv').residual.abs().max()<1e-7
