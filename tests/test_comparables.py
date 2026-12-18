import pandas as pd
from validation.reconciliation import equal

def test_multiples_and_population():
    t=pd.read_csv('outputs/relative/trading.csv').set_index('ticker',verify_integrity=True)
    assert {'G','EXLS','CTSH','IBEX','CNXC'}<=set(t.index)
    equal(t.EV,t.price*t.shares_m+t.net_claims)
    valid=t.loc[['G','EXLS','CTSH','IBEX','CNXC']]
    for tag,num,den in [('EV/Sales','EV','sales'),('EV/EBITDA','EV','EBITDA'),('EV/EBIT','EV','EBIT'),('P/E','market_cap','net_income'),('FCF yield','FCF','market_cap')]:
        assert valid[den].gt(0).all()
        equal(valid[tag],valid[num]/valid[den])
    assert pd.read_csv('data/original/relative/prices.csv').session.eq('2025-07-03').all()
    deals=pd.read_csv('outputs/relative/transactions.csv')
    assert deals.source.notna().all() and deals.ev_ebitda.gt(0).all()
