import pandas as pd
from openpyxl import load_workbook
from validation.reconciliation import equal,checked_deal

def test_native_formula_cells_and_values():
    f='release/Acquisition.xlsx'
    expr=load_workbook(f)
    cache=load_workbook(f,data_only=True)
    assert not expr._external_links
    ledger=pd.read_csv('outputs/merger/ledger.csv').dropna(subset=['formula'])
    v=checked_deal()
    assert len(ledger)>500
    for a in ledger.itertuples():
        c=expr[a.sheet].cell(a.row,a.column)
        assert c.data_type=='f',a.key
        equal(cache[a.sheet][c.coordinate].value,v[a.key],a.key)
    for sheet in expr:
        for row in sheet:
            for cell in row:
                if cell.data_type=='f':
                    assert '#REF!' not in cell.value
                    saved=cache[sheet.title][cell.coordinate]
                    assert saved.data_type!='e'
                    if saved.value is None:
                        assert sheet.title=='R_Deals' and cell.coordinate in ('J4','J5','J7')
                        assert sheet[f'E{cell.row}'].value is None
                        assert cell.value.startswith(f'=IF(ISNUMBER(E{cell.row}),') and cell.value.endswith(',"")')
                        assert pd.isna(pd.read_csv('data/original/relative/deals.csv').iloc[cell.row-3].ev_sales)
    assert cache['Decision']['B11'].value=='PASS'
    expr.close()
    cache.close()
