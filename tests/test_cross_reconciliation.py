from pathlib import Path
import pandas as pd
import openpyxl as xl
import numpy as np
from validation.validation_config import ATOL,RATE

R=Path('reports')

def test_native_reconciliation():
    for stage in ['before','after']:
        d=pd.read_csv(R/f'cross_{stage}.csv')
        assert len(d)>=9568 and d.Status.eq('PASS').all()
        np.testing.assert_allclose(d['Excel Result'],d['Python Result'],atol=ATOL,rtol=RATE,equal_nan=False)
    i=pd.read_csv(R/'FORMULA_INVENTORY.csv')
    assert len(i)==103 and i.formulas.sum()>=10599
    assert i.errors.eq('none').all() and i.cycle.eq('none').all()
    assert not i.links.any() and not i.book_ref_tokens.any()

def test_integrated_propagation():
    w=xl.load_workbook('release/Acquisition.xlsx')
    assert w['D_Inputs']['B11'].value=='=Inputs!B60'
    assert w['Inputs']['B23'].value=='=H_Capgemini!F6'
    assert w['R_WNS']['B14'].value=='=Inputs!B64/1000'
    probes=pd.read_csv(R/'controls_after.csv').set_index('test')
    assert probes.loc['H_Capgemini,F6,23000','buyer']==23000
    np.testing.assert_allclose(probes.loc['Inputs,B60,150000','price'],53.290395141480616-6.913/46.831409,atol=ATOL,rtol=RATE)
    assert probes.gate.tolist()==['PASS']*8+['REVIEW']*5

def test_review_workbook():
    w=xl.load_workbook(R/'Excel_Python_Reconciliation.xlsx',data_only=True)
    statuses=[c.value for s in w for c in s['F'][3:]]
    assert len(statuses)==1091 and set(statuses)=={'PASS'}
    for s in w:
        for _,x,y,d,p,_,_ in s.iter_rows(min_row=4,values_only=True):
            assert abs(x-y)<=ATOL+RATE*abs(y)
            assert abs(x-y-d)<ATOL
            assert p=='n/m' if not y else abs(p-d/abs(y))<ATOL
