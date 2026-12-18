"""Scan native Excel snapshots including embedded chart data and third-party inputs."""
from pathlib import Path
import re, zipfile
from collections import Counter
import pandas as pd
import openpyxl as xl
from openpyxl.formula.translate import Translator
from openpyxl.utils import get_column_letter as col
from validation.cross_audit import R,ledger
d=Path('qa/cross/after')
native=pd.read_csv(d/'native.csv')
inv=[]
flags=[]
base={}
for file in sorted(native.file.unique(),key=lambda x:x=='Acquisition.xlsx'):
    f=d/Path(file).with_suffix('.xlsx')
    w=xl.load_workbook(f)
    with zipfile.ZipFile(f) as z:
        refs=sum(z.read(n).count(b'#REF!') for n in z.namelist() if n.endswith('.xml'))
    for s in w:
        label=s.title
        cells={c.coordinate:c for c in s._cells.values() if c.value is not None}
        formulas={k:c.value for k,c in cells.items() if c.data_type=='f'}
        nums=[k for k,c in cells.items() if c.data_type=='n']
        def flag(addr,reason):
            flags.append([file,label,addr,reason])
        if file=='Acquisition.xlsx':
            for k in base.get(label,set())-formulas.keys():flag(k,'lost formula')
            if label in ['D_Base','D_Bear','D_Bull']:
                for i in range(3,19):
                    for j in range(2,8):
                        k=col(j)+str(i)
                        if k not in formulas:flag(k,'forecast gap')
                        elif j>3 and Translator(formulas['C'+str(i)],origin='C'+str(i)).translate_formula(k)!=formulas[k]:flag(k,'year variant')
        prefixes={'Historical_analysis.xlsx':'H_','WNS_valuation.xlsx':'D_','Relative_valuation.xlsx':'R_','Capgemini_WNS_merger.xlsx':''}
        if file in prefixes:base[prefixes[file]+label]=set(formulas)
        if file in ['Acquisition.xlsx','Capgemini_WNS_merger.xlsx']:
            for t in ledger[ledger.sheet==label].itertuples():
                k=col(t.column)+str(t.row)
                if pd.notna(t.formula) and k not in formulas:flag(k,'missing ledger formula')
                if t.unit=='pct' and '%' not in s[k].number_format:flag(k,'percent')
                if pd.notna(t.formula) and re.sub(r"[ '$]","",str(formulas.get(k,''))[1:].upper())!=re.sub(r"[ '$]","",str(t.formula).upper()):flag(k,'ledger variant')
        blank=set()
        for k,expr in formulas.items():
            for tok in xl.formula.Tokenizer(str(expr)).items:
                if tok.subtype!='RANGE': continue
                sheet,_,span=tok.value.replace('$','').rpartition('!')
                name=sheet.strip("'") or label
                for addr in span.split(':'):
                    if re.fullmatch('[A-Z]{1,3}[0-9]+',addr) and (name not in w.sheetnames or w[name][addr].value is None):blank.add(name+'!'+addr)
        inv.append([file,label,len(formulas),len(nums),','.join(nums[:10]),refs,len(blank),','.join(sorted(blank)[:8])])
pd.DataFrame(flags,columns=['file','sheet','address','reason']).to_csv(R/'formula_exceptions.csv',index=False)
df=pd.DataFrame(inv,columns=['file','sheet','formulas','numbers','sample','book_ref_tokens','blank_candidates','examples']).merge(native,validate='1:1')
df.to_csv(R/'FORMULA_INVENTORY.csv',index=False)
print(len(df),df.formulas.sum(),Counter(x[-1] for x in flags))
print(df.query('blank_candidates>0 or book_ref_tokens>0')[['file','sheet','examples']].head(12).to_string(index=False))
print(df.query('file=="Acquisition.xlsx" and numbers>0')[['sheet','numbers','sample']].to_string(index=False))
