from pathlib import Path
import zipfile
import numpy as np
import pandas as pd
from openpyxl import load_workbook
from pptx import Presentation
from docx import Document
from src.publication import v,r,t,d,h,f,q,pages,O,bridge,npvs
from src.retrospective import verify

def test_release_book():
    assert verify()==80
    p=O/'Acquisition.xlsx'
    assert not any('externalLinks/' in name for name in zipfile.ZipFile(p).namelist())
    w=load_workbook(p,read_only=True,data_only=True)
    assert len(w.sheetnames)==40 and w['Decision']['B11'].value=='PASS'
    assert not [(s.title,c.coordinate) for s in w for row in s for c in row if c.data_type=='e']
    for a in pd.read_csv('outputs/valuation/sensitivity.csv').itertuples():
        price=w['D_Sensitivity'].cell((7 if a.axis=='discount' else 17)+a.i,4+a.j).value
        np.testing.assert_allclose(price,a.price,rtol=0,atol=1e-7)
    for n,a in enumerate(['price','premium','intrinsic','benefits','npv','maxprice','g26','g27'],3):
        y=d.loc['Base','price'] if a=='intrinsic' else v[a]
        np.testing.assert_allclose(w['Decision'][f'B{n}'].value,y,atol=1e-8,rtol=0)
    for i,row in enumerate([1,2,0,3,4,6,7,5,8,9,10,11,12,13],3):
        ref=pd.read_csv('outputs/relative/football_field.csv').iloc[row]
        np.testing.assert_allclose([w['R_Summary'].cell(i,c).value for c in [2,3,4]],ref[['low','center','high']].astype(float),atol=1e-7,rtol=0)
    w.close()

def test_charts():
    deck=Presentation(O/'Pitchbook.pptx')
    assert len(deck.slides)==18
    assert len([a for a in zipfile.ZipFile(O/'Pitchbook.pptx').namelist() if a.endswith('.xlsx')])==10
    def vec(k):return [v[k+str(j)] for j in range(1,6)]
    rev=pd.read_csv('outputs/valuation/reverse.csv').iloc[0]
    z=t.loc[['wacc','growth','margin','savecap','intcost']]
    expected={2:[[d.loc['Base','price'],v['close'],v['maxprice'],v['price']]],
        5:[h[h.company=='WNS'].REV_NET],6:[d.price,d.exit_price],
        7:[[.05,.14],[rev.growth,rev.margin]],
        8:[pd.read_csv('outputs/relative/football_field.csv').iloc[[1,6,10,11]].center],
        10:[vec('contrib'),vec('avgcost')],11:[vec('acc'),vec('post')],
        14:[r.positive],15:[abs(z.P90-z.P10)],16:[[v['good'],q.GW0,q.GW1]]}
    for i,slide in enumerate(deck.slides,1):
        for s in slide.shapes:
            if s.has_chart:np.testing.assert_allclose([list(a.values) for a in s.chart.series],expected.pop(i),rtol=0,atol=1e-8)
            if s.has_text_frame: assert chr(92)+'n' not in s.text
    assert not expected

def test_published_tables():
    for name,expected in [('Research',[a[3] for a in pages]),('Board_memo',[bridge,npvs])]:
        doc=Document(O/(name+'.docx'))
        values=[[[c.text for c in row.cells] for row in table.rows] for table in doc.tables]
        for target in expected:assert target in values
        if name=='Board_memo':
            prose=' '.join(a.text for a in doc.paragraphs)
            assert 'October 17' not in prose and '€2,416' not in prose
    assert len(pages)==25
    assert '12.14%' in (O/'Portfolio.md').read_text(encoding='utf8')
