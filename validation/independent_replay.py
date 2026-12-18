"""Independent reconstruction from reviewed anchors. No production engine imports."""
import datetime as dt
import numpy as np
import pandas as pd
from scipy.optimize import brentq

def tau(y,m=12):
    return (dt.date(y,m,31)-dt.date(2025,7,7)).days/365

def rebuild(x):
    fx=x.fx
    rate=x.wacc
    g=x.g
    net=1378*(1+x.growth.to_numpy()[:,None])**np.arange(6)
    gross=net+49.442
    ebit=gross*(.13+np.outer(x.margin-.13,np.linspace(0,1,6)))
    cash=ebit*.79-gross*.002-np.diff(gross,prepend=1314.942,axis=1)*.12
    t=np.array([tau(y,3) for y in range(2026,2032)])
    flow=cash.copy()
    flow[:,0]*=t[0]
    flow[:,-1]+=ebit[:,-1]*.79*(1+g)*(1-g/.15)/(rate-g)
    ev=np.sum(flow/(1+rate.to_numpy()[:,None])**t,axis=1)
    eq=ev+106.902+156.913-.03*1314.942-.482-243.468+(cash[:,0]-243.468*.056*.79)*(1-t[0])
    upfront=42.893906+1.160368+.2*1.973649
    later=.8*1.973649
    pricepv=(upfront/1.0225**tau(2025)+later*np.mean([1.0225**-tau(i) for i in range(2026,2029)]))/fx
    use=x.intcost*.72*sum(w/1.0225**tau(i) for i,w in enumerate([.6,.3,.1],2026))
    benefit=prior=0
    for i in range(1,6):
        n=i-x.delay
        sales=120*x.salescap*np.select([n<=0,n==1,n==2],[0,.15,.65],default=1.)
        profit=60*x.savecap*np.select([n<=0,n==1,n==2],[0,.25,.75],default=1.)+sales*x.cm
        cf=profit*.72-(sales-prior)*.12
        benefit=benefit+cf/(1+x.hurdle)**tau(2025+i)
        prior=sales
    benefit+=profit*.72/x.hurdle/(1+x.hurdle)**tau(2030)
    funds=(eq-46)/fx+benefit-35/1.0225**tau(2025)-use
    return pd.DataFrame(dict(ev=ev,eq=eq,benefit=benefit,price=funds/pricepv,npv=funds-pricepv*76.5))

def main():
    ke=.0435+.0433*(.7*.92+.3*1.09)*(1+.79*.08/.92)
    rate=ke*.92+.056*.79*.08
    p=dict(growth=.05,margin=.14,g=.025,wacc=rate,fx=1.1767,savecap=1,salescap=1,cm=.30,hurdle=.09,delay=0,intcost=120)
    def case(**kw):return rebuild(pd.DataFrame([dict(p,**kw)])).iloc[0]
    b=case()
    print('ke wacc',ke,rate,'EV equity benefits ceiling NPV',b.to_dict())
    print('per claim',b['eq']/46.831409,b['eq']/49.631409,'premium',76.5/65.38-1)
    print('DCF reverse',brentq(lambda y:case(growth=y)['eq']/46.831409-76.5,0,.3))
    print('no terminal synergy',b.npv-96*.72/.09/1.09**tau(2030))
    x=pd.read_parquet('outputs/risk/draws.parquet')
    m=rebuild(x)
    for k,j in [('eq','dcfeq'),('benefit','benefits'),('price','maxprice'),('npv','npv')]:
        print(k,abs(m[k]-x[j]).max())
        np.testing.assert_allclose(m[k],x[j],atol=1e-7,rtol=0)
    print('positive',m.npv.gt(0).mean(),'mean',m.npv.mean(),'p05',m.npv.quantile(.05))
    print('conditional loss both EPS',m.npv[(x.g26>=.04)&(x.g27>=.07)].lt(0).mean())
    print('all claims',46.027923*76.5,'common',42.893906*76.5,'draw',(44.4490038*76.5+243.468)/1.1767+35-1000)
if __name__=='__main__':
    main()
