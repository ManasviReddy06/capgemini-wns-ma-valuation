import pandas as pd
import pytest
from validation.reconciliation import history,equal

@pytest.mark.parametrize('company,first,suffix',[('WNS',2021,'03-31'),('Capgemini',2020,'12-31')])
def test_annual_rolls(company,first,suffix):
    h=history().loc[company]
    assert list(h.index)==[f'{y}-{suffix}' for y in range(first,first+5)]
    assert h.standard.tolist()==(['IFRS']*3+['US_GAAP']*2 if company=='WNS' else ['IFRS']*5)
    equal(h.ASSETS,h.LIAB+(h.EQUITY if company=='WNS' else h.TE))
    equal(h.OPEN+h.CFO+h.CFI+h.CFF+h.FX,h.CLOSE)
    equal(h.CLOSE-h.CASH,h.BRIDGE)
    equal(h.FCF,h.CFO+h.CAPEX)
    equal(h.LEASE,h.LC+h.LL)
    if company=='WNS':
        equal(h.ST[:3],h.CURRENT[:3])
        equal(h.ST[3:],h.CURRENT[3:]+h.SHORT[3:])
    else: equal(h.ST,h.SHORT)
    for i in range(1,5):
        prev=h.CLOSE.iloc[i-1]
        if h.standard.iloc[i]!=h.standard.iloc[i-1]:
            rows=pd.read_csv('data/original/wns_extract.csv').query("source=='W25' and fy==2023 and metric=='CLOSE'")
            prev=rows.amount.item()
        equal(h.OPEN.iloc[i],prev,h.index[i])

def test_reported_equity_movements():
    e=pd.read_csv('validation/equity_movements.csv')
    docs=pd.read_csv('data/original/documents.csv').set_index('id')
    assert len(e)==11 and not e.isna().any().any()
    assert e.source_id.map(docs.published).lt('2025-07-07').all()
    equal(e.opening+e.owner_movements+e.direct_equity+e.income,e.closing)
    for _,rows in e.groupby(['company','standard']):
        equal(rows.opening.iloc[1:],rows.closing.iloc[:-1])
    h=history()
    for (name,end),row in h.iterrows():
        q=e[(e.company==name)&(e.end==end)&(e.standard==row.standard)]
        equal(q.income.item(),row.OWN if name=='Capgemini' else row.NI)
        assert (q.currency.item(),q.scale.item())==(('EUR',1000000) if name=='Capgemini' else ('USD',1000))
    equal(e.query("company=='WNS' and standard=='US_GAAP' and end=='2024-03-31'").owner_movements.item(),-93005+636)
