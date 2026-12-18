"""Rebuild Phase 2 from the frozen native-unit extracts."""
from pathlib import Path
import hashlib,re
import pandas as pd
from src.intake import check

D=Path('data/original')
O=Path('outputs')
docs=pd.read_csv(D/'documents.csv').set_index('id')
labels=dict(line.split('|',1) for line in """REV|Revenue including repair payments where applicable
REV_NET|Revenue less repair payments, non-GAAP (USD millions)
COST|Cost of revenue / services rendered
GP|Gross profit
SELL|Selling expenses
ADMIN|General and administrative expenses
OPEX|Operating expenses incl. service costs (Capgemini)
OM|Operating margin amount before other items
OTHER|Other operating income and expenses
NETOPEX|Net operating costs below gross profit, positive
DA|Depreciation and amortization
DAI|Depreciation, amortization and impairment incl. right of use
EBITDA|Operating profit plus D&A
PROXY|Operating profit plus D&A and impairment
EBIT|Statutory operating profit (EBIT convention)
FIN|Net financial result
INTEREST|Interest expense
LEASEINT|Interest on leases
PBT|Income before taxes
TAX|Income tax expense
NI|Consolidated net income
OWN|Income attributable to owners
BASIC|Basic earnings per share
DIL|Diluted earnings per share
CASH|Cash and cash equivalents, balance sheet
AR|Current trade receivables, net, excludes unbilled work
CA|Current assets
GW|Goodwill
IA|Other intangible assets, net
ASSETS|Total assets
CL|Current liabilities
SHORT|Short borrowings (Capgemini includes overdrafts)
CURRENT|Current portion of term debt
ST|Current financial debt excluding leases
LONG|Noncurrent borrowings excluding leases
LC|Current lease liabilities
LL|Noncurrent lease liabilities
LEASE|Lease liabilities, current plus noncurrent
NCL|Noncurrent liabilities
LIAB|Total liabilities
EQUITY|Equity attributable to shareholders
TE|Total equity including minority interests
PRE|Cash before finance costs, taxes and working capital
PAID|Income tax paid
REC|Cash impact of receivables and unbilled revenue
OA|Cash impact of other assets
PAY|Cash impact of accounts payable
CONTRACT|Cash impact of contract liabilities
OL|Cash impact of other liabilities
WC|Operating working capital cash impact
CFO|Net operating cash flow
CAPEX|Gross purchases of tangible and intangible assets
FCF|Operating cash flow less gross capital expenditure
CEP|CEPROCS acquisition
MOL|MOL IPS acquisition and deferred consideration
VUR|Vuram acquisition
OPT|OptiBuy acquisition
SMART|The Smart Cube acquisition
TRANS|Business transfer payment
KIPI|Kipi.ai acquisition
ADJA|Vuram working capital settlement
ADJB|OptiBuy working capital settlement
ADJC|The Smart Cube working capital settlement
ACQ|Business combinations, net investing cash impact
CFI|Net investing cash flow
BUY|Repurchase payments / net own-share payments
DIV|Cash dividends paid
CFF|Net financing cash flow
FX|FX effect on cash flow statement cash
OPEN|Opening cash, cash flow statement perimeter
CLOSE|Closing cash, cash flow statement perimeter
BRIDGE|Cash flow closing balance less balance sheet cash
GROWTH|Annual change in reported revenue
GM|Gross margin
OPM|Operating profit margin
NM|Net profit margin
FCFM|Free cash flow margin
CX|Capital expenditure / revenue
LIQ|Current ratio
LEV|Financial debt / owners' equity excluding leases
CONV|Operating cash flow / consolidated net income
BSCHK|Balance sheet residual
CFCHK|Cash roll-forward residual
ISCHK|Income statement residual
OPCHK|Operating bridge residual""".splitlines())
groups={'Income and expenses':'REV REV_NET COST GP SELL ADMIN OPEX OM OTHER NETOPEX DA DAI EBITDA PROXY EBIT FIN INTEREST LEASEINT PBT TAX NI OWN BASIC DIL',
'Financial position':'CASH AR CA GW IA ASSETS CL SHORT CURRENT ST LONG LC LL LEASE NCL LIAB EQUITY TE',
'Cash flows':'PRE PAID REC OA PAY CONTRACT OL WC CFO CAPEX FCF CEP MOL VUR OPT SMART TRANS KIPI ADJA ADJB ADJC ACQ CFI BUY DIV CFF FX OPEN CLOSE BRIDGE',
'Ratios':'GROWTH GM OPM NM FCFM CX LIQ LEV CONV','Reconciliation':'BSCHK CFCHK ISCHK OPCHK'}
group={k:g for g,keys in groups.items() for k in keys.split()}
def save(df,name):
    df.to_csv(name,index=False,encoding='utf-8')

