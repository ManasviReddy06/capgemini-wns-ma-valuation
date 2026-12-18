from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import openpyxl
import pytest
from src.relative import O,flows,bal,sources,prices,screen,trading,calculate,targets,transactions
book=openpyxl.load_workbook(O/'Relative_valuation.xlsx',data_only=True)
p=trading()

def test_vintage():
    assert sources.published.max()<'2025-07-07'
    assert set(flows.source)|set(bal.source)<=set(sources.source)
    assert prices.session.eq('2025-07-03').all()
    assert prices.previous_date.eq('2025-07-02').all()
    for row in prices.itertuples():
        path=Path('data/raw/relative')/(row.ticker+'.json')
        if path.exists():
            assert hashlib.sha256(path.read_bytes()).hexdigest()==row.sha256
            raw=json.loads(path.read_bytes())['chart']['result'][0]
            assert round(raw['indicators']['quote'][0]['close'][-1],2)==row.close_usd
    assert p.ticker[:2].tolist()==screen.query("tier=='Core'").ticker.tolist()
    assert set(p.ticker[:5])==set(screen.query("tier in ['Core','Extended']").ticker)

def test_rebuilds():
    np.testing.assert_allclose(p.sales,[4850.828,1902.884,535.666,9625.029,20091,2165.177])
    np.testing.assert_allclose(p.EBITDA,[819.036,336.941,64.81,1285.857,3584,-76.534])
    np.testing.assert_allclose(p.EV,p.market_cap+p.net_claims)
    assert p.iloc[5,15:18].isna().all()
    assert targets()[5]==pytest.approx(20.347)

def test_quantiles():
    out=calculate(p)
    for i,r in out.iterrows():
        ordered=sorted(p[r.metric].iloc[:r.n])
        if r.n==2:
            a,b=ordered
            np.testing.assert_allclose([r.Q1,r.Median,r.Q3],[(3*a+b)/4,(a+b)/2,(a+3*b)/4])
        else:np.testing.assert_allclose([r.Q1,r.Median,r.Q3],ordered[1:4])
        assert r.low<=r.mid<=r.high
        if r.metric=='FCF yield':assert r.low==pytest.approx(153.044/r.Q3/46.831409)
    assert calculate(trading('previous_close')).iloc[1].mid!=out.iloc[1].mid

def test_deals():
    deals=transactions()
    assert deals.target.is_unique
    wh=deals[deals.target=='Webhelp'].iloc[0]
    assert wh.ev_usdm/500==wh.ev_ebitda and wh.ev_usdm/3000==wh.ev_sales
    assert len(deals[deals.group=='Legacy'])==2
    assert book['WNS']['B33'].value==pytest.approx((10.3*(232.031+37.542)+20.347)/46.831409)

@pytest.mark.parametrize('tab,first,frame,start',[('Trading',3,p.iloc[:,2:],3),('Statistics',3,calculate(p).iloc[:,2:9],3),('Statistics',3,calculate(p).iloc[:,-3:],10),('Deals',3,transactions().iloc[:,-2:],10),('Deals',12,pd.read_csv(O/'deal_statistics.csv').iloc[:,2:],3)])
def test_native(tab,first,frame,start):
    for i,row in enumerate(frame.values,first):
        for j,x in enumerate(row,start):
            val=book[tab].cell(i,j).value
            if pd.isna(x):assert val in (None,'NM','')
            else:assert val==pytest.approx(x,abs=1e-8)

def test_chart():
    assert len(book['Summary']._charts)==1
    assert all(c.data_type!='e' for s in book for row in s for c in row)
    chart=pd.read_csv(O/'football_field.csv')
    for i,row in enumerate([1,2,0,3,4,6,7,5,8,9,10,11,12,13],3):
        np.testing.assert_allclose([book['Summary'].cell(i,j).value for j in [2,3,4]],chart.iloc[row,2:].astype(float).values)
