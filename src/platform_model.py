"""UI adapter. Rates are percentages only at the interface."""
import io
import zipfile
import numpy as np
import pandas as pd
from src import risk as r

V=r.V
BASE=dict(price=V['price'],growth=r.C.growth*100,margin=r.C.margin*100,wacc=r.W*100,
          g=r.C.g*100,debt=V['draw']/V['uses']*100,coupon=V['coupon']*100,
          saverun=V['saverun'],salesrun=V['salesrun'],scale=100.,intcost=V['intcost'],
          delay=0,fx=V['fx'])
FIELDS={
 'price':('Offer · USD / share',40.,125.,.5),
 'growth':('Net revenue growth · %',-4.,13.,.5),
 'margin':('FY31 EBIT margin · %',9.,20.,.5),
 'wacc':('USD WACC · %',6.,14.,.25),
 'g':('Terminal growth · %',0.,5.,.25),
 'debt':('Debt / acquisition uses · %',40.,100.,1.),
 'coupon':('Borrowing cost · %',1.,9.,.25),
 'saverun':('Annual savings · €m',0.,160.,5.),
 'salesrun':('Annual cross-sales · €m',0.,350.,10.),
 'scale':('Realization · %',0.,150.,5.),
 'intcost':('Integration spend · €m',0.,400.,10.),
 'delay':('Benefit delay · years',0,2,1),
 'fx':('USD per EUR',.95,1.45,.01)}
def funding(p):
    return p['debt']/100 if p['fixed_share'] else None

def evaluate(p):
    for k,(label,lo,hi,_) in FIELDS.items():
        if not lo<=p[k]<=hi: raise ValueError(f'{label} must be within {lo}–{hi}.')
    if p['delay']%1 or p['g']>=p['wacc']: raise ValueError('Use whole years and growth below WACC.')
    c=dict(r.C,growth=p['growth']/100,margin=p['margin']/100,g=p['g']/100)
    d,f=r.d.value(c,dict(r.d.x,offer=p['price']),p['wacc']/100)
    a=dict(price=p['price'],fx=p['fx'],intcost=p['intcost'],coupon=p['coupon']/100,dcfeq=d['equity'])
    # Preserve Phase 5 common-capture benchmark even with zero user targets.
    for k,cap in [('saverun','savecap'),('salesrun','salescap')]:
        a[cap]=p[k]/V[k]*p['scale']/100
    for j,row in enumerate(f.itertuples()):
        for k,col in zip(['sales','op','dep','cx','wc'],['revenue','ebit','da','capex','delta_wc']):
            a['wcleft' if k=='wc' and j==0 else 'fy'+k+str(j)]=getattr(row,col)/row.fraction
    for k,first in [('cost',.5),('ramp',.3)]:
        for j in range(1,4):
            a[k+str(j)]=np.interp(j-p['delay'],[0,1,2],[0,first,1])
    if funding(p) is not None:
        a['cashuse']=r.m.model(change=a)[0]['uses']*(1-funding(p))
    v=r.m.model(change=a)[0]
    if v['groupcash']<v['floor'] or v['draw']<0:
        raise ValueError('Cash below the liquidity floor. Increase the debt share or reduce the offer.')
    if not np.isfinite(list(v.values())).all() or any(abs(x)>1e-7 for k,x in v.items() if 'check' in k or k.startswith('parts')):
        raise ArithmeticError('Model reconciliation failed.')
    return v,d,f

def paths(p,draws):
    if not p['fixed_share'] and all(p[k]==b for k,b in BASE.items()):
        return draws
    x=draws[r.spec.index].copy()
    for k in ['growth','margin','wacc','g','coupon']:
        x[k]+=(p[k]-BASE[k])/100
    x['g']=x.g.clip(lower=0,upper=x.wacc-.01)
    x['coupon']=x.coupon.clip(lower=0)
    x['fx']*=p['fx']/BASE['fx']
    x['intcost']*=p['intcost']/BASE['intcost']
    x['delay']=(x.delay+p['delay']).clip(upper=2)
    for k,cap in [('saverun','savecap'),('salesrun','salescap')]:
        x[cap]*=p[k]/BASE[k]*p['scale']/100
    return pd.concat([r.simulate(x.iloc[i:i+5000],offer=p['price'],debt_share=funding(p))
                      for i in range(0,len(x),5000)],ignore_index=True)

def metrics(v,d,s):
    return {'DCF $/share':d['price'],'Offer $/share':v['price'],'Premium %':100*v['premium'],
            'Gross equity $m':v['fdusd'],'Gross EV $m':v['evfd'],'Benefits PV €m':v['benefits'],
            'NPV €m':v['npv'],'Break-even $':v['maxprice'],'EPS 26 pre %':100*v['g26'],
            'EPS 27 post %':100*v['g27'],'2026 leverage x':v['lev1'],'2026 ROIC %':100*v['roic1'],
            'WNS WACC %':100*d['wacc'],'Positive NPV %':100*s['positive']}

def bundle(p,v,d,f,s,comparison,saved):
    def exported(inputs,result):
        return dict(inputs,debt=100*result['draw']/result['uses'])
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        tables={'inputs':pd.DataFrame([exported(p,v)]),'merger':pd.Series(v),'valuation':pd.Series(d),
                'forecast':f,'risk':pd.Series(s),'comparison':comparison,
                'saved_inputs':pd.DataFrame({k:exported(x[0],evaluate(x[0])[0]) for k,x in saved.items()}),
                'terms':pd.read_csv('data/original/merger_evidence.csv')}
        for k,t in tables.items():
            z.writestr(k+'.csv',t.to_csv())
    return out.getvalue()
