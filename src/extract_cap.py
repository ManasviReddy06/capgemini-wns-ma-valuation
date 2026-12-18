"""Re-extract from five archived URDs using pypdfium2."""
import csv,re
from pathlib import Path
import pypdfium2 as pdf

def parse(line,pos):
    return float(line.split()[pos].replace(',','').replace('(','-').replace(')',''))

def extract():
    rows=[]
    for j,(file,start,note) in enumerate(zip([16754,22708,24133,26225,28667],[218,239,265,279,380],[234,253,279,293,395])):
        doc=pdf.PdfDocument(f'data/raw/{file}.pdf')
        def page(n):
            return doc[n-1].get_textpage().get_text_bounded().replace('\r','').splitlines()
        def add(k,n,l,pos=-1):
            rows.append([f'CG{20+j}',n,k,2020+j,parse(l,pos),l.strip()])
        for offset in [0,2,3]:
            n=start+offset
            lines=[l.strip() for l in page(n) if re.search(r' \(?[\d,]+(?:\.\d+)?\)? *$',l)]
            if offset==0:
                for k,p in zip('REV COST SELL ADMIN OPEX OM OTHER EBIT FIN TAX NI OWN BASIC DIL'.split(),['Revenues','Cost of','Selling','General','Operating expenses','Operating margin','Other operating','Operating profit','Net financial','Income tax','PROFIT FOR','Owners','Basic earnings','Diluted earnings']):
                    add(k,n,next(l for l in lines if l.startswith(p)),-1 if k in ('BASIC','DIL') else -2)
            elif offset==2:
                lines=lines[next(i for i,l in enumerate(lines) if l.startswith('Goodwill')):]
                for k,i in zip('GW IA AR CASH CA ASSETS EQUITY TE LONG LL NCL SHORT LC CL'.split(),[0,1,9,13,14,15,21,23,24,28,30,31,36,38]):
                    add(k,n,lines[i])
            else:
                lines=lines[next(i for i,l in enumerate(lines) if l.startswith('Profit for')):]
                c=next(i for i,l in enumerate(lines) if 'OPERATING ACTIVITIES' in l)
                for k,i in zip('DAI PRE PAID WC CFO CAPEX ACQ CFI DIV BUY CFF FX OPEN CLOSE'.split(),[1,c-6,c-5,c-1,c,c+1,c+4,next(i for i,l in enumerate(lines) if 'INVESTING ACTIVITIES' in l),next(i for i,l in enumerate(lines) if l.startswith('Dividends')),next(i for i,l in enumerate(lines) if l.startswith('Net payments')),-5,-3,-2,-1]):
                    add(k,n,lines[i])
        for k,p in [('INTEREST','interest on borrowings'),('LEASEINT','interest on lease liabilities')]:
            add(k,note,next(l for l in page(note) if p in l.lower() and re.search(r'\(\d+\) *$',l)))
    with open('data/original/cap_extract.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow(['source','section','metric','fy','amount','source_line'])
        w.writerows(rows)

if __name__=='__main__':
    extract()
