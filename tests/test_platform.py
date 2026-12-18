import io
import zipfile
import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest
from src.platform_model import BASE,V,evaluate,paths,metrics,bundle,r

def test_dashboard_engine():
    p=dict(BASE,fixed_share=False)
    v,d,f=evaluate(p)
    for k in V: assert v[k]==pytest.approx(V[k],abs=1e-7)
    ref=pd.read_csv('outputs/risk/base_check.csv',index_col=0)
    for k,row in ref.iterrows(): assert v[k]==pytest.approx(row.excel,abs=1e-7)
    s=r.stats(pd.read_parquet('outputs/risk/draws.parquet'))
    with zipfile.ZipFile(io.BytesIO(bundle(p,v,d,f,s,pd.DataFrame({'Live':metrics(v,d,s)}),{}))) as z:
        assert len(z.namelist())==8
        assert pd.read_csv(z.open('comparison.csv'),index_col=0).loc['NPV €m','Live']==pytest.approx(v['npv'])
    with pytest.raises(ValueError): evaluate(dict(p,g=10))
    with pytest.raises(ValueError): evaluate(dict(p,price=125.,fx=.95,fixed_share=True,debt=40.))
    assert evaluate(dict(p,scale=0))[0]['benefits']==0

def test_custom_risk_replay():
    p=dict(BASE,fixed_share=True,price=85.,growth=7.,margin=15.,wacc=9.,g=3.,debt=80.,
           coupon=5.,saverun=70.,salesrun=85.,scale=90.,intcost=160.,delay=1,fx=1.12)
    v,_,_=evaluate(p)
    y=paths(p,r.spec[['mode']].T).iloc[0]
    assert not y.funding_alert
    for k in y.index.drop(['peak','funding_alert']): assert y[k]==pytest.approx(v[k],abs=1e-7)

def test_app():
    a=AppTest.from_file('../app.py',default_timeout=90).run()
    def ok():
        assert not a.exception and not a.error, (a.exception,a.error)
    ok()
    initial=[x.value for x in a.metric]
    for title in a.radio[0].options:
        a.radio[0].set_value(title).run()
        ok()
        assert a.title[0].value==title
        if title=='Historical Financial Analysis': a.selectbox[0].set_value('Capgemini').run();ok()
        if title=='Comparable Companies':
            for choice in a.selectbox[0].options:
                a.selectbox[0].set_value(choice).run()
                ok()
    a.radio[0].set_value('Interactive Deal Simulator').run()
    a.number_input(key='price').set_value(80.).run()
    ok()
    assert a.number_input(key='premium').value==pytest.approx((80/V['close']-1)*100)
    a.number_input(key='premium').set_value(20.).run()
    ok()
    assert a.number_input(key='price').value==pytest.approx(V['close']*1.2)
    a.checkbox[0].check().run()
    ok()
    inputs=dict(growth=6.,margin=15.,wacc=9.,g=2.,debt=75.,coupon=5.,saverun=70.,salesrun=150.,scale=85.,intcost=160.,delay=1,fx=1.15)
    for k,x in inputs.items(): a.number_input(key=k).set_value(x)
    a.run()
    ok()
    for k,x in inputs.items(): assert a.number_input(key=k).value==x
    v,d,_=evaluate(dict(inputs,price=V['close']*1.2,fixed_share=True))
    assert a.dataframe[0].value.loc['NPV €m','Live']==pytest.approx(v['npv'])
    def hit(label):
        next(b for b in a.button if b.label==label).click().run()
        ok()
    a.text_input[0].set_value('Trial')
    hit('Save scenario')
    hit('Reset to base case')
    assert [x.value for x in a.metric]==initial[:4]
    assert 'Trial' in a.dataframe[0].value.columns
    hit('Load scenario')
    assert a.number_input(key='delay').value==1
    hit('Remove selected')
    assert not a.session_state['saved']

