import io
import zipfile
import numpy as np
import pandas as pd
import pytest
import pypdfium2 as pdf
from streamlit.testing.v1 import AppTest
from src.platform_model import BASE,V,evaluate,paths,r,bundle
from audit import recalculate as a

def test_independent_replay():
    a.R.clear()
    a.deterministic()
    a.history()
    a.relative()
    a.risk()
    assert len(a.R)==1004
    assert all(row[-1] for row in a.R)

def test_archive_comparisons():
    if not any(a.Path('data/raw').glob('*.pdf')) and not a.Path('data/raw/relative').exists():
        pytest.skip('Local issuer PDF and quote archives required')
    a.R.clear()
    a.archive_reports()
    a.archive_quotes()
    assert len(a.R)==228 and all(row[-1] for row in a.R)

def test_guard_calculated_results():
    for key in ('npv','fywc0','madeup'):
        with pytest.raises(ValueError):
            r.m.model(change={key:123})

def test_export_and_funding():
    p=dict(BASE,price=80.,fixed_share=False)
    v,d,f=evaluate(p)
    with zipfile.ZipFile(io.BytesIO(bundle(p,v,d,f,{},pd.DataFrame(),{'Trial':(p,{})}))) as z:
        expected=100*v['draw']/v['uses']
        assert pd.read_csv(z.open('inputs.csv')).debt[0]==pytest.approx(expected)
        assert float(pd.read_csv(z.open('saved_inputs.csv'),index_col=0).loc['debt','Trial'])==pytest.approx(expected)
    assert paths(dict(p,price=125.),r.spec[['mode']].T).funding_alert.all()

def test_announcement_benchmark_frozen():
    app=AppTest.from_file('../app.py',default_timeout=90).run()
    app.radio[0].set_value('Post-Acquisition Review').run()
    app.number_input(key='coupon').set_value(8.).run()
    assert not app.exception and not app.error
    assert list(app.dataframe[-1].value['Frozen midpoint'])==[f"{V[k]:.2%}" for k in ['g26','g27']]

def test_pdf_evidence():
    for file,n in [('Research',29),('Board_memo',2),('Pitchbook',18),('Portfolio',1)]:
        doc=pdf.PdfDocument('release/'+file+'.pdf')
        assert len(doc)==n
        text=' '.join(page.get_textpage().get_text_bounded() for page in doc)
        for token in (f"{abs(V['npv']):.1f}",f"{V['maxprice']:.2f}",f"{V['price']:.2f}",'12.14'):
            assert token in text
        doc.close()


def test_secondary_transcription():
    # W23 20-F and W25 10-K audited income and cash flows, USD thousands
    h=pd.read_csv('outputs/statements.csv').query("company=='WNS'").sort_values('end')
    np.testing.assert_array_equal(h[['REV','EBIT','CFO','CAPEX']],[
        [912643,135054,213726,-26530],[1109800,164060,187454,-28327],
        [1224262,167323,204961,-44951],[1323365,140920,200828,-54283],
        [1314942,175439,207161,-54117]])

def test_beta_archive():
    if not a.Path('data/raw/betas24.xls').exists():
        pytest.skip('Local NYU workbook required')
    import xlrd
    s=xlrd.open_workbook('data/raw/betas24.xls').sheet_by_name('Industry Averages')
    assert [s.cell_value(i,7) for i in (23,29)]==[.92,1.09]
