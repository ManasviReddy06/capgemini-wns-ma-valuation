"""Build a source-to-model comparison. Run from repository root."""
from pathlib import Path
import pandas as pd
import numpy as np
import xlrd, json, hashlib, ast, operator
from .cap_review import extract
V=Path('verification')
D=Path('data/original')
P=Path('data/post')
out=Path('reports')
out.mkdir(exist_ok=True)
rows=[]
def read(p):
    return pd.read_csv(p,keep_default_na=False,na_values=[''])
def sources(file,id='id'):
    return read(file).set_index(id,verify_integrity=True)
docs=sources(D/'documents.csv')
ledger=sources(D/'merger_cases.csv','driver')
merger=read('outputs/merger/ledger.csv').dropna(subset=['key']).set_index('key')
def add(layer,co,key,period,reported,project,ccy,unit,doc,url,date,section,definition,kind='Reported',why='',calc=None,factor=1,status=None):
    benchmark=calc if calc is not None else reported
    diff=None
    if pd.notna(benchmark) and pd.notna(project):
        diff=float(project)-float(benchmark)*factor
        if abs(diff)<1e-10: diff=0.
        if diff!=0:status='Mismatch'
        if status is None:status='Recomputed' if calc is not None else 'Matched'
    elif status is None:status='Unresolved'
    if not why and factor!=1: why=f'Source value times {factor:g} converts to project units.'
    if layer=='Subsequent':
        assert str(date)>'2025-07-07'
    else: assert str(date)<='2025-07-07'
    rows.append(dict(layer=layer,company=co,financial_metric=key,fiscal_year=str(period)[:4],period=period,
        reported_value=reported,project_value=project,difference=diff,currency=ccy,unit=unit,
        verification_status=status,classification=kind,source_document=doc,direct_source_url=url,
        publication_date=date,page_or_section=section,accounting_definition=definition,
        discrepancy_explanation=why,independent_calculation=calc,source_to_project_factor=factor))
def unit(u,s):
    return {1:'',1000:'thousand ',1000000:'million ',1000000000:'billion '}[int(s)]+u
def formula(rule,values):
    ops={ast.Add:operator.add,ast.Sub:operator.sub,ast.Div:operator.truediv}
    def walk(node):
        if isinstance(node,ast.Name):return values[node.id]
        if isinstance(node,ast.Constant) and node.value==1:return 1
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return -walk(node.operand)
        return ops[type(node.op)](walk(node.left),walk(node.right))
    return walk(ast.parse(rule,mode='eval').body)

