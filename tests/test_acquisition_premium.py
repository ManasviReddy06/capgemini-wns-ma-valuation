import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_deal_claims(case):
    v=checked_deal(case)
    equal(v['premium'],76.5/65.38-1)
    equal(v['fdusd'],76.5*(42.893906+1.160368+1.973649))
    equal(v['cost'],76.5*(42.893906+1.160368+1.973649*.2)/1.1767)
    equal(v['evfd'],v['fdusd']+243.468-106.902-156.913)
    equal(v['fdusd'],(v['cost']+v['later'])*v['fx'])

def test_at_market():
    equal(checked_deal(price=65.38)['premium'],0)
