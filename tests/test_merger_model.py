import pytest
from validation.reconciliation import checked_deal,equal
from validation.validation_config import CASES

@pytest.mark.parametrize('case',CASES)
def test_statements_and_price(case):
    v=checked_deal(case)
    equity,cash=v['geq'],v['groupcash']
    equal(v['gassets'],equity+v['gliab'])
    for i in range(1,6):
        def y(k): return v[k+str(i)]
        equity+=y('gni')-y('distrib')
        equal(y('equity'),equity)
        equal(y('startcash'),cash)
        cash+=y('cfo')+y('cfi')+y('cff')
        equal(y('bank'),cash)
        equal(y('assets'),y('liabs')+equity)
        equal(y('assets'),sum(y(k) for k in ['allca','ppe','rightassets','noncurrent','goodwill','intangible']))
        equal(y('gni'),y('ebt')-y('taxexp'))
        equal(y('sales'),y('asales')+y('cysales')+y('avgrev'))
        equal(y('cysales'),(.25*v['fysales'+str(i-1)]+.75*y('fysales'))/v['fx'])
    stand=(v['dcfeq']-46)/v['fx']
    npv=stand+v['benefits']-(v['cost']+35)*v['disc']-v['implementation']
    equal(v['npv'],npv)
    equal(checked_deal(case,price=v['maxprice'])['npv'],0)
    equal(v['maxprice'],v['price']+npv/v['factor'])

@pytest.mark.parametrize('changes',[{'fx':0},{'price':-1},{'coupon':-.1},{'scale':-1},{'cm':2},{'price':125},{'ramp1':1.2},{'wtax':float('nan')}])
def test_reject_invalid(changes):
    with pytest.raises(ValueError): checked_deal(**changes)

@pytest.mark.parametrize('bad',[{'fx':-1},{'cm':1.1},{'intcost':float('nan')}])
def test_production_input_guard(bad):
    from src.merger import model
    with pytest.raises(ValueError): model(change=bad)
