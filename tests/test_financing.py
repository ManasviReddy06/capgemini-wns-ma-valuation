import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_repayments(case):
    v=checked_deal(case)
    uses=v['cost']+243.468/v['fx']+v['tfee']
    equal(v['sources'],uses)
    equal(v['fullsrc'],uses+v['legacy'])
    equal(v['fulluse'],v['fullsrc'])
    debt=uses-v['cashuse']
    for i in range(1,6):
        def y(k): return v[k+str(i)]
        equal(y('begin'),debt)
        equal(y('interest'),debt*v['coupon'])
        required=min(debt,v['draw']*v['repay'])
        available=y('free')-y('distrib')-required
        sweep=min(debt-required,max(0,available)*v['sweep'],max(0,y('startcash')+available-v['floor']))
        equal(y('optional'),sweep)
        debt-=required+sweep
        assert debt>=-1e-7
        equal(y('loan'),debt)
        equal(y('loans'),debt+5144)
        equal(y('lev'),y('net')/y('ebitda'))
        equal(y('cover'),y('ebit')/y('grossint'))

def test_immediate_payoff():
    v=checked_deal(repay=1,floor=0)
    equal(v['interest2'],0)
    equal(v['loan1'],0)
