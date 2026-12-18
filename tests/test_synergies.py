import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_single_count(case):
    v=checked_deal(case)
    sales=savings=prev=pv=cost=0
    for i,portion in enumerate([.6,.3,.1,0,0],1):
        def y(k): return v[k+str(i)]
        r=v['salesrun']*v['salescap']*(v['ramp'+str(i)] if i<=3 else 1)
        s=v['saverun']*v['savecap']*(v['cost'+str(i)] if i<=3 else 1)
        avg=(r+sales)/2
        profit=avg*v['cm']+(s+savings)/2
        equal(y('syn'),profit)
        equal(y('integration'),portion*v['intcost'])
        pv+=(profit*(1-v['tax'])-(avg-prev)*v['sywc'])/(1+v['hurdle'])**y('year')
        cost+=(portion*v['intcost']*(1-v['tax'])+(v['later']/3 if i<=3 else 0))/(1+v['arate'])**y('year')
        sales,savings,prev=r,s,avg
    pv+=profit*(1-v['tax'])/v['hurdle']/(1+v['hurdle'])**v['year5']
    equal(v['implementation'],cost)
    equal(v['benefits'],pv)
    equal(v['npv']-checked_deal(case,scale=0)['npv'],pv)

def test_common_break_even():
    v=checked_deal()
    equal(checked_deal(scale=v['capture'])['npv'],0)
    equal(checked_deal('Zero')['benefits'],0)
