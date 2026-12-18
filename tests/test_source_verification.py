from pathlib import Path
from openpyxl import load_workbook
import pandas as pd
import numpy as np
import pytest
from verification import register as r

def test_review_integrity():
    df=r.read('reports/VERIFIED_FINANCIAL_DATA.csv')
    assert not df.verification_status.eq('Mismatch').any()
    assert df.direct_source_url.str.startswith('https://').all()
    assert df[['source_document','publication_date','page_or_section','accounting_definition']].notna().all().all()
    assert (df.publication_date.gt('2025-07-07')==df.layer.eq('Subsequent')).all()
    historical=df.query("layer=='Historical'")
    assert len(historical)==671 and historical.verification_status.eq('Matched').sum()==453
    missing=df.query("verification_status=='Unresolved'")
    assert set(missing.company)=={'Capgemini'} and set(missing.financial_metric)=={'DA','EBITDA'}
    assert len(missing)==10 and missing.project_value.isna().all()
    tested=df[df.difference.notna()]
    ref=tested.independent_calculation.fillna(tested.reported_value*tested.source_to_project_factor)
    np.testing.assert_allclose(ref,tested.project_value,rtol=0,atol=1e-10,equal_nan=False)
    assert len(tested)==1014
    assert df.query("layer=='Subsequent'").classification.eq('management_forecast').sum()==19

def test_workbook_review():
    b=load_workbook('reports/Financial_Source_Register.xlsx',read_only=True,data_only=True)
    assert list(b['Review'].values)[12][1:]==(1028,760,238,16,4,10,0)
    count=0
    for s in list(b)[1:]:
        for row in s.iter_rows(min_row=4):
            assert not any(c.data_type=='e' for c in row)
            if row[6].value not in ['Unresolved','Context']:
                assert row[5].value==0,(s.title,row[1].value,row[5].value)
                count+=1
    assert count==1014
    b.close()

def test_archive_reverification():
    if not Path('data/raw/28667.pdf').exists():
        pytest.skip('Local issuer and market archives required')
    r.rows.clear()
    r.history()
    r.deal()
    r.peers()
    r.bridges()
    r.subsequent()
    assert len(r.rows)==1028
    assert not [a for a in r.rows if a['verification_status']=='Mismatch']

def test_later_inputs_do_not_enter_original():
    f=r.read('data/post/verified_review.csv')
    assert len(f)==101 and f.layer.eq('Subsequent').all()
    co=f.set_index('financial_metric').reported_value
    assert co.PAID-co.NET0==co.GW0
    assert co.PAID1-co.NET1==co.GW1
    assert co.ACCRUAL+co.FUTURE_EXP==co.AWARD_EST
    assert co.INTANG0+co.CUSTOMER+co.TECHNOLOGY==co.INTANG1
    assert co.NET1-co.NET0==co.GW0-co.GW1
    assert all(k not in Path('src/'+file+'.py').read_text(encoding='utf8') for file in ['valuation','merger','risk','relative'] for k in ['data/post','verified_review.csv','VERIFIED_FINANCIAL_DATA.csv'])
