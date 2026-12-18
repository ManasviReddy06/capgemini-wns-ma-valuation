import pytest
from src.valuation import rates,x
from validation.reconciliation import equal,RATE

def test_hand_calculated_capm():
    # 100% equity, unit beta, 4% Treasury and 5% premium
    a=dict(x,rf=.04,erp=.05,service=1,tech_weight=0,debt_weight=0,spread=.02)
    equal(rates(a,.25),[1,1,.09,.06,.09],'unlevered example',RATE)
    equal(rates(dict(a,debt_weight=.25),.25),[1,1.25,.1025,.06,.088125],'levered example',RATE)
    equal(rates(x,.21),[.971,1.0377034782608696,.08843256060869564,.056,.08489715576],'USD base',RATE)

@pytest.mark.parametrize('k,v',[('debt_weight',1),('debt_weight',-.1),('tech_weight',1.1),('spread',-.01)])
def test_rate_rejection(k,v):
    with pytest.raises(ValueError): rates(dict(x,**{k:v}),.21)

@pytest.mark.parametrize('t',[1.2,-.1,float('nan')])
def test_bad_tax(t):
    with pytest.raises(ValueError): rates(x,t)
