"""Standalone challenger. No imports of project engines or generated formulas."""
from pathlib import Path
from datetime import date
import json,zipfile,hashlib,re,subprocess
import numpy as np
import pandas as pd
from scipy.stats import norm
from scipy.optimize import bisect
from openpyxl import load_workbook
O=Path('audit')
read=lambda f:pd.read_csv(f,index_col=0)
R=[]
def compare(group,key,actual,record):
    delta=float(np.max(abs(np.asarray(actual)-np.asarray(record))))
    if not np.isfinite(delta):raise ValueError(key)
    R.append([group,key,np.size(actual),float(np.mean(actual)),float(np.mean(record)),delta,delta<1e-7])
def discount(y,m,d):return (date(y,m,d)-date(2025,7,7)).days/365
stub=discount(2026,3,31)
shares=(46396722-2800000+3234687)/1e6
debt=15+68.680+159.788
liquid=106.902+156.913
def standalone(growth,margin,g,initial_margin=.13,guide_position=.5,capex=.042,da=.04,wc=.12,tax=.21,roic=.15,multiple=10,wacc=None):
    beta=(.92*.7+1.09*.3)*(1+.08/.92*(1-tax))
    ke=.0435+.0433*beta
    if wacc is None:wacc=.92*ke+.08*.056*(1-tax)
    if np.any(g>=np.minimum(roic,wacc)):raise ValueError('terminal')
    last=1314.942
    pv=0
    operating=[]
    for j in range(6):
        t=discount(2026+j,3,31)
        sales=(1352+52*guide_position)*(1+growth)**j+49.442
        profit=sales*((5-j)*initial_margin+j*margin)/5
        spend=wc*(sales-last)
        last=sales
        fcff=profit*(1-tax)+sales*(da-capex)-spend
        if j==0:roll=(fcff-debt*.056*(1-tax))*(1-stub)
        pv+=fcff*(stub if j==0 else 1)/(1+wacc)**t
        operating.append([sales,profit,spend])
    bridge=liquid-1314.942*.03-.482-debt+roll
    pv_tv=profit*(1-tax)*(1+g)*(roic-g)/roic/(wacc-g)/(1+wacc)**t
    ev=pv+pv_tv
    equity=ev+bridge
    exit_price=(pv+bridge+multiple*(profit+sales*da)/(1+wacc)**t)/shares
    return dict(beta=beta,ke=ke,wacc=wacc,pv_fcff=pv,pv_tv=pv_tv,bridge=bridge,ev=ev,equity=equity,price=equity/shares,exit_price=exit_price),operating

