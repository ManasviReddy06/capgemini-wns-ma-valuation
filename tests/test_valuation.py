import openpyxl
import pytest
import numpy as np
import pandas as pd
from src.valuation import O,D,cases,h,x,value,reverse,grids,stub,times

base=cases.loc['Base'].to_dict()
book=openpyxl.load_workbook(O/'WNS_valuation.xlsx',data_only=True)

def same(a,b):
    assert a==pytest.approx(b,abs=1e-8,rel=1e-10)

def test_history_and_cutoff():
    assert h.index[-1]=='2025-03-31'
    assert h.iloc[-1].REV==1314.942
    assert h.iloc[-1].REV_NET==1265.5
    dates=pd.read_csv(D/'valuation_sources.csv',dtype=str).set_index('id').date
    assert dates.drop(['A','A07']).max()<'2025-07-07'
    assert dates.A07=='2025-07-07'
    same(stub,267/365)
    assert times[-1]==2093/365

@pytest.mark.parametrize('scenario',cases.index)
def test_excel_parity(scenario):
    c=cases.loc[scenario].to_dict()
    out,q=value(c)
    s=book[scenario]
    for i,key in enumerate(['years','fraction','annual_revenue','revenue','margin','ebit','tax','nopat','da','capex','delta_wc','fcff','df','pv']):
        row=i+3+2*(i>=2)
        for col,v in enumerate(q[key],2):same(s.cell(row,col).value,v)
    for i,k in {21:'pv_fcff',23:'tv',24:'pv_tv',25:'ev',26:'cash',30:'roll',31:'bridge',32:'equity',35:'shares',36:'price',37:'terminal_weight',38:'implied_multiple',39:'exit_tv',40:'exit_ev',41:'exit_price',42:'guide_price',43:'literal_price',44:'offer_ev',45:'offer_gap'}.items():
        same(s[f'B{i}'].value,out[k])
    same(book['Drivers'].cell(21,2+list(cases.index).index(scenario)).value,out['wacc'])
    # Independently roll terminal and explicit flows back one interval at a time.
    ev=q.nopat.iloc[-1]*(1+c['g'])*(c['roic']-c['g'])/(c['roic']*(out['wacc']-c['g']))
    for flow,dt in reversed(list(zip(q.fcff,np.diff(np.r_[0,times])))):
        ev=(ev+flow)/(1+out['wacc'])**dt
    same(ev,out['ev'])
    same(out['shares'],46.831409)
    same(out['equity'],out['ev']+106.902-1314.942*.03+156.913-243.468-.482+out['roll'])
    same(out['price'],out['equity']/out['shares'])

def test_grid():
    for axis,i,j,r,k,v in grids(base):
        same(book['Sensitivity'].cell((7 if axis=='discount' else 17)+i,4+j).value,v)
    assert len(pd.read_csv(O/'sensitivity.csv'))==50

@pytest.mark.parametrize('key',['margin','growth'])
def test_reverse(key):
    result=reverse(base,key)
    same(value(dict(base,**{key:result}))[0]['price'],76.5)
    same(book['Sensitivity']['B25' if key=='growth' else 'B26'].value,result)
    same(value(base,dict(x,offer=120))[0]['price'],value(base)[0]['price'])

@pytest.mark.parametrize('key,v',[('g',.09),('roic',.02),('growth',-1),('tax',1),('multiple',-1),('margin',np.nan)])
def test_invalid(key,v):
    with pytest.raises(ValueError):value(dict(base,**{key:v}))

def test_native_and_order():
    assert all(cell.data_type!='e' for sheet in book for row in sheet for cell in row)
    assert len(book['Value']._charts)==2
    values=[value(r.to_dict())[0]['price'] for _,r in cases.iterrows()]
    assert values==sorted(values)
    assert value(base,w_override=.10)[0]['price']<values[1]
    with pytest.raises(ValueError):reverse(base,'growth',dict(x,offer=10000))

