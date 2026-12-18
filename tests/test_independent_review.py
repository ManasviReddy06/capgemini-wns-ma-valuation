from pathlib import Path
import pandas as pd
import pytest
from src import risk, stress
from src.merger import model
from validation.independent_replay import rebuild

@pytest.mark.parametrize("bad", [dict(price=-1),dict(arate=-1),dict(ramp1=1.5),dict(cost2=.1),
                                dict(tax=1),dict(salesrun=0,saverun=0),dict(dil=1)])
def test_invalid_merger_inputs(bad):
    with pytest.raises(ValueError):
        model(change=bad)

def test_solver_endpoint_and_interface():
    from src.platform_model import BASE,evaluate
    assert model(change={'price':0})[0]['npv']>0
    with pytest.raises(ValueError):
        evaluate(dict(BASE,price=0,fixed_share=False))

def test_zero_delivery_supported():
    assert model(change=dict(scale=0))[0]['benefits']==0

@pytest.mark.parametrize('bad',[dict(margin=1.2),dict(bmargin=1),dict(shift=.9)])
def test_margin_bound(bad):
    with pytest.raises(ValueError):
        stress.calc(**bad)

def test_price_path():
    x=risk.spec[['mode']].T
    with pytest.raises(ValueError):
        risk.simulate(x.assign(offer=55))
    assert risk.simulate(x,offer=55).npv.iloc[0]>0
    assert rebuild(x).npv.iloc[0]==pytest.approx(risk.V['npv'],abs=1e-7)

def test_provisional_bridge():
    f=pd.read_csv('data/post/variances.csv').set_index('ledger_key').later_minus_model
    assert f['cost']-f['netfair']==pytest.approx(f['good'])
    assert 'EUR 726.67m lower and consideration EUR 15.73m lower' in Path('data/post/matrix.csv').read_text(encoding='utf8')