def history():
    f=read('outputs/source_register.csv')
    cap=extract()
    assert len(cap)==220
    cap.to_csv(V/'cap_review.csv',index=False)
    direct=pd.concat([cap,read(V/'wns_review.csv')]).set_index(['source','fy','key'],verify_integrity=True)
    assert len(direct)==453
    for co,h in f.groupby('entity'):
        prev=None
        for end,g in h.groupby('end'):
            y=int(end[:4])
            values={'PRIOR':prev}
            for r in g.query("status=='present' and kind=='reported'").itertuples():
                values[r.metric]=direct.loc[(r.source_id,y,r.metric),'reported']
            todo=dict(zip(g[g.kind=='calculated'].metric,g[g.kind=='calculated'].rule))
            while todo:
                before=len(todo)
                for k,rule in list(todo.items()):
                    try:values[k]=formula(rule,values)
                    except KeyError: continue
                    del todo[k]
                assert len(todo)<before,todo
            prev=values['REV']
            for a in g.itertuples():
                item=(a.source_id,y,a.metric)
                where=a.locator
                why=''
                if a.status=='missing':
                    why='Issuer combines depreciation, amortization and impairment. No clean amount in the selected statement.'
                elif a.kind=='reported':
                    loc=direct.loc[item,'section']
                    where=({'IS':'Income statement','BS':'Balance sheet','MD':'MD&A repair reconciliation','DIV':'Dividend policy','CF':'Cash flow statement'}.get(loc,loc))+' / '+a.accounting_definition
                    if a.metric=='DIV' and co=='WNS': why='Issuer states no dividends paid. Zero reflects explicit policy history.'
                    if a.metric=='INTEREST' and co=='WNS' and y<2024: why='Cash flow add-back. Finance expense has broader scope.'
                    if a.metric=='OPEN' and co=='WNS' and y==2024:why='US GAAP includes restricted cash. Prior IFRS close differs by USD 9,411 thousand.'
                else: where=a.rule+' / '+a.category
                val=values.get(a.metric)
                add('Historical',co,a.metric,end,val if a.kind=='reported' else None,a.value,a.currency,
                    unit(a.unit,a.scale),a.document_title,a.source_url,a.published,where,a.accounting_definition,
                    a.kind.title()+' / '+a.standard,why,calc=val if a.kind=='calculated' else None)
    for i,(page,funds,derivative,reported) in enumerate([(261,338,0,-4904),(281,385,3,-3224),(305,386,3,-2566),(317,161,2,-2047),(419,268,-20,-2107)]):
        doc=docs.loc['CG'+str(20+i)]
        end=str(2020+i)+'-12-31'
        h=f[(f.entity=='Capgemini') & (f.end==end)].set_index('metric').value
        project=h.CASH+funds-h.ST-h.LONG+derivative
        add('Bridges','Capgemini','Net cash / (debt)',end,reported,project,'EUR','million money',doc.title,doc.url,doc.published,
            f'PDF {page} / Net debt','Cash plus cash management assets less total borrowings including overdrafts plus derivatives.',
            'Issuer APM bridge',f'Cash management {funds}, signed derivatives {derivative}. Supplemental reconstruction using historical balance sheet inputs. Model forecast excludes derivatives.',status='Recomputed')
        if reported!=project: raise ValueError(('Net debt reconciliation',end,reported,project))
    for a in read('validation/equity_movements.csv').itertuples():
        doc=docs.loc[a.source_id]
        rebuilt=a.opening+a.owner_movements+a.direct_equity+a.income
        add('Equity',a.company,'Closing retained balance',a.end,a.closing,a.closing,a.currency,unit('money',a.scale),
            doc.title,doc.url,doc.published,a.locator,'Retained earnings plus other reserves' if a.company=='Capgemini' else 'Retained earnings',
            a.standard,'Supplementary equity schedule. Opening plus net movements plus profit.',calc=rebuilt)
def peers():
    d=D/'relative'
    ref=sources(d/'sources.csv','source')
    reviewed=read(V/'peer_review.csv').set_index(['source','period','key'],verify_integrity=True)
    for file in ['flows','balances']:
        data=read(d/(file+'.csv'))
        keys=data.columns[(5 if file=='balances' else 4):-1].tolist()+(['shares'] if file=='balances' else [])
        for a in data.to_dict('records'):
            period=a.get('period',a.get('as_of'))
            doc=ref.loc[a['source']]
            for key in keys:
                if pd.isna(a[key]):continue
                b=reviewed.loc[(a['source'],period,key)]
                share=key=='shares'
                desc={'common_income':'Income attributable to ordinary shareholders','ebit':'Operating income',
                  'da':'Depreciation or combined D&A as presented','extra_amort':'Separate intangible amortization',
                  'step_up':'Incremental depreciation excluded from base depreciation','cfo':'Operating cash flow',
                  'capex':'Cash purchases of property and equipment','nci':'Noncontrolling interests',
                  'shares':'Period-end shares outstanding'}.get(key,key.replace('_',' '))
                add('Peers',a['ticker'],key,period,b.reported,a[key],'NA' if share else 'USD',
                    unit('shares' if share else 'money',a['share_scale' if share else 'usd_scale']),doc.document,
                    doc.url,doc.published,doc.locator+' / '+desc,desc,
                    str(a['months'])+' months' if file=='flows' else 'Closing balance')
    for a in read(d/'prices.csv').itertuples():
        raw=Path('data/raw/relative/'+a.ticker+'.json').read_bytes()
        assert hashlib.sha256(raw).hexdigest()==a.sha256
        data=json.loads(raw)['chart']['result'][0]
        dates=pd.to_datetime(data['timestamp'],unit='s',utc=True).tz_convert('America/New_York').strftime('%Y-%m-%d').tolist()
        for dt,p in [(a.session,a.close_usd),(a.previous_date,a.previous_close)]:
            quote=data['indicators']['quote'][0]['close'][dates.index(dt)]
            add('Market',a.ticker,'Unadjusted close',dt,round(quote,2),p,'USD','per share','Yahoo Finance historical chart',a.url,dt,
                'Regular session / indicators.quote.close','Unadjusted close to nearest cent','Market observation',
                'Archived vendor series. Date is the trading session. Independent exchange tape unavailable.',status='Vendor replay')
    deals={'Sykes':('JPM',10.3,2157,1.2),'OneLink':('JPM',14.8,None,None),'Health Advocate':('JPM',13.5,None,None),
         'Webhelp':('WH',4800/500,4800,4800/3000),'Majorel':('TP',8.3,None,None),'Intelenet':('R1',12,1000,2.2),'Convergys':('R1',7.9,2767,1)}
    for a in read(d/'deals.csv').itertuples():
        sid,*values=deals[a.target]
        for k,b in zip(['ev_ebitda','ev_usdm','ev_sales'],values):
            if b is None:continue
            doc=ref.loc['R1' if a.target=='Sykes' and k!='ev_ebitda' else sid]
            calc=a.target=='Webhelp' and k!='ev_usdm'
            add('Precedents',a.target,k,a.announced,None if calc else b,getattr(a,k),'USD' if k=='ev_usdm' else 'NA',
                'million money' if k=='ev_usdm' else 'multiple',doc.document,doc.url,doc.published,doc.locator,a.definition,
                a.group,'Forward EV 4,800 divided by 500 EBITDA or 3,000 sales, USD millions.' if calc else '',calc=b if calc else None)