def build():
    raw=pd.concat([pd.read_csv(D/(x+'_extract.csv')) for x in ['wns','cap']],ignore_index=True)
    assert not raw.duplicated(['source','fy','metric']).any()
    rows=[]; gaps=[]; comparison=[]
    for entity in ['WNS','Capgemini']:
        w=entity=='WNS'
        prior=None
        for y in range(2021 if w else 2020,2026 if w else 2025):
            subset=raw[(raw.fy==y)&raw.source.str.startswith(entity[0])]
            basis='US_GAAP' if w and y>=2024 else 'IFRS'
            selected=subset[(subset.section!='ALT') & ~((subset.source=='W25') & (y==2023))]
            values={}; refs={}
            prefix=f'{entity}-{y}-'
            end=str(y)+('-03-31' if w else '-12-31')
            def put(k,v,s,loc,rule='',parents='',status='present'):
                ratio=group[k]=='Ratios'
                eps=k in ['BASIC','DIL']
                start='' if group[k]=='Financial position' else (f'{y-1}-04-01' if w else f'{y}-01-01')
                desc=labels[k]
                if k=='INTEREST':
                    desc+=(' per income statement' if y>=2024 else ' per operating cash flow reconciliation') if w else (' on borrowings' if y==2024 else ' on borrowings, net as labeled')+', excluding lease interest'
                if k in ('LC','LL','LEASE') and basis=='US_GAAP': desc+=' (operating leases)'
                if k=='ACQ' and w: desc+=', including business transfers and settlements'
                if k=='BUY': desc='Repurchase cash paid' if w else 'Net cash paid for own shares'
                rec=dict(record_id=prefix+k,entity=entity,metric=k,start=start,end=end,published=docs.loc[s,'published'],layer='standalone',kind='calculated' if rule else 'reported',basis='adjusted' if k in ['OM','REV_NET'] else 'model' if rule else 'statutory',standard=basis,currency='NA' if ratio else 'USD' if w else 'EUR',unit='ratio' if ratio else 'money_per_share' if eps else 'money',scale=1 if eps or ratio else 1000 if w and k!='REV_NET' else 1000000,value=v,status=status,source_id=s,locator=loc,parents=parents,rule=rule,scenario='actual',company=entity,fiscal_period=end,financial_metric=k,source_url=docs.loc[s,'url'],document_title=docs.loc[s,'title'],publication_date=docs.loc[s,'published'],page_or_section=loc,accounting_definition=desc,verification_status='unavailable' if status=='missing' else 'formula' if rule else 'issuer disclosure' if k in ('DIV','REV_NET') and w else 'statement extraction',category=group[k])
                check(dict(rec,value=str(v)),'original',docs.index)
                rows.append(rec)
                refs[k]=rec
                if status=='present': values[k]=v
            for r in selected.itertuples():
                if w:
                    loc={'BS':'Consolidated balance sheet / financial position','IS':'Consolidated income statement','CF':'Consolidated cash flows','MD':'MD&A, non-GAAP reconciliation','DIV':'Dividend policy'}[r.section]+' / '+labels[r.metric]
                else:
                    loc='PDF page '+str(r.section)+' / '+r.source_line
                put(r.metric,r.amount,r.source,loc)
            for a in subset[~subset.index.isin(selected.index)].itertuples():
                if a.metric in values:
                    comparison.append([y,a.metric,refs[a.metric]['source_id'],basis,values[a.metric],a.source,'US_GAAP' if a.source=='W25' else 'IFRS',a.amount,a.amount-values[a.metric]])
            rules={'NETOPEX':'GP-EBIT','LEASE':'LC+LL','FCF':'CFO+CAPEX','BRIDGE':'CLOSE-CASH',
                   'GM':'GP/REV','OPM':'EBIT/REV','NM':'NI/REV','FCFM':'FCF/REV','CX':'-CAPEX/REV','LIQ':'CA/CL','LEV':'(ST+LONG)/EQUITY','CONV':'CFO/NI',
                   'CFCHK':'OPEN+CFO+CFI+CFF+FX-CLOSE'}
            if w:
                rules={'ST':'SHORT+CURRENT' if 'SHORT' in values else 'CURRENT','OPEX':'GP-EBIT','WC':'REC+OA+PAY+CONTRACT+OL','ACQ':'+'.join(k for k in 'CEP MOL VUR OPT SMART TRANS KIPI ADJA ADJB ADJC'.split() if k in values),'EBITDA':'EBIT+DA','BSCHK':'ASSETS-LIAB-EQUITY','ISCHK':'PBT-TAX-NI','OPCHK':'REV-COST-GP',**rules}
            else:
                rules={'GP':'REV+COST','ST':'SHORT','LIAB':'NCL+CL','PROXY':'EBIT+DAI','BSCHK':'ASSETS-LIAB-TE','ISCHK':'REV+SELL+ADMIN+COST+OTHER-EBIT','OPCHK':'PRE+PAID+WC-CFO',**rules}
                for k in ['DA','EBITDA']:
                    reason='Combined D&A and impairment line. Pure D&A not isolated in extraction.'
                    put(k,'',refs['DAI']['source_id'],refs['DAI']['locator'],status='missing')
                    gaps.append([prefix+k,entity,k,end,reason,'Use separate proxy only','Verify impairment split in asset notes','Research','open'])
            if w:
                rules.pop('NETOPEX')
            if prior is not None:
                rules['GROWTH']='REV/PRIOR-1'
                values['PRIOR']=prior['value']
                refs['PRIOR']=prior
            prior=refs['REV']
            for k,expr in rules.items():
                inputs=[refs[t] for t in re.findall('[A-Z]+',expr)]
                s=max(inputs,key=lambda x:x['published'])['source_id']
                put(k,eval(expr,{'__builtins__':{}},values),s,'Derived from '+', '.join(dict.fromkeys(x['source_id'] for x in inputs))+' / see parents',expr,'|'.join(x['record_id'] for x in inputs))
                if k=='OPEX': refs[k]['accounting_definition']='Net operating expenses below gross profit'
    df=pd.DataFrame(rows)
    save(df,O/'source_register.csv')
    fields=list(pd.read_csv(D/'facts.csv').columns)
    save(df[fields],D/'facts.csv')
    save(pd.DataFrame(gaps,columns='gap_id entity metric period reason impact next_action owner status'.split()),'data/gaps.csv')
    save(pd.DataFrame(comparison,columns='FY metric primary_source primary_basis primary_USD_thousands alternate_source alternate_basis alternate_USD_thousands difference'.split()),O/'wns_overlap.csv')
    for name,cats in [('ratios',['Ratios']),('checks',['Reconciliation']),('statements',list(groups)[:3])]:
        save(df[df.category.isin(cats)].pivot(index=['company','end','standard'],columns='metric',values='value').reset_index(),O/(name+'.csv'))
    manifest=[]
    for sid,d in docs.iterrows():
        w=sid.startswith('W')
        path=D/'wns_extract.csv' if w else Path('data/raw')/(d.url.split('/')[-1].split('?')[0]+'.pdf')
        manifest.append([sid,'standalone',d.published,'2026-12-14',d.url,path.as_posix(),hashlib.sha256(path.read_bytes()).hexdigest(),'Pending independent review','shared numeric extract only' if w else 'issuer PDF'])
    save(pd.DataFrame(manifest,columns='source_id layer published retrieved url local_path sha256 reviewer archive_scope'.split()),'data/manifest.csv')
    return df

if __name__=='__main__':
    from src.history_excel import workbook
    workbook(build())


