import pytest
from src.platform_model import BASE, evaluate, paths, r
from validation.reconciliation import equal

@pytest.mark.parametrize('change',[{'price':80.},{'growth':4.,'margin':12.},{'fx':1.1,'coupon':6.},
    {'scale':0.},{'intcost':180.,'delay':2},{'salesrun':170.,'saverun':40.,'scale':80.},
    {'fixed_share':True,'debt':90.},{'wacc':10.,'g':2.}])
def test_interface_matches_mode(change):
    p={**BASE,'fixed_share':False,**change}
    v,d,_=evaluate(p)
    row=paths(p,r.spec[['mode']].T).iloc[0]
    for k in ['npv','g26','g27','lev1','benefits','maxprice','dcfeq','finite']:
        equal(row[k],v[k],k)
    equal(v['dcfeq'],d['equity'])
    equal(v['premium'],p['price']/65.38-1)

@pytest.mark.parametrize('change',[{'price':float('inf')},{'fx':0},{'delay':.5},{'g':9.}])
def test_invalid_controls(change):
    with pytest.raises(ValueError): evaluate({**BASE,'fixed_share':False,**change})
