"""Independent totals, accounting identities, lineage and Excel parity."""
import hashlib
from pathlib import Path
import pandas as pd
import numpy as np
import openpyxl
import pytest
from src.history import O,D,docs
from src.intake import check

data=pd.read_csv(O/'source_register.csv',keep_default_na=False,dtype=str)
main=data[data.status=='present'].copy()
main.value=main.value.astype(float)
wide=main.pivot(index=['entity','end'],columns='metric',values='value')

def test_evidence():
    assert data.record_id.is_unique
    assert data.published.max()<'2025-07-07'
    assert len(wide)==10
    assert (data.source_url==data.source_id.map(docs.url)).all()
    assert (data.published==data.source_id.map(docs.published)).all()
    for row in data.to_dict('records'):
        check(row,'original',docs.index)
        if row['parents']:
            ids=row['parents'].split('|')
            assert set(ids)<=set(main.record_id)
            assert max(main[main.record_id.isin(ids)].published)==row['published']
    assert set(data[data.status=='missing'].record_id)==set(pd.read_csv('data/gaps.csv').gap_id)

@pytest.mark.parametrize('company',['WNS','Capgemini'])
def test_identities(company):
    a=wide.loc[company]
    assert len(a)==5
    assert (a.ASSETS==a.LIAB+(a.EQUITY if company=='WNS' else a.TE)).all()
    assert (a.CLOSE-a.OPEN==a.CFO+a.CFI+a.CFF+a.FX).all()
    assert (a.GP==a.REV-a.COST.abs()).all()
    assert (a.FCF==a.CFO-a.CAPEX.abs()).all()
    assert (a.LEASE==a.LC+a.LL).all()
    assert (a.DIL<=a.BASIC).all()
    assert (a[['ISCHK','OPCHK','CFCHK','BSCHK']]==0).all().all()
    np.testing.assert_allclose(a.OPM,a.EBIT/a.REV)
    np.testing.assert_allclose(a.GROWTH.iloc[1:],a.REV.pct_change().iloc[1:])
    if company=='WNS':
        assert (a.REV_NET*1000<a.REV).all()
        assert (a.EBITDA==a.EBIT+a.DA).all()
    else:
        assert (a.OM==a.REV+a.OPEX).all()
        assert (a.OM+a.OTHER==a.EBIT).all()
        assert a.EBITDA.isna().all()

def test_second_read():
    # Separate transcription of statement totals in original currency and scale.
    expected=[[15848,1502,955,21954,1661],[18160,1839,1159,24033,2581],
              [21995,2393,1550,25479,2517],[22522,2346,1668,24700,2525],
              [22096,2356,1677,25660,2526],[912643,135054,102617,1106148,213726],
              [1109800,164060,132101,1164492,187454],[1224262,167323,137308,1504448,204961],
              [1323365,140920,147477,1434073,200828],[1314942,175439,170114,1547503,207161]]
    np.testing.assert_equal(wide[['REV','EBIT','NI','ASSETS','CFO']].to_numpy(),np.array(expected))
    overlap=pd.read_csv(O/'wns_overlap.csv')
    same=overlap[overlap.primary_basis==overlap.alternate_basis]
    assert len(same)>=15 and (same.difference==0).all()

def test_archive():
    for d in pd.read_csv('data/manifest.csv').itertuples():
        p=Path(d.local_path)
        if p.exists():
            assert hashlib.sha256(p.read_bytes()).hexdigest()==d.sha256

def test_workbook():
    book=openpyxl.load_workbook(O/'Historical_analysis.xlsx',data_only=True)
    for company in ['WNS','Capgemini']:
        s=book[company]
        ids={s.cell(i,7).value:i for i in range(5,s.max_row+1)}
        for rec in data[data.company==company].itertuples():
            col=list(wide.loc[company].index).index(rec.end)+2
            val=s.cell(ids[rec.metric],col).value
            if rec.status=='missing':assert val=='n/d'
            else:assert val==pytest.approx(float(rec.value),rel=1e-12)

def test_native_excel_results():
    path=O/'excel_recalculation.csv'
    if not path.exists():pytest.skip('Run src/verify_excel.ps1 with desktop Excel')
    book=openpyxl.load_workbook(O/'Historical_analysis.xlsx',data_only=True)
    results=pd.read_csv(path)
    assert len(results)==len(main[main.kind=='calculated'])+100
    for r in results.itertuples():
        assert r.value==pytest.approx(book[r.sheet].cell(r.row,r.column).value,abs=1e-10)

def test_cash_perimeter_and_asset_notes():
    # W25 balance sheet, funds held for clients, and cash flow footnote.
    np.testing.assert_array_equal(wide.loc['WNS'].BRIDGE,[0,0,0,6853,7145])
    # CG20-CG24 PDF pages 261,281,305,317,419 respectively.
    np.testing.assert_array_equal(wide.loc['Capgemini'].BRIDGE,[-8,-10,-7,-19,-2])
    # Asset roll-forwards, intangible, PPE and lease ROU charges and provisions.
    charges=np.array([[179,158,312],[187,167,318],[202,213,304],[196,209,295],[187,199,297]])
    np.testing.assert_array_equal(wide.loc['Capgemini'].DAI,charges.sum(axis=1))
