"""WNS standalone, nominal USD millions. Run python -m src.valuation."""
from datetime import date
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq

D=Path('data/original')
O=Path('outputs/valuation')
O.mkdir(exist_ok=True)
inputs=pd.read_csv(D/'valuation_inputs.csv',skipinitialspace=True)
cases=pd.read_csv(D/'valuation_cases.csv').set_index('case')
x=dict(zip(inputs.key,inputs.value))
hist=pd.read_csv(D/'facts.csv',keep_default_na=False)
hist=hist[(hist.entity=='WNS') & (hist.status=='present')].copy()
hist['usd_m']=pd.to_numeric(hist.value)*hist.scale/1e6
h=hist.pivot(index='end',columns='metric',values='usd_m')
last=h.iloc[-1]
dates=[date(y,3,31) for y in range(2026,2032)]
times=np.array([(d-date(2025,7,7)).days/365 for d in dates])
stub=times[0]
def rates(a,t):
    if not np.isfinite([t]+[a[k] for k in ('service','tech','tech_weight','debt_weight','erp','rf','spread')]).all() or not 0<=t<1:
        raise ValueError('Nonfinite rate driver or unsupported tax rate')
    asset=a['service']*(1-a['tech_weight'])+a['tech']*a['tech_weight']
    d=a['debt_weight']
    if not 0<=d<1 or not 0<=a['tech_weight']<=1 or min(a['erp'],a['spread'])<0:
        raise ValueError('Invalid leverage, industry weights or risk premium')
    beta=asset*(1+(1-t)*d/(1-d))
    ke=a['rf']+beta*a['erp']
    kd=a['rf']+a['spread']
    return asset,beta,ke,kd,ke*(1-d)+kd*(1-t)*d

def value(c,a=x,w_override=None):
    t=c['tax']
    asset,beta,ke,kd,w=rates(a,t)
    if w_override is not None:w=w_override
    g=c['g']
    if not np.isfinite(list(c.values())+list(a.values())+[w]).all():
        raise ValueError('Nonfinite input')
    if not 0<=g<min(w,c['roic']) or not -1<c['growth'] or c['multiple']<=0:
        raise ValueError('Require 0 <= g < WACC and ROIC, positive multiple and growth > -100%')
    if any(not 0<=c[k]<1 for k in ('tax','margin','initial_margin','capex','da','wc')) or min(c['margin'],c['initial_margin'])<=0:
        raise ValueError('Operating rate outside supported range')
    if a['guide_high']<a['guide_low'] or a['cash_floor']<0:
        raise ValueError('Inverted guidance or negative cash floor')
    shares=(a['issued']-a['treasury']+a['awards'])/1e6
    if a['guide_shares']<=0 or a['may']<=0 or shares<=0 or a['issued']<=a['treasury'] or a['awards']<0:
        raise ValueError('Invalid share count')
    net=a['guide_low']+c['guide_position']*(a['guide_high']-a['guide_low'])
    revenue=net*(1+c['growth'])**np.arange(6)+last.REV-last.REV_NET
    if min(revenue)<=0:raise ValueError('Nonpositive annual revenue')
    margin=np.linspace(c['initial_margin'],c['margin'],6)
    ebit=revenue*margin
    tax=ebit*t
    nopat=ebit-tax
    da=revenue*c['da']
    capex=revenue*c['capex']
    wc=c['wc']*np.diff(np.r_[last.REV,revenue])
    annual=nopat+da-capex-wc
    fcff=annual*np.r_[stub,np.ones(5)]
    df=(1+w)**(-times)
    pv=fcff*df
    cash=last.CASH-last.REV*a['cash_floor']
    debt=last.ST+last.LONG
    roll=(annual[0]-debt*kd*(1-t))*(1-stub)
    bridge=cash+(a['investments']-a['contingent'])/1000-debt+roll
    tv=nopat[-1]*(1+g)*(1-g/c['roic'])/(w-g)
    exit_tv=(ebit[-1]+da[-1])*c['multiple']
    ev=pv.sum()+tv*df[-1]
    equity=ev+bridge
    results=dict(asset_beta=asset,beta=beta,ke=ke,kd=kd,wacc=w,shares=shares,cash=cash,debt=debt,roll=roll,bridge=bridge,
        pv_fcff=pv.sum(),tv=tv,pv_tv=tv*df[-1],ev=ev,equity=equity,price=equity/shares,
        exit_tv=exit_tv,exit_ev=pv.sum()+exit_tv*df[-1],exit_price=(pv.sum()+exit_tv*df[-1]+bridge)/shares,
        terminal_weight=tv*df[-1]/ev,implied_multiple=tv/(ebit[-1]+da[-1]),
        guide_price=equity/a['guide_shares'],literal_price=equity/((a['may']+a['awards'])/1e6),
        offer_ev=a['offer']*shares-bridge,offer_gap=a['offer']*shares-equity)
    q=np.r_[stub,np.ones(5)]
    table=pd.DataFrame(dict(end=dates,years=times,fraction=q,annual_revenue=revenue,margin=margin,
         revenue=revenue*q,ebit=ebit*q,tax=tax*q,nopat=nopat*q,da=da*q,capex=capex*q,delta_wc=wc*q,fcff=fcff,df=df,pv=pv))
    if not np.isfinite(list(results.values())).all() or not np.isfinite(table.drop(columns='end')).all().all():
        raise ValueError('Nonfinite valuation')
    return results,table

def reverse(c,key,a=x):
    def error(v):return value(dict(c,**{key:v}),a)[0]['price']-a['offer']
    lo,hi=(-.1,.4) if key=='growth' else (.01,.5)
    if error(lo)*error(hi)>0:raise ValueError('Offer outside reverse DCF bracket')
    return brentq(error,lo,hi,xtol=1e-13)

def grids(c):
    w=value(c)[0]['wacc']
    for axis,row,col,step1,step2 in [('discount',w,c['g'],.01,.005),('operations',c['margin'],c['growth'],.02,.02)]:
        for i in range(-2,3):
            for j in range(-2,3):
                r=row+i*step1
                k=col+j*step2
                val=value(dict(c,g=k),w_override=r) if axis=='discount' else value(dict(c,margin=r,growth=k))
                yield axis,i,j,r,k,val[0]['price']

def build():
    totals=[]; flows=[]
    for name,row in cases.iterrows():
        c=row.to_dict()
        result,table=value(c)
        totals.append(dict(case=name,**result))
        flows.append(table.assign(case=name))
    summary=pd.DataFrame(totals).set_index('case')
    summary.to_csv(O/'values.csv')
    pd.concat(flows).to_csv(O/'forecast.csv',index=False)
    base=cases.loc['Base'].to_dict()
    grid=pd.DataFrame(grids(base),columns=['axis','i','j','row','column','price'])
    grid.to_csv(O/'sensitivity.csv',index=False)
    roots={k:reverse(base,k) for k in ['growth','margin']}
    pd.DataFrame([roots]).to_csv(O/'reverse.csv',index=False)
    print(summary[['wacc','price','exit_price','ev','equity','terminal_weight']].round(5),roots)
    from src.valuation_excel import export
    export(summary,grid,roots)
if __name__=='__main__':build()