def acq(stand,op,salescap,savecap,cm,intcost,hurdle,fx,coupon,delay=0,ramps=None,salesrun=120,saverun=60):
    price=76.5
    upfront=42.893906+1.160368+1.973649*.2
    future=1.973649*.8
    cost=upfront*price/fx
    uses=cost+debt/fx+35
    draw=uses-1000
    loan=draw
    pv=discount(2025,12,31)
    def factor(j):return 1.0225**-discount(2025+j,12,31)
    pricefactor=(upfront*factor(0)+future*sum(map(factor,[1,2,3]))/3)/fx
    annual=op[0][0]
    wnprofit=(annual*.13-debt*.056)*.75*.79
    cash=106.902+wnprofit+.75*(-.002*annual-op[0][2])-46
    targetbook=837.724+wnprofit-46
    uplift=.85*annual/fx
    good=cost-(targetbook-409.587)/fx-.75*uplift
    earn=(22096*.109+13)*.72
    buyer_cash=2789+earn+683-297-22096*.015-(earn-6)*.65
    bank=buyer_cash+cash/fx-1000
    assets=25660+earn-(earn-6)*.65+(1547.503+wnprofit-46-409.587)/fx+uplift+good-1000
    liabilities=13863+(709.779-debt)/fx+uplift*.25+loan
    equity=11797+earn-(earn-6)*.65-35
    prev_ic=equity+5144+loan-bank-268-156.913/fx+933+194.457/fx
    y=dict(fdusd=(upfront+future)*price,evfd=(upfront+future)*price+debt-liquid,premium=price/65.38-1,
           good=good,cost=cost,draw=draw,uses=uses,netfair=cost-good,dta=.25*uplift,groupcash=bank)
    oldrev=oldsave=prev=0
    benefits=full=integration=0
    targetia=(122.638-.75*28.472)/fx
    for j in range(1,6):
        time=discount(2025+j,12,31)
        if ramps is None:
            rr=np.where(j<=delay,0,np.where(j==delay+1,.30,1))
            sr=np.where(j<=delay,0,np.where(j==delay+1,.50,1))
        else:rr,sr=ramps[j-1]
        rev=(rr+oldrev)*salesrun/2
        save=(sr+oldsave)*saverun/2
        oldrev,oldsave=rr,sr
        syn=rev*cm*salescap+save*savecap
        wc=.12*(rev-prev)
        prev=rev
        benefits+=(syn*.72-wc*salescap)/(1+hurdle)**time
        full+=((rev*cm+save)*.72-wc)/(1+hurdle)**time
        costj=[.60,.30,.10,0,0][j-1]*intcost
        integration+=costj*.72*factor(j)
        staff=price*future/3/fx if j<=3 else 0
        interest=loan*coupon
        amort=annual/fx*(.65/12+.15/5+(.05/3 if j<=3 else 0))
        sales,earnings,w=[(op[j-1][k]+3*op[j][k])/(4*fx) for k in range(3)]
        acq_sales=22096*1.03**j
        buyer=(acq_sales*.109+13)*.72-6
        norm=buyer+.018*acq_sales
        targetam=np.minimum(targetia,28.472/fx)
        targetia-=targetam
        increment=earnings*.79+(syn-interest-22.5-costj)*.72-staff-amort*.75
        normalized=(earnings+targetam+sales*(37.542/1314.942))*.79-(interest+22.5)*.72
        after=normalized+syn*.72
        netincome=buyer+6+increment
        ebit=acq_sales*.109+earnings+15.724/fx+syn-amort-staff-costj
        ebitda=ebit+683+sales*.04+29.602/fx+amort
        capex=acq_sales*.015+sales*.042
        wchange=(acq_sales-acq_sales/1.03)*.10+w+wc*salescap
        cash_profit=netincome+386+sales*.04+amort*.75-wchange
        free=cash_profit-capex
        distributions=.65*buyer
        required=np.minimum(loan,.10*draw)
        surplus=free-distributions-required
        sweep=np.maximum(0,np.minimum(np.minimum(loan-required,surplus/2),bank+surplus-1200))
        bank=bank+surplus-sweep
        loan=loan-required-sweep
        assets+=netincome-distributions-amort*.25-required-sweep
        liabilities-=required+sweep+amort*.25
        equity+=netincome-distributions
        net=5144+loan-bank-268-156.913/fx
        ic=equity+net+933+194.457/fx
        roic=(netincome+(interest+22.5-13)*.72+15.724/fx*.79)*2/(prev_ic+ic)
        prev_ic=ic
        for k,a in dict(lev=net/ebitda,ic=ic,roic=roic,interest=interest,net=net,ebit=ebit,ebitda=ebitda,assets=assets,
                        liabs=liabilities,equity=equity,bank=bank,loan=loan,free=free,am=amort,syn=syn,
                        eps=(buyer+increment)/170.201409,deps=(buyer+increment)/176.375256,
                        neps=(norm+after)/170.201409,pre=normalized/norm,post=after/norm,acc=increment/buyer,
                        cover=ebit/(169+15.724/fx+interest)).items():y[k+str(j)]=a
    tail=.72*syn/hurdle/(1+hurdle)**time
    benefits+=tail
    full+=.72*(salesrun*cm+saverun)/hurdle/(1+hurdle)**time
    pvstand=(stand-46)/fx
    need=pricefactor*price+integration+35*factor(0)-pvstand
    capture=np.maximum(0,need/full)
    y.update(npv=benefits-need,benefits=benefits,stand=pvstand,tail=tail,requiredpv=need,maxprice=(pvstand+benefits-integration-35*factor(0))/pricefactor,
             capture=capture,needed=capture*(salesrun*cm+saverun),finite=benefits-need-tail/(1+hurdle)**5)
    return y

