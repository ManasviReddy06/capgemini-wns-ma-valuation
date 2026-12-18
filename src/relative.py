"""Phase 4. Run python -m src.relative from repository root."""
from pathlib import Path
import pandas as pd
import numpy as np

D=Path('data/original/relative')
O=Path('outputs/relative')
O.mkdir(exist_ok=True)
read=lambda s:pd.read_csv(D/(s+'.csv'))
flows,bal,prices,screen,deals,sources=map(read,['flows','balances','prices','screen','deals','sources'])
dcf=pd.read_csv('outputs/valuation/values.csv').set_index('case')
fy26=pd.read_csv('outputs/valuation/forecast.csv').query("case=='Base'").iloc[0]
wns=pd.read_csv('outputs/statements.csv').query("company=='WNS'").iloc[-1]
vx=pd.read_csv('data/original/valuation_inputs.csv').set_index('key').value
metrics=['EV/Sales','EV/EBITDA','EV/EBIT','P/E','FCF yield']
quant=['Min','Q1','Median','Mean','Q3','Max']
def stats(s):
    return [s.min(),s.quantile(.25),s.median(),s.mean(),s.quantile(.75),s.max()]

def trading(quote='close_usd'):
    rows=[]
    for b in bal.itertuples():
        z=flows[flows.ticker==b.ticker].copy()
        assert len(z)==3 and z.months.iloc[1]==z.months.iloc[2] and z.period.iloc[2]==b.as_of
        assert z[['revenue','ebit','da','common_income','cfo','capex']].notna().all().all()
        z['da']=z[['da','extra_amort','step_up']].sum(axis=1)
        v=z[['revenue','ebit','da','common_income','cfo','capex']].T.dot(z.usd_scale*[1,-1,1])/1e6
        q=prices.set_index('ticker').at[b.ticker,quote]
        n=b.shares*b.share_scale/1e6
        mc=q*n
        opt=lambda a:0 if pd.isna(a) else a
        adj=(opt(b.current_debt)+b.long_debt+opt(b.nci)-b.cash-opt(b.short_investments))*b.usd_scale/1e6
        ev=mc+adj
        ebitda=v.ebit+v.da
        fcf=v.cfo+v.capex
        vals=[ev/v.revenue,ev/ebitda if ebitda>0 else np.nan,ev/v.ebit if v.ebit>0 else np.nan,mc/v.common_income if v.common_income>0 else np.nan,fcf/mc]
        rows.append([b.ticker,b.as_of,q,n,mc,adj,ev,v.revenue,v.ebit,ebitda,v.common_income,fcf,z.revenue.iloc[2]/z.revenue.iloc[1]-1,v.ebit/v.revenue,*vals])
    return pd.DataFrame(rows,columns=['ticker','end','price','shares_m','market_cap','net_claims','EV','sales','EBIT','EBITDA','net_income','FCF','interim_yoy','margin']+metrics)

def targets():
    bridge=(wns.CASH+vx.investments-wns.ST-wns.LONG)/1000
    return [wns.REV/1000,wns.EBITDA/1000,wns.EBIT/1000,wns.NI/1000,wns.FCF/1000,bridge,dcf.loc['Base','shares'],vx.offer,dcf.loc['Base','bridge'],fy26.annual_revenue,(fy26.ebit+fy26.da)/fy26.fraction,37.542]

def calculate(p):
    t=targets()
    out=[]
    for name,count in [('Core',2),('Expanded',5)]:
        for i,k in enumerate(metrics):
            a=np.array(stats(p[k].iloc[:count]))
            assert np.isfinite(a).all() and min(a)>0
            equity=t[i]/a if i==4 else a*t[i]+(t[5] if i<3 else 0)
            levels=equity/t[6]
            out.append([name,k,count,*a,*levels,min(levels[1],levels[4]),levels[2],max(levels[1],levels[4])])
    return pd.DataFrame(out,columns=['universe','metric','n']+quant+['from_'+k for k in quant]+['low','mid','high'])

def transactions():
    t=targets()
    result=[]
    for r in deals.itertuples():
        forward=r.group=='Forward'
        rev=t[9] if forward else t[0]
        profit=t[10] if forward else t[1]
        result.append([(r.ev_sales*rev+t[5])/t[6],(r.ev_ebitda*profit+t[5])/t[6]])
    return pd.concat([deals,pd.DataFrame(result,columns=['sales_per_share','EBITDA_proxy_per_share'])],axis=1)

def build():
    p=trading()
    summary=calculate(p)
    tx=transactions()
    ts=[]
    for group in ['Trailing','Forward','Legacy']:
        for m in ['ev_sales','ev_ebitda']:
            a=deals[deals.group==group][m].dropna()
            ts.append([group,m,len(a),*stats(a)])
    txstats=pd.DataFrame(ts,columns=['basis','multiple','n']+quant)
    for name,frame in [('trading',p.merge(screen,on='ticker')),('statistics',summary),('prior_session',calculate(trading('previous_close'))),('transactions',tx),('deal_statistics',txstats),('screen',screen)]:
        frame.to_csv(O/(name+'.csv'),index=False)
    print(p.round(3).to_string(index=False))
    print(summary[['universe','metric','Median','low','mid','high']].round(3).to_string(index=False))
    print(tx[['target','sales_per_share','EBITDA_proxy_per_share']].round(2))
    return p,summary,tx,txstats
if __name__=='__main__':
    results=build()
    from src.relative_excel import export
    export(*results)
