import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_earnings_per_share(case):
    v=checked_deal(case)
    for i in range(1,6):
        def y(k): return v[k+str(i)]
        owner=y('gni')-v['minor']
        equal(y('eps'),owner/v['basic'])
        equal(y('deps'),owner/v['dil'])
        equal(y('acc'),owner/y('ani')-1)
        equal(y('neps'),y('norm')/v['basic'])
        equal(y('pre'),(y('norm')-y('syn')*(1-v['tax']))/y('anorm')-1)
        equal(y('post'),y('norm')/y('anorm')-1)
    equal(v['g26'],v['pre1'])
    equal(v['g27'],v['post2'])
