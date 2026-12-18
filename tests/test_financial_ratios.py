import pandas as pd
from validation.reconciliation import history,equal,RATE

def test_every_ratio():
    h=history()
    r=pd.read_csv('outputs/ratios.csv').set_index(['company','end']).sort_index()
    assert r.index.equals(h.index)
    for key,expected in dict(GM=h.GP/h.REV,OPM=h.EBIT/h.REV,NM=h.NI/h.REV,FCFM=h.FCF/h.REV,
        CX=-h.CAPEX/h.REV,LEV=(h.ST+h.LONG)/h.EQUITY,LIQ=h.CA/h.CL,CONV=h.CFO/h.NI).items():
        equal(r[key],expected,key,RATE)
    g=h.REV.groupby(level=0).pct_change(fill_method=None)
    assert g.isna().equals(r.GROWTH.isna())
    equal(r.GROWTH.dropna(),g.dropna(),'growth',RATE)