def deal():
    val=sources(D/'valuation_sources.csv')
    refs=sources(D/'merger_evidence.csv')
    betas=xlrd.open_workbook('data/raw/betas24.xls').sheet_by_name('Industry Averages')
    mult=xlrd.open_workbook('data/raw/vebitda24.xls').sheet_by_name('Industry Averages')
    data=dict(rf=4.35,erp=4.33,service=betas.cell_value(23,7),tech=betas.cell_value(29,7),
        investments=156913,contingent=482,issued=46396722,treasury=2800000,awards=3234687,may=46416689,weighted=45891262,
        guide_shares=44.9,guide_low=1352,guide_high=1404,offer=76.50,bpo=-39,mult_service=mult.cell_value(22,3),
        mult_tech=mult.cell_value(28,3),note_rsus=3190697,impairment=30882)
    for a in read(D/'valuation_inputs.csv').itertuples():
        if a.source=='A':continue
        r=val.loc[a.source]
        url='https://fred.stlouisfed.org/data/DGS10' if a.key=='rf' else r.url
        title=dict(T03='Federal Reserve DGS10',W25='WNS Form 10-K',G24='WNS FY25 results, SEC exhibit 99.1',A07='Acquisition announcement',I10='ISG Index Q1',B25='NYU industry betas',M25='NYU EV multiples',E17='Damodaran Data Update 2')[a.source]
        factor=.01 if a.unit=='rate' else 1
        msg={'issued':'Statement uses issued. Narrative also uses outstanding. Treasury treatment remains a sensitivity.',
            'awards':'Item 12 total plan rights differ from narrative RSUs. Neither is the June contract count.',
            'note_rsus':'Narrative RSUs only. Do not add to total rights.',
            'impairment':'FY24 comparative, not FY25 expense.',
            'rf':'US Treasury yield via FRED. Percentage points converted to decimal rate.',
            'bpo':'Industry indicator. ER&D separated from BPO. Percent converted to rate.'}.get(a.key,'')
        period='2026-03-31' if a.source=='G24' else '2024-03-31' if a.key=='impairment' else '2025-03-31' if a.source=='W25' and a.key!='may' else '2025-05-05' if a.key=='may' else r.date
        add('Valuation','WNS' if a.source in ('W25','G24','A07') else 'Market',a.key,period,data[a.key],float(a.value),
            'USD' if 'USD' in a.unit else 'NA',a.unit,title,url,r.date,r.locator+' / '+a.description,a.description,r.kind,msg,factor=factor)
    for sid,values in dict(A07=dict(price=76.5,prem30=27,prem90=28,headline=3.3,grossref=.4,facility=4,legacy=.8,cashuse=1,goal26=4,goal27=7),
        AGR=dict(common=42893906,unvest=1973649,vest=1160368,reserve=50000),QUOTE=dict(close=65.38),FX=dict(fx=1.1767),
        W25=dict(inv=156913,rent=45326,wrou=29602,wam=28472,wsbc=37542,tgppe=80811,tgrou=186835),
        CG24=dict(funds=268,rou=297,basic=170201409,dil=176375256,pream=-125,cgsbc=-231,capppe=755,caprou=862)).items():
        doc=refs.loc[sid]
        for k,b in values.items():
            a=merger.loc[k]
            ccy='USD' if sid in ('W25','QUOTE') or k in ['price','headline','grossref'] else 'EUR'
            factor,u=1,'million money'
            if sid=='AGR' or k in ['basic','dil']:factor,u,ccy=1e-6,'million shares','NA'
            elif k in ['price','close']:u='per share'
            elif k in ['prem30','prem90','goal26','goal27']:factor,u,ccy=.01,'rate','NA'
            elif k in ['headline','grossref','facility','legacy','cashuse']:factor=1000
            elif sid=='W25':
                if k in ['tgppe','tgrou']:factor=.001
                else:u='thousand money'
            elif sid=='FX':ccy,u='USD/EUR','USD per EUR'
            elif k in ['pream','cgsbc']:factor=-1
            note={-1:'Reported expenses shown negative. Model uses a positive charge.',.01:'Percentage points to decimal rate.',1e-6:'Individual shares to millions.',1000:'Billions to millions.',.001:'Thousands to millions.'}.get(factor,'')
            if k=='grossref':note+=' Includes RSU consideration under footnote 8. Not an incremental debt add-on.'
            if k=='fx':note='July 4 fixing, gazetted July 7. USD divided by this rate gives EUR.'
            date='2025-07-07' if sid=='FX' else doc.date
            period={'W25':'2025-03-31','CG24':'2024-12-31','AGR':'2025-06-30'}.get(sid,doc.date)
            if k in ('goal26','goal27'):period='20'+k[-2:]+'-12-31'
            add('Transaction','WNS' if sid in ('W25','AGR','QUOTE') or k in ('price','prem30','prem90','headline','grossref') else 'ECB' if k=='fx' else 'Capgemini',
                k,period,b,a.Midpoint,ccy,u,doc.description,doc.url,date,doc.locator,a.label,
                'Management expectation' if k in ['cashuse','goal26','goal27'] else 'Reported',note,factor=factor)
    a=refs.loc['A07']
    for k,b,c,period in [('salesrun',100,140,'2027-12-31'),('saverun',50,70,'2027-12-31'),('cg25',-2,2,'2025-12-31'),('op25',13.3,13.5,'2025-12-31')]:
        syn=k in ['salesrun','saverun']
        ref=(b+c)/2 if syn else (b+c)/200
        add('Transaction','Capgemini',k,period,None,ledger.loc[k,'Midpoint'] if syn else merger.loc[k,'Midpoint'],'EUR' if syn else 'NA',
            'million annual run rate' if syn else 'rate',a.description,a.url,a.date,'Value creation / FY2025 outlook',
            ledger.loc[k,'label'] if syn else merger.loc[k,'label'],'Analyst midpoint',f'Management range {b} to {c} '+('EUR million' if syn else 'percent'),calc=ref)
    for sid,k,v,section in [('CG24','Normalized EPS',12.23,'PDF 397 Note 11'),('CG24','Normalized income EUR m',2083,'PDF 397 Note 11'),
        ('W25','Weighted basic shares',43956070,'Income statement'),('G24','Adjusted diluted EPS',4.55,'FY26 guidance comparative')]:
        r=docs.loc[sid] if sid!='G24' else val.loc[sid]
        add('Definitions','WNS' if sid!='CG24' else 'Capgemini',k,'2025-03-31' if sid!='CG24' else '2024-12-31',v,None,
            'NA' if 'shares' in k else 'EUR' if sid=='CG24' else 'USD','shares' if 'shares' in k else 'per share' if 'EPS' in k else 'million money',
            'WNS FY25 results' if sid=='G24' else r.title,r.url,r.date if sid=='G24' else r.published,section,k,'Reference only','No separate model input in this comparison.',status='Context')

