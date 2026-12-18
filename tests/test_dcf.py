import numpy as np
import pandas as pd
import pytest
from src.valuation import cases,value,x
from validation.reconciliation import equal

@pytest.mark.parametrize('case',['Base','Bear','Bull'])
def test_annual_forecast(case):
    a=cases.loc[case].to_dict()
    v,t=value(a)
    years=(pd.to_datetime(t.end)-pd.Timestamp('2025-07-07')).dt.days/365
    q=np.minimum(years,1)
    sales=(1352+52*a['guide_position'])*(1+a['growth'])**np.arange(6)+49.442
    ebit=sales*np.linspace(a['initial_margin'],a['margin'],6)
    nopat=ebit*(1-a['tax'])
    fcff=q*(nopat+sales*(a['da']-a['capex'])-np.diff(np.r_[1314.942,sales])*a['wc'])
    df=(1+v['wacc'])**(-years)
    equal(t.fcff,fcff)
    equal(t.df,df)
    equal(t.pv,df*fcff)
    g=a['g']
    tv=nopat[-1]*(1+g)*(1-g/a['roic'])/(v['wacc']-g)
    equal(v['tv'],tv)
    equal(v['exit_tv'],(ebit[-1]+sales[-1]*a['da'])*a['multiple'])
    ev=(df*fcff).sum()+tv*df.iloc[-1]
    equal(v['ev'],ev)
    cash=106.902+156.913-1314.942*.03-.482
    roll=(fcff[0]/q[0]-243.468*.056*(1-a['tax']))*(1-q[0])
    equity=ev+cash-243.468+roll
    equal(v['equity'],equity)
    equal(v['shares'],(46396722-2800000+3234687)/1e6)
    equal(v['price'],equity/46.831409)

@pytest.mark.parametrize('k,bad',[('growth',-1),('margin',0),('g',.1),('roic',.025),('tax',1),('da',np.nan)])
def test_dcf_bounds(k,bad):
    with pytest.raises(ValueError): value(dict(cases.loc['Base'],**{k:bad}))

def test_zero_spread_and_shares():
    with pytest.raises(ValueError): value(dict(cases.loc['Base']),w_override=.025)
    with pytest.raises(ValueError): value(dict(cases.loc['Base']),dict(x,issued=x['treasury']))
