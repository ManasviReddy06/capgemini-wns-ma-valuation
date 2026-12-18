"""Independent label and fiscal-column extraction. PDF numbers are file-page indices, one-based."""
import re
from pathlib import Path
import pandas as pd
import pypdfium2 as pdf

tables=[
('REV COST SELL ADMIN OPEX OM OTHER EBIT FIN TAX NI OWN BASIC DIL',
'REVENUES|cost of|selling|general and|operating expenses|operating margin|other operating|operating profit|net financial|income tax expense|profit for the year|owners of|basic earnings|diluted earnings'),
('GW IA AR CASH CA ASSETS EQUITY TE LONG LL NCL SHORT LC CL',
'goodwill|intangible assets|trade receivables|cash and cash equivalents|total current assets|total assets|equity .attributable|total equity [0-9]|long.term borrowings|non.current lease liabilities|total non.current liabilities|short.term borrowings|current lease liabilities|total current liabilities'),
('DAI PRE PAID WC CFO CAPEX ACQ CFI DIV BUY CFF FX OPEN CLOSE',
'(?:fixed assets and lease;depreciation,;assets )|cash flows from operations before|income tax paid|change in operating working|net cash .*operating activities|acquisitions of property(?!.*net of disposals)|(?:cash and cash equivalents acquired;acquired )|net cash .*investing activities|dividends paid|net payments relating|net cash .*financing activities|effect of exchange|cash and cash equivalents at beginning|cash and cash equivalents at end'),
('INTEREST LEASEINT','(?:net )?interest on borrowings|interest on lease liabilities')]
def extract():
    out=[]
    for y,(file,ispage,interest) in enumerate([(16754,218,234),(22708,239,253),(24133,265,279),(26225,279,293),(28667,380,395)],2020):
        book=pdf.PdfDocument(f'data/raw/{file}.pdf')
        for i,(page,(keys,patterns)) in enumerate(zip([ispage,ispage+2,ispage+3,interest],tables)):
            lines=[' '.join(line.split()) for line in book[page-1].get_textpage().get_text_bounded().splitlines()]
            for key,regex in zip(keys.split(),patterns.split('|'),strict=True):
                rows=[l for l in lines if re.match(regex.replace(";","|"),l,re.I) and re.search(r'\d\)?$',l)]
                if len(rows)!=1:
                    raise ValueError((y,key,ascii(rows)))
                col=-2 if i==0 and key not in ('BASIC','DIL') else -1
                val=rows[0].split()[col].replace(',','').replace('(','-').replace(')','')
                out.append([f'CG{y%100}',f'PDF {page}',key,y,float(val)])
        book.close()
    return pd.DataFrame(out,columns=['source','section','key','fy','reported'])
if __name__=='__main__':
    extract().to_csv('verification/cap_review.csv',index=False)