def bridges():
    doc=sources(D/'merger_evidence.csv')
    a=merger.Midpoint
    for k,val,units,formula,src in [
        ('premium',76.5/65.38-1,'rate','Offer divided by last close minus one. Source premium rounded to 17%.','A07'),
        ('wdebt',15+68.680+159.788,'USD m','Short borrowings plus current maturities plus term debt. Operating leases excluded.','W25'),
        ('netdebt',243.468-106.902-156.913,'USD m','Borrowings less balance sheet cash and liquid investments. Negative indicates net cash.','W25'),
        ('basicusd',42.893906*76.5,'USD m','Ordinary shares times contractual consideration.','AGR'),
        ('fdusd',(42.893906+1.160368+1.973649)*76.5,'USD m','June ordinary shares and maximum awards at the offer. Excludes ungranted reserve.','AGR'),
        ('evfd',46.027923*76.5-20.347,'USD m','June maximum equity claims plus March net debt. Hybrid valuation proxy.','AGR'),
        ('cost',(42.893906+1.160368+.2*1.973649)*76.5/1.1767,'EUR m','Upfront proxy assumes 20% acceleration of unvested awards. FX from ECB July 4.','AGR'),
        ('refi',243.468/1.1767,'EUR m','March target debt divided by spot USD per EUR.','FX')]:
        r=doc.loc[src]
        add('Bridges','WNS',k,'2025-07-07',None,a[k],units[:3] if units!='rate' else 'NA',
            'million money' if units!='rate' else 'rate',r.description,r.url,'2025-07-07' if src=='FX' else r.date,
            r.locator,formula,'Model calculation','See related Transaction and Historical rows for component sources.',calc=val)

