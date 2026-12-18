"""Incremental IC stresses. No changes to the announcement model."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import kstest,triang
from src import risk as r
from src.risk import d,m,C,V
O=Path('reports/stress')
BASE=r.spec['mode'].to_dict()
BASE.update(loss=0,shift=0,buyer=.03,bmargin=.134,capex=C.capex,wc=C.wc,returnterm=C.roic,price=V['price'],sweep=V['sweep'],cashuse=V['cashuse'],taxrate=C.tax)
recession=dict(growth=-.02,shift=-.015,buyer=-.01,bmargin=.119,salescap=.5,savecap=.75,coupon=.0525,wacc=r.W+.01,hurdle=.10,g=.015)
execution=dict(delay=2,intcost=240,savecap=.25,salescap=0)
cases={'Base':{},'Zero growth':dict(growth=0),'Annual decline':dict(growth=-.05),'Margin squeeze':dict(shift=-.03),
'WACC shock':dict(wacc=r.W+.02),'Coupon shock':dict(coupon=.0675),'Zero terminal growth':dict(g=0),
'No cross-selling':dict(salescap=0),'Quarter savings':dict(savecap=.25),'No synergies':dict(savecap=0,salescap=0),
'Double integration':dict(intcost=240),'Two-year delay':dict(delay=2),'Weak euro':dict(fx=V['fx']*.9),
'AI repricing':dict(growth=-.02,shift=-.02,salescap=.5),'Client exit':dict(loss=.15,shift=-.01),
'Recession':recession,'Execution failure':execution,'Funding squeeze':dict(coupon=.0675,wacc=r.W+.02,hurdle=.11,fx=V['fx']*.9),
'Compound downside':dict(recession,**execution,loss=.15,fx=V['fx']*.9,coupon=.0675),
'Heavy reinvestment':dict(capex=.06,wc=.20,returnterm=.10),'Tax pressure':dict(taxrate=.26),
'Thin contribution':dict(cm=.15),'Riskier synergies':dict(hurdle=.125),'No sweep':dict(sweep=0),'Lower cash funding':dict(cashuse=500),'High delivery':dict(savecap=70/60,salescap=140/120),
'Operating upside':dict(growth=.08,margin=.165,savecap=70/60,salescap=140/120),
'Severe contraction':dict(growth=-.05,shift=-.03,loss=.15,buyer=-.03,bmargin=.104,wacc=r.W+.02,g=0,hurdle=.11,coupon=.0675,**execution)}
def calc(**kw):
    if not kw.keys()<=BASE.keys():raise ValueError(kw)
    p=dict(BASE,**kw)
    if not 0 < p['margin'] < 1 or not 0 < p['bmargin'] < 1 or max(C.initial_margin,p['margin'])+p['shift'] >= 1:
        raise ValueError('Operating margins must remain below 100% and positive')
    if not all(0<=p[k]<=1 for k in ('cm','loss','sweep','taxrate','capex','wc')) or min(p['growth'],p['buyer'])<=-1 or p['cashuse']<0 or p['price']<=0 or p['g']<0 or min(p['margin'],C.initial_margin)+p['shift']<=0:
        raise ValueError('invalid economic boundary')
    if not np.isfinite(list(p.values())).all() or p['g']>=min(p['wacc'],p['returnterm']) or p['delay'] not in [0,1,2] or min(p['hurdle'],p['fx'])<=0 or min(p['coupon'],p['intcost'],p['savecap'],p['salescap'])<0 or not 0<=p['loss']<1:raise ValueError('invalid stress')
    v=V.copy()
    v.update({k:p[k] for k in r.spec.index if k not in ('growth','margin')})
    v.update(growth=p['buyer'],price=p['price'],sweep=p['sweep'],cashuse=p['cashuse'])
    w,g=p['wacc'],p['g']
    prev=d.last.REV
    pv=0
    repair=d.last.REV-d.last.REV_NET
    for j,t in enumerate(d.times):
        rev=(V['fysales0']-repair)*(1+p['growth'])**j*(1-p['loss']*(j>0))+repair
        op=rev*(C.initial_margin+(p['margin']-C.initial_margin)*j/5+p['shift']*(j>0))
        wc=(rev-prev)*p['wc'] if j else V['fywc0']
        prev=rev
        cx=rev*(p['capex'] if j else C.capex)
        for k,y in dict(sales=rev,op=op,wc=wc,cx=cx,dep=rev*C.da).items():v[f'fy{k}{j}']=y
        nopat=op*(1-(p['taxrate'] if j else C.tax))
        pv+=(nopat+rev*C.da-cx-wc)*(1 if j else d.stub)/(1+w)**t
    v['evusd']=pv+nopat*(1+g)*(1-g/p['returnterm'])/(w-g)/(1+w)**t
    v['dcfeq']=v['evusd']+m.dcf.bridge
    for j in range(1,4):
        for k,f in [('cost',.5),('ramp',.3)]:v[k+str(j)]=float(np.interp(j-p['delay'],[0,1,2],[0,f,1]))
    for k,e in r.expr.items():
        if k=='asales1':v.update(op25=p['bmargin'],wtax=p['taxrate'])
        v[k]=eval(e,r.ops,v)
        if ('check' in k or k.startswith('parts')) and abs(v[k])>1e-7:raise ArithmeticError(k)
    if v['draw']<=0:raise ValueError('repayment test requires positive funded debt')
    def seq(k):return [v[k+str(j)] for j in range(1,6)]
    v.update(lowcover=min(seq('cover')),peak=max(seq('lev')),paid=1-v['loan5']/v['draw'],lowcash=min([v['groupcash']]+seq('bank')),headroom=v['facility']-v['bond'],minres=min(seq('residual')))
    if not np.isfinite([v[k] for k in fields]).all():raise ArithmeticError('nonfinite')
    return v
fields='evusd dcfeq npv g26 g27 acc1 paid loan5 lowcover peak roic1 roic5 maxprice benefits finite draw lowcash headroom minres interest1'.split()
def run():
    O.mkdir(exist_ok=True,parents=True)
    b=calc()
    result={k:calc(**p) for k,p in cases.items()}
    pd.DataFrame({k:dict(BASE,**p) for k,p in cases.items()}).T.to_csv(O/'inputs.csv')
    summary=pd.DataFrame(result).T[fields].astype(float)
    summary.to_csv(O/'scenarios.csv')
    annual=[]
    for name,v in result.items():
        for j in range(1,6):
            annual.append(dict(case=name,year=2025+j,**{k:v[k+str(j)] for k in 'pre post acc free begin interest required residual loan bank cover lev roic syn integration'.split()}))
    pd.DataFrame(annual).to_csv(O/'annual.csv',index=False)
    for k in fields:
        if k in V:np.testing.assert_allclose(b[k],V[k],atol=1e-7,rtol=0)
    roots=[]
    for name,key,target,lo,hi in [('Common capture','scale','npv',0,3),('Offer USD','price','npv',50,100),('FY31 EBIT margin','margin','npv',.08,.25),('Net sales CAGR','growth','npv',-.05,.25),('Coupon at EPS parity','coupon','g26',0,.30),('Coupon at 6x cover','coupon','lowcover',0,.30),('Coupon at full payoff','coupon','paid',0,.30),('WACC','wacc','npv',.04,.15)]:
        def solve(t):
            v=calc(**(dict(savecap=t,salescap=t) if key=='scale' else {key:t}))
            return -v['loan5'] if target=='paid' else v[target]-(6 if target=='lowcover' else 0)
        if target=='paid':
            for _ in range(50):
                mid=(lo+hi)/2
                if solve(mid)>=-1e-8:lo=mid
                else:hi=mid
            if lo==0 or hi>=.299999:continue
            value=lo
        else:value=brentq(solve,lo,hi)
        roots.append([name,value,solve(value)])
    roots.append(['Integration EUR m',b['npv']*120/b['intpv']+120,None])
    pd.DataFrame(roots,columns=['test','threshold','residual']).to_csv(O/'roots.csv',index=False)
    for name,key1,key2,xs,ys in [('Operating','margin','growth',np.arange(.11,.191,.01),np.arange(-.02,.121,.02)),('Economics','price','scale',np.arange(55,86,5),np.arange(0,1.801,.3))]:
        grid=pd.DataFrame([[calc(**{key1:x},**(dict(savecap=y,salescap=y) if key2=='scale' else {key2:y}))['npv'] for x in xs] for y in ys],index=ys,columns=xs)
        grid.to_csv(O/(name+'.csv'))
    print(summary[['npv','paid','lowcover','peak','headroom']].round(2),roots)
    tornado=[]
    for k,row in r.spec.iterrows():
        tornado.append([k,*[calc(**{k:q})['npv']-b['npv'] for q in (row.low,row.high)]])
    pd.DataFrame(tornado,columns=['driver','low','high']).to_csv(O/'tornado.csv',index=False)
    r.spec.to_csv(O/'distributions.csv')
    mc()
def mc():
    stats=[];checks=[];conv=[]
    n=100000
    z=np.random.default_rng(r.SEED).standard_normal((n,len(r.spec)))
    assert np.array_equal(z,np.random.default_rng(r.SEED).standard_normal(z.shape))
    for case in ['Central','Independent','Stress','Uniform']:
        x=r.sample(z,case)
        R=r.corr(case)
        latent=z@np.linalg.cholesky(R).T
        err=abs(np.corrcoef(latent.T)-R).max()
        assert err<.02 and np.linalg.eigvalsh(R).min()>0
        for k,(a,b,c,*_) in r.spec.iterrows():
            assert x[k].between(a,c).all()
            if k=='delay':dist=max(abs(x.delay.value_counts(normalize=True).sort_index().values-[.6,.3,.1]))
            else:dist=kstest(x[k], 'uniform',args=(a,c-a)).statistic if case=='Uniform' else kstest(x[k],triang((b-a)/(c-a),loc=a,scale=c-a).cdf).statistic
            assert dist<.012
            checks.append([case,k,err,dist])
        y=pd.concat([r.simulate(x.iloc[i:i+5000]) for i in range(0,n,5000)],ignore_index=True)
        pd.testing.assert_frame_equal(y.iloc[:5000],r.simulate(r.sample(z[:5000],case)))
        stats.append(dict(case=case,**r.stats(y)))
        for i in [10000,25000,50000,n]:
            a=y.npv[:i];conv.append([case,i,a.mean(),(a>0).mean(),a.std()/np.sqrt(i)])
        assert abs(conv[-1][3]-conv[-2][3])<.005 and abs(conv[-1][2]-conv[-2][2])<6
        if case=='Central':
            for i in range(10):
                v=calc(**x.iloc[i].to_dict())
                for k in ['npv','g26','g27','peak','dcfeq']:np.testing.assert_allclose(v[k],y[k][i],rtol=0,atol=1e-7)
            y.npv.to_csv(O/'npv.csv',index=False)
            x.corr(method='spearman').to_csv(O/'ranks.csv')
    pd.DataFrame(stats).to_csv(O/'risk.csv',index=False)
    pd.DataFrame(checks,columns=['design','variable','max latent error','CDF or frequency gap']).to_csv(O/'checks.csv',index=False)
    pd.DataFrame(conv,columns=['design','paths','mean','positive','mean SE']).to_csv(O/'convergence.csv',index=False)
if __name__=='__main__':run()
