import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_allocation(case):
    v=checked_deal(case)
    basis=v['fysales0']/v['fx']
    uplift=basis*(v['cr']+v['tech']+v['brand'])
    equal(v['uplift'],uplift)
    equal(v['dta'],uplift*v['ppatax'])
    net=(v['we']-409.587)/v['fx']+uplift*(1-v['ppatax'])
    equal(v['netfair'],net)
    equal(v['good'],v['cost']-net)
    for i in range(1,6):
        am=basis*sum(v[k]/v[l] for k,l in [('cr','clife'),('tech','tlife'),('brand','blife')] if i<=v[l])
        uplift-=am
        equal(v['am'+str(i)],am)
        equal(v['ppabook'+str(i)],uplift)
        equal(v['dtl'+str(i)],uplift*v['ppatax'])
        equal(v['goodwill'+str(i)],v['cggw']+v['good'])
