import pandas as pd
import numpy as np
import pytest
import openpyxl
from src.stress import calc, cases, O, V, r, fields

def test_stress_baseline_and_shocks():
    b=calc()
    for k in ('npv','g26','g27','lev1','benefits','interest1','maxprice','loan5','roic5'):
        assert b[k]==pytest.approx(V[k],abs=1e-7)
    assert calc(savecap=0,salescap=0)['npv']==pytest.approx(b['npv']-b['benefits'])
    assert calc(intcost=240)['npv']==pytest.approx(b['npv']-b['intpv'])
    assert calc(coupon=.0675)['interest1']==pytest.approx(b['draw']*.0675)
    assert calc(coupon=.0675)['npv']==pytest.approx(b['npv'])
    assert calc(delay=2)['syn2']==0
    assert calc(loss=.15)['fysales1']<b['fysales1']
    for p in [dict(delay=3),dict(loss=1),dict(g=r.W),dict(fx=0),dict(coupon=-1)]:
        with pytest.raises(ValueError):calc(**p)

def test_reverse_stress():
    v=pd.read_csv(O/'roots.csv').threshold
    for p in [dict(savecap=v[0],salescap=v[0]),dict(price=v[1]),dict(margin=v[2]),dict(growth=v[3]),dict(wacc=v[7])]:
        assert abs(calc(**p)['npv'])<1e-6
    assert abs(calc(coupon=v[4])['g26'])<1e-7
    assert abs(calc(coupon=v[5])['lowcover']-6)<1e-7
    assert calc(coupon=v[6]+.0001)['loan5']>0
    assert v[8]<0 and calc(intcost=0)['npv']<0

def test_scenario_book():
    w=openpyxl.load_workbook('reports/Scenario_Analysis.xlsx',data_only=True)
    assert len(w.sheetnames)==11
    for i,(name,p) in enumerate(cases.items(),4):
        v=calc(**p)
        assert w['Decision']['A'+str(i)].value==name
        assert w['Decision']['B'+str(i)].value==pytest.approx(v['npv'])
        np.testing.assert_allclose([c.value for c in w['Outcomes'][i][1:]],[v[k] for k in fields],atol=1e-7,rtol=0)
        for j in range(1,6):
            assert v['loan'+str(j)]>=-1e-8
            assert v['begin'+str(j)]>=v['loan'+str(j)]-1e-8

def test_mc_stress():
    y=pd.read_csv(O/'npv.csv').npv
    a=pd.read_csv(O/'risk.csv').iloc[0]
    assert len(y)>=10000 and np.isfinite(y).all()
    assert (y>0).mean()==pytest.approx(a.positive)
    assert -y[y<=y.quantile(.05)].mean()==pytest.approx(a.tail_loss)
    assert pd.read_csv(O/'checks.csv').iloc[:,2:].max().max()<.02
