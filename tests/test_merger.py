from src.merger import model,names,O,D
from scipy.optimize import brentq
import pytest
import openpyxl
import pandas as pd
import numpy as np

def equal(a,b):
    assert a==pytest.approx(b,abs=1e-7,rel=1e-10)

def test_capitalization():
    v=model()[0]
    equal(v['premium'],76.5/65.38-1)
    equal(v['fd'],(42893906+1973649+1160368)/1e6)
    equal(v['fdusd'],v['fx']*(v['cost']+v['later']))
    equal(v['netdebt'],243.468-106.902-156.913)
    equal(v['basicusd'],3281.383809)

@pytest.mark.parametrize('case',names)
def test_annual(case):
    v=model(case)[0]
    for k in ['checksu','checkppa','checkopen','checkclose','ccheck','wcheck','pricingcheck']:
        equal(v[k],0)
    equal(v['cost'],v['netbook']+v['uplift']-v['dta']+v['good'])
    equal(v['sources'],v['fx']**-1*(v['basicusd']+v['upfront']+v['wdebt'])+v['tfee'])
    assert v['fulluse']<=v['facility']
    debt=v['draw']
    cash=v['groupcash']
    for j in range(1,6):
        a=lambda k:v[k+str(j)]
        equal(a('interest'),debt*v['coupon'])
        debt-=a('repaid')
        equal(a('loan'),debt)
        assert debt>=-1e-8 and a('optional')>=0
        cash+=a('cfo')+a('cfi')+a('cff')
        equal(a('bank'),cash)
        assert cash>=v['floor']
        equal(a('assets'),a('liabs')+a('equity'))
        equal(a('dtl'),a('ppabook')*.25)
        equal(a('post')-a('pre'),a('syn')*(1-v['tax'])/a('anorm'))
        equal(a('acc'),a('deps')/a('adeps')-1)
        equal(a('syn'),a('avgrev')*v['cm']+a('avgcost'))
        assert abs(a('nicheck'))<1e-6
    equal(sum(v['integration'+str(j)] for j in range(1,6)),v['intcost'])

def test_independent_valuation():
    v=model()[0]
    # Independent reconstruction uses direct cash streams rather than PV subtotals.
    payoff=(v['dcfeq']-46)/1.1767
    payoff-=(v['cost']+35)/1.0225**(177/365)
    for j,(synergy,investment,integration) in enumerate(zip([20.4,68.4,96,96,96],[2.16,7.2,5.04,0,0],[72,36,12,0,0]),1):
        years=(pd.Timestamp(2025+j,12,31)-pd.Timestamp(2025,7,7)).days/365
        payoff+=(synergy*.72-investment)/1.09**years
        payoff-=(integration*.72+(v['later']/3 if j<=3 else 0))/1.0225**years
    payoff+=96*.72/.09/1.09**years
    equal(payoff,v['npv'])
    for key,answer,upper in [('price','maxprice',120),('scale','capture',4)]:
        root=brentq(lambda n:model(change={key:n})[0]['npv'],0,upper)
        equal(root,v[answer])
    assert v['finite']<v['npv']<0 and v['g27']>.07 and v['acc2']<0

def test_financing_separation():
    v=model()[0]
    stress=model(change={'coupon':.08,'goal26':.20,'goal27':.21})[0]
    equal(v['npv'],stress['npv'])
    assert stress['g26']<v['g26']
    equal(model(change={'goal26':.99})[0]['pre1'],v['pre1'])
    equal(model('Zero')[0]['benefits'],0)
    equal(v['cysales1'],(1427.442*.25+1496.342*.75)/1.1767)

def test_excel_cases():
    log=pd.read_csv(O/'excel_validation.csv')
    ledger=pd.read_csv(O/'ledger.csv').dropna(subset=['formula']).set_index('key')
    assert len(log)==len(ledger)*len(names)
    for case in names:
        obs=log.query('scenario==@case').set_index('key')
        expected=model(case)[0]
        assert set(obs.index)==set(ledger.index)
        np.testing.assert_allclose(obs.value,[expected[k] for k in obs.index],atol=1e-6,rtol=1e-10)
    book=openpyxl.load_workbook(O/'Capgemini_WNS_merger.xlsx',data_only=True)
    assert book['Checks']['B24'].value=='PASS'
    assert book['Control']['B2'].value=='Midpoint'
    assert not any(c.data_type=='e' for sh in book for row in sh for c in row)
    for r in ledger.itertuples():
        equal(book[r.sheet].cell(r.row,r.column).value,r.Midpoint)
    assert len(book['Summary']._charts)==1
