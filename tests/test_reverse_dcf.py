import pytest
from scipy.optimize import bisect
from audit.recalculate import standalone
from src.valuation import cases,reverse,x
from validation.reconciliation import equal

@pytest.mark.parametrize('k',['growth','margin'])
def test_independent_reverse(k):
    c=dict(cases.loc['Base'])
    root=bisect(lambda z:standalone(**dict(c,**{k:z}))[0]['price']-76.50,.001,.5)
    equal(reverse(c,k),root,tol=1e-10)
    with pytest.raises(ValueError): reverse(c,k,dict(x,offer=100000))