def deterministic():
    vals=read('outputs/valuation/values.csv')
    for name,a in read('data/original/valuation_cases.csv').iterrows():
        z,_=standalone(**a)
        for k,val in z.items():compare(name,k,val,vals.loc[name,k])
    args=read('data/original/valuation_cases.csv').loc['Base'].to_dict()
    z,op=standalone(**args)
    for k in ('growth','margin'):
        root=bisect(lambda x:standalone(**dict(args,**{k:x}))[0]['price']-76.50,.001,.5)
        compare('reverse',k,root,pd.read_csv('outputs/valuation/reverse.csv')[k][0])
    for a in pd.read_csv('outputs/valuation/sensitivity.csv').itertuples():
        kw=dict(wacc=a.row,g=a.column) if a.axis=='discount' else dict(margin=a.row,growth=a.column)
        compare(a.axis,str((a.i,a.j)),standalone(**dict(args,**kw))[0]['price'],a.price)
    l=read('outputs/merger/ledger.csv').dropna(subset=['key']).set_index('key')
    for name,a in read('data/original/merger_cases.csv').iloc[:,2:-1].T.iterrows():
        params=a.astype(float).to_dict()
        ramps=[(params.pop('ramp'+str(j)),params.pop('cost'+str(j))) for j in range(1,4)]+[(1,1)]*2
        out=acq(z['equity'],op,**params,fx=1.1767,ramps=ramps)
        for k,val in out.items():compare(name,k,val,l.loc[k,name])
    print('DCF',z,'alternative share price',z['equity']/(shares+2.8),'June proxy',(z['equity']-46)/46.027923)


def risk():
    d=read('outputs/risk/drivers.csv')
    random=np.random.default_rng(20250707).standard_normal((100000,12))
    for name,ref in read('outputs/risk/summary.csv').iterrows():
        b=d.iloc[:,3:].values.copy()
        if name=='Independent':b*=0
        if name=='Stress':b=.85*(b@[1,1,-1])[:,None]
        corr=b@b.T
        np.fill_diagonal(corr,1)
        p={}
        for (k,(l,m,h,*_)),u in zip(d.iterrows(),norm.cdf(random@np.linalg.cholesky(corr).T).T):
            p[k]=((u>.60)*1+(u>.90)) if k=='delay' else l+(h-l)*u if name=='Uniform' else np.where(u<(m-l)/(h-l),l+np.sqrt(u*(h-l)*(m-l)),h-np.sqrt((1-u)*(h-l)*(h-m)))
        z,op=standalone(**{k:p.pop(k) for k in ('growth','margin','wacc','g')})
        y=acq(z['equity'],op,**p)
        peak=np.maximum.reduce([y['lev'+str(j)] for j in range(1,6)])
        a=y['npv']
        lo,mid,hi=np.percentile(a,[5,50,95])
        f=y['pre1']>=.04
        g=y['post2']>=.07
        pr=(a>0).mean()
        capacity=4000-(y['uses']+800-35)
        if name=='Central':
            data=pd.read_parquet('outputs/risk/draws.parquet')
            for k,t in dict(y,dcfeq=z['equity'],peak=peak,g26=y['pre1'],g27=y['post2'],capacity=capacity).items():
                if k in data:compare('paths',k,t,data[k])
        stats=[len(a),pr,(a<0).mean(),np.sqrt(pr*(1-pr)/len(a)),a.mean(),mid,lo,hi,-a[a<0].mean(),-a[a<=lo].mean(),f.mean(),g.mean(),(f&g).mean(),(f&g&(a<0)).mean(),*[(peak>x).mean() for x in (1.15,1.25,1.5)],np.median(y['capture']),np.median(y['needed']),(y['capture']>1).mean(),np.median(y['maxprice']),(y['finite']>0).mean(),(capacity<0).mean()]
        for k,num in zip(ref.index,stats,strict=True):compare('MC '+name,k,num,ref[k])
        print(name,'issuance over 4bn',sum(y['draw']+800>4000),'cash floor misses',sum(np.minimum.reduce([y['bank'+str(j)] for j in range(1,6)])<1200))
        del y

