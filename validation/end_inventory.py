"""Read-only package checks. Omit virtualenv, temporary rebuilds and deprecated bundles."""
from pathlib import Path
import ast,hashlib,csv,zipfile,re
from xml.etree import ElementTree as ET
from urllib.parse import unquote
import pypdfium2 as pdf
import openpyxl as xl
from collections import Counter
import pandas as pd
out=Path('reports/END_INVENTORY.csv')
rows=[]
for p in sorted(Path('.').rglob('*')):
    if p.parts[0] in {'.git','.venv','.pytest_cache','qa','Applications'} or not p.is_file() or p.name.startswith('~$'):continue
    ext=p.suffix.lower()
    if ext not in ['.py','.xlsx','.pptx','.docx','.md','.pdf','.xls','.csv','.mjs','.ps1','.html','.png','.parquet'] or p==out:continue
    if p.parts[:2]==('data','raw') and ext not in ['.xls','.xlsx']:continue
    data=p.read_bytes()
    desc='file digest'
    if ext=='.py':
        tree=ast.parse(data,filename=str(p))
        compile(tree,str(p),'exec')
        desc=str(sum(isinstance(n,ast.FunctionDef) for n in ast.walk(tree)))+' functions, syntax checked'
    if ext in ['.xlsx','.docx','.pptx']:
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None
            for n in z.namelist():
                if n.endswith(('.xml','.rels')):ET.fromstring(z.read(n))
            desc='CRC and XML pass'
        if ext=='.xlsx':
            w=xl.load_workbook(p,data_only=True,read_only=True)
            errors=[(s.title,c.coordinate) for s in w for row in s for c in row if c.data_type=='e']
            assert not errors,(p,errors[:3])
            desc+=f', {len(w.sheetnames)} sheets, no cached Excel errors'
            w.close()
    if ext=='.pdf':
        doc=pdf.PdfDocument(str(p))
        pages=[page.get_textpage().get_text_range() for page in doc]
        assert all(t.strip() for t in pages)
        desc=f'{len(pages)} pages with text'
        if p.parts[0]=='release':
            assert all(s in ' '.join(pages) for s in ['67.95','12.14','330.31'])
            desc+=', three headline figures found'
        doc.close()
    if ext=='.md':
        broken=[k for k in re.findall(r'\]\(([^)]+)\)',data.decode('utf8')) if not k.startswith(('https:','http:','mailto:','#')) and not (p.parent/unquote(k.split('#')[0])).exists()]
        desc='local links checked'+(' missing '+str(broken) if broken else '')
        if broken:print(p,broken[:3])
    if ext=='.csv':
        with p.open(encoding='utf-8-sig',newline='') as f:
            reader=csv.reader(f)
            header=next(reader,[])
            widths=Counter(len(row) for row in reader if row)
            desc=f'{sum(widths.values())} rows, widths {dict(widths)}'
            if set(widths)-{len(header)}:print(p,desc)
    rows.append([p.as_posix(),ext,hashlib.sha256(data).hexdigest(),desc])
with out.open('w',encoding='utf8',newline='') as f:
    a=csv.writer(f);a.writerow(['path','extension','sha256','check']);a.writerows(rows)
print(Counter(row[1] for row in rows))