def subsequent():
    d=sources(P/'sources.csv')
    values={(a.source,k):float(v) for a in read(P/'primary_review.csv').itertuples() for k,v in zip(a.metrics.split(),a.values.split(),strict=True)}
    for a in read(P/'facts.csv').itertuples():
        doc=d.loc[a.source_id]
        amount=values.pop((a.source_id,a.metric))
        period=a.end if pd.notna(a.end) else '2025-10-17 onward'
        note='Group measure. WNS attribution unavailable.' if a.metric in ['INTEGRATION25','INTEGRATION_H1','PIPELINE'] else ''
        if a.metric=='FUTURE_EXP':note='Total post-combination service estimate including amounts already expensed, not additional to them.'
        add('Subsequent',a.entity,a.metric,period,amount,a.value,a.currency if pd.notna(a.currency) else 'NA',
            unit(a.unit,a.scale),doc.document,doc.url,doc.published,a.locator,a.basis+' / '+a.metric,a.kind,note)
    assert not values

def build():
    rows.clear()
    history()
    peers()
    deal()
    bridges()
    subsequent()
    df=pd.DataFrame(rows)
    df['source_unit']=df.unit
    for factor,label in [(.01,'percentage points'),(.001,'thousand money'),(1e-6,'shares'),(1000,'billion money')]:
        df.loc[df.source_to_project_factor.eq(factor),'source_unit']=label
    df.loc[df.independent_calculation.notna() & df.reported_value.isna(),'source_unit']='Derived'
    df.loc[df.financial_metric.eq('AWARD_EST'),'classification']='Reported accounting estimate'
    df.loc[df.financial_metric.eq('PIPELINE'),'classification']='Operating indicator'
    df.loc[df.financial_metric.eq('guide_shares'),'accounting_definition']='Management FY26 adjusted diluted guidance denominator'
    df.loc[df.financial_metric.eq('grossref'),'accounting_definition']='Gross obligations including consideration for RSUs'
    df.loc[df.financial_metric.eq('FUTURE_EXP'),'fiscal_year']='Multi-year'
    df.loc[df.financial_metric.eq('PIPELINE'),'discrepancy_explanation']='Combined IBO opportunity pipeline. Neither bookings nor realized synergies.'
    df.loc[df.financial_metric.eq('bpo'),'period']='2025-Q1'
    df.loc[df.financial_metric.isin(['service','tech','mult_service','mult_tech']),'discrepancy_explanation']='January archive. Exact publication day unavailable.'
    df.loc[df.financial_metric.eq('rf'),'discrepancy_explanation']='FRED observation date, not a release timestamp. Percent converted to rate.'
    df.loc[df.financial_metric.eq('fx'),'discrepancy_explanation']='ECB July 4 rate. Original register uses the fixing date. OJ issued July 7.'
    assert df.direct_source_url.str.startswith('https://').all()
    Path('qa').mkdir(exist_ok=True)
    print(df.groupby(['layer','verification_status']).size())
    print(df.loc[df.verification_status=='Mismatch',['company','financial_metric','period','reported_value','project_value']])
    df.to_csv(out/'VERIFIED_FINANCIAL_DATA.csv',index=False,encoding='utf-8-sig')
    df[df.layer=='Subsequent'].to_csv(P/'verified_review.csv',index=False)
    df.to_json('qa/verification.json',orient='records',double_precision=15,force_ascii=False)
    return df

if __name__=='__main__':build()