def history():
    for a in pd.read_csv('outputs/statements.csv').itertuples():
        label=a.company+a.end[:4]
        compare(label,'assets',a.LIAB+(a.TE if a.company=="Capgemini" else a.EQUITY),a.ASSETS)
        compare(label,'FCF',a.CFO+a.CAPEX,a.FCF)
        compare(label,'closing',a.OPEN+a.CFO+a.CFI+a.CFF+a.FX,a.CLOSE)
        compare(label,'EBIT',a.OM+a.OTHER if a.company=='Capgemini' else a.GP-a.OPEX,a.EBIT)

def archive_reports():
    import pypdfium2 as pdf
    for yr,doc in enumerate([16754,22708,24133,26225,28667],2020):
        book=pdf.PdfDocument(f'data/raw/{doc}.pdf')
        for page,rows in pd.read_csv('data/original/cap_extract.csv').query('fy==@yr').groupby('section'):
            lines=' '.join(book[int(page)-1].get_textpage().get_text_bounded().split())
            for a in rows.itertuples():
                assert ' '.join(a.source_line.split()) in lines
                values=[float(x.strip('()').replace(',',''))*(-1 if '(' in x else 1) for x in a.source_line.split() if re.fullmatch(r'\(?[\d,]+(?:\.\d+)?\)?',x)]
                compare('URD '+str(yr),a.metric,min(values,key=lambda v:abs(v-a.amount)),a.amount)
        book.close()

def archive_quotes():
    root='data/original/relative/'
    prices=read(root+'prices.csv')
    for ticker,row in prices.iterrows():
        raw=Path('data/raw/relative/'+ticker+'.json').read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row.sha256
        data=json.loads(raw)['chart']['result'][0]
        i=list(pd.to_datetime(data['timestamp'],unit='s').strftime('%Y-%m-%d')).index('2025-07-03')
        compare(ticker,'close',round(data['indicators']['quote'][0]['close'][i],2),row.close_usd)

def relative():
    root='data/original/relative/'
    prices=read(root+'prices.csv')
    ratios={}
    for t,b in read(root+'balances.csv').fillna(0).iterrows():
        rows=read(root+'flows.csv').loc[t].fillna(0)
        amount=rows.iloc[:,3:-1].mul(rows.usd_scale.to_numpy()*[1,-1,1]/1e6,axis=0).sum()
        sales,ebit,da,am,step,ni,cfo,cap=amount
        equity=b.shares*b.share_scale*prices.loc[t,'close_usd']/1e6
        ev=equity+(b.current_debt+b.long_debt+b.nci-b.cash-b.short_investments)*b.usd_scale/1e6
        if t=='TTEC':continue
        r=ratios[t]=[ev/sales,ev/(ebit+da+am+step),ev/ebit,equity/ni,(cfo+cap)/equity]
        compare(t,'multiples',r,read('outputs/relative/trading.csv').loc[t,'EV/Sales':'FCF yield'].astype(float))
    for name,a in read('outputs/relative/statistics.csv').iterrows():
        i=['EV/Sales','EV/EBITDA','EV/EBIT','P/E','FCF yield'].index(a.metric)
        x=[v[i] for t,v in ratios.items() if name!='Core' or t in ['G','EXLS']]
        for key,value in dict(Min=min(x),Max=max(x),Mean=np.mean(x),Median=np.median(x),Q1=np.quantile(x,.25),Q3=np.quantile(x,.75)).items():
            compare(name,a.metric+key,value,a[key])
            base=[1314.942,232.031,175.439,170.114,153.044][i]
            compare(name,a.metric+' price '+key,((base/value if i==4 else base*value)+(liquid-debt if i<3 else 0))/shares,a['from_'+key])
    trans=pd.read_csv('outputs/relative/transactions.csv').set_index('target')
    for a in pd.read_csv(root+'deals.csv').itertuples():
        base=1427.442*.17 if a.group=='Forward' else 232.031
        compare('Deals',a.target,(base*a.ev_ebitda+liquid-debt)/shares,trans.loc[a.target,'EBITDA_proxy_per_share'])

if __name__=='__main__':
    deterministic()
    history()
    archive_reports()
    archive_quotes()
    relative()
    risk()
    table=pd.DataFrame(R,columns=['group','test','n','challenger_mean','original_mean','max_error','pass'])
    table.to_csv(O/'recalculation.csv',index=False)
    print(len(R),table.loc[~table['pass']].head(20))
    assert table['pass'].all()

