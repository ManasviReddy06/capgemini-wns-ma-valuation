from pathlib import Path
import hashlib
import pytest
import openpyxl
import pandas as pd
import numpy as np
from src.stress import calc
from src.platform_model import BASE,evaluate

def test_publication_and_workbook_controls():
    for name in ['outputs/merger/Capgemini_WNS_merger.xlsx','release/Acquisition.xlsx']:
        w=openpyxl.load_workbook(name)
        assert 'Deal!B31' in w['Checks']['B17'].value
        assert 'Inputs!B6>0' in w['Checks']['B21'].value
        assert 'INVALID' in w['Deal']['B5'].value
    w=openpyxl.load_workbook('outputs/valuation/WNS_valuation.xlsx')
    assert 'B53>0' in w['Inputs']['B50'].value
    assert 'INVALID' in w['Inputs']['B55'].value
    for price in [85,125]:
        v,_,_=evaluate(dict(BASE,price=price,fixed_share=False))
        assert v['capacity']<0
        assert bool(v['bond']>v['facility'])==(price==125)

@pytest.mark.parametrize('kw',[dict(cm=1.2),dict(cashuse=9999),dict(growth=-1),dict(sweep=2),dict(g=-.01),dict(taxrate=2)])
def test_outside_stress_domain(kw):
    with pytest.raises(ValueError):calc(**kw)

def test_release_files():
    for row in Path('release/SHA256SUMS.txt').read_text().splitlines():
        digest,name=row.split('  ')
        assert hashlib.sha256((Path('release')/name).read_bytes()).hexdigest()==digest,name

def test_paths_and_decision_totals():
    a=pd.read_parquet('outputs/risk/draws.parquet')
    y=pd.read_csv('reports/stress/npv.csv')
    np.testing.assert_allclose(y.npv,a.npv,rtol=0,atol=1e-7)
    w=openpyxl.load_workbook('reports/Scenario_Analysis.xlsx',data_only=True)
    d=pd.read_csv('reports/stress/scenarios.csv',index_col=0)
    for i,(key,v) in enumerate(d.iterrows(),4):
        row=[c.value for c in w['Decision'][i]]
        assert row[0]==key and row[3]==('Creates' if v.npv>0 else 'Destroys' if v.npv<0 else 'Neutral')
        np.testing.assert_allclose([row[1],row[2],*row[4:8]],[v.npv,v.npv-d.npv.iloc[0],v.maxprice,v.lowcover,v.peak,v.loan5],rtol=0,atol=1e-7)
        assert row[8]==('Review' if v.lowcover<6 or v.peak>1.5 or v.loan5>1e-6 else 'Clear')
