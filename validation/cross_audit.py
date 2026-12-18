"""Run from repository root after recalculating the two snapshots with Excel."""
from pathlib import Path
import json, math, re, sys
import pandas as pd
import openpyxl as xl
from openpyxl.utils import get_column_letter as col
from audit import recalculate as a
from scipy.optimize import bisect

R=Path('reports')
ledger=pd.read_csv('outputs/merger/ledger.csv').dropna(subset=['key'])
def compare(stage):
    d=Path('qa/cross')/stage
    rows=[]
    def put(metric,x,y,why):
        ok=isinstance(x,(float,int)) and math.isfinite(x) and math.isfinite(y)
        delta=x-y if ok else None
        rows.append([metric,x,float(y),delta,delta/abs(y) if ok and y else None,
                     'PASS' if ok and abs(delta)<=1e-7+1e-10*abs(y) else 'FAIL',why])
    def check(s,c,k,v,unit):
        put(k,w[s][c].value,v,f'{s}!{c} | {unit} | {book}')
    hist=pd.read_csv(R/'VERIFIED_FINANCIAL_DATA.csv').query("layer=='Historical'")
    for book in ['Acquisition','Historical_analysis','WNS_valuation','Relative_valuation']:
        w=xl.load_workbook(d/(book+'.xlsx'),data_only=True)
        main=book=='Acquisition'
        if main or book=='Historical_analysis':
            for company,start,op,eb,fc,g,unit in [('WNS',2021,13,12,46,67,'USD k'),('Capgemini',2020,19,18,52,63,'EUR m')]:
                s=('H_' if main else '')+company
                prev=None
                for j in range(5):
                    c=col(2+j)
                    y=start+j
                    group=hist[(hist.company==company)&(hist.fiscal_year.astype(str)==str(y))]
                    v=group.set_index('financial_metric').project_value.astype(float)
                    rev=v.REV
                    k=f'{company} FY{y} '
                    if prev is not None:check(s,c+str(g),k+'growth',rev/prev-1,'%')
                    prev=rev
                    check(s,c+str(g+2),k+'EBIT margin',v.EBIT/rev,'%')
                    put(k+('EBITDA margin' if eb==12 else 'EBITDA proxy margin'),w[s][c+str(eb)].value/w[s][c+'6'].value,(v.EBIT+v['DA' if eb==12 else 'DAI'])/rev,f'{s}!{c}{eb}/{c}6 | derived ratio | {book}')
                    check(s,c+str(fc),k+'FCF',v.CFO+v.CAPEX,unit)
                    for i in range(6,g):
                        key=w[s]['G'+str(i)].value
                        if key in v and pd.notna(v[key]):check(s,c+str(i),k+key,v[key],'register units')
        if main or book=='WNS_valuation':
            p='D_' if main else ''
            cases=a.read('data/original/valuation_cases.csv')
            for n,(case,h) in enumerate(cases.iterrows(),2):
                z,op=a.standalone(**h)
                s=p+case
                for i,key in [(18,'ke'),(21,'wacc')]:check(p+'Drivers',col(n)+str(i),case+' '+key,z[key],'%')
                df=(1+z['wacc'])**-a.discount(2031,3,31)
                z.update(tv=z['pv_tv']/df,shares=a.shares,exit_tv=h.multiple*(op[-1][1]+op[-1][0]*h.da))
                z['exit_ev']=z['pv_fcff']+df*z['exit_tv']
                for i,key in [(21,'pv_fcff'),(23,'tv'),(24,'pv_tv'),(25,'ev'),(31,'bridge'),(32,'equity'),(35,'shares'),(36,'price'),(39,'exit_tv'),(40,'exit_ev'),(41,'exit_price')]:
                    check(s,'B'+str(i),case+' '+key,z[key],'USD/share' if 'price' in key else 'm shares' if key=='shares' else 'USD m')
                for j,(rev,profit,wc) in enumerate(op):
                    f=a.stub if not j else 1
                    df=(1+z['wacc'])**-a.discount(2026+j,3,31)
                    flow=f*(profit*(1-h.tax)+(h.da-h.capex)*rev-wc)
                    for i,key,val in [(7,'Sales',rev),(9,'EBIT margin',profit/rev),(10,'EBIT',profit*f),(16,'FCFF',flow),(17,'DF',df),(18,'PV',flow*df)]:
                        check(s,col(j+2)+str(i),f'{case} FY{26+j} {key}',val,'ratio' if i in (9,17) else 'USD m')
            args=cases.loc['Base'].to_dict()
            for i,k in enumerate(['growth','margin'],25):
                root=bisect(lambda x:a.standalone(**dict(args,**{k:x}))[0]['price']-76.5,.001,.5)
                check(p+'Sensitivity','B'+str(i),'Reverse '+k,root,'%')
            for t in pd.read_csv('outputs/valuation/sensitivity.csv').itertuples():
                disc=t.axis=='discount'
                kw=dict(wacc=t.row,g=t.column) if disc else dict(margin=t.row,growth=t.column)
                check(p+'Sensitivity',col(t.j+4)+str((7 if disc else 17)+t.i),f'{t.axis} {t.i} / {t.j}',a.standalone(**dict(args,**kw))[0]['price'],'USD/share')
        if main or book=='Relative_valuation':
            for i,(_,t) in enumerate(pd.read_csv('outputs/relative/trading.csv').iterrows(),3):
                for j,(k,v) in enumerate(t.iloc[2:19].items(),3):
                    if pd.notna(v):check(('R_' if main else '')+'Trading',col(j)+str(i),t.ticker+' '+k,float(v),'trading export')
    z,op=a.standalone(**args)
    for case,h in a.read('data/original/merger_cases.csv').iloc[:,2:-1].T.iterrows():
        params=h.astype(float).to_dict()
        ramps=[(params.pop('ramp'+str(j)),params.pop('cost'+str(j))) for j in range(1,4)]+[(1,1)]*2
        out=a.acq(z['equity'],op,**params,fx=1.1767,ramps=ramps)
        out.update(premium=76.5/65.38-1,intpv=0)
        for j,f in enumerate([.6,.3,.1,0,0],1):
            cost=params['intcost']*f
            out['integration'+str(j)]=cost
            out['intpv']+=cost*.72/1.0225**a.discount(2025+j,12,31)
        for book in ['Acquisition','Capgemini_WNS_merger']:
            w=xl.load_workbook(d/(case+'-'+book+'.xlsx'),data_only=True)
            for t in ledger.itertuples():
                if pd.isna(t.formula) and t.key not in out:continue
                try:v=float(getattr(t,case))
                except ValueError:continue
                if math.isfinite(v):check(t.sheet,col(t.column)+str(t.row),case+' '+t.key,out.get(t.key,v),t.unit+(' independent' if t.key in out else ' ledger'))
            if book=='Acquisition':
                for i,key in [(4,'premium'),(5,'price'),(6,'benefits'),(7,'npv'),(8,'maxprice'),(9,'pre1'),(10,'post2')]:
                    check('Decision','B'+str(i),case+' '+key,z['price'] if i==5 else out[key],['%','USD/share','EUR m','EUR m','USD/share','%','%'][i-4])
                for i in range(14,19):
                    check('Decision','B'+str(i),case+' offer shift '+str((i-16)*5),out['npv']*(1-(i-16)*5/(out['maxprice']-76.5)),'EUR m')
    from src.platform_model import BASE,evaluate
    probes=pd.read_csv(d/'probes.csv').iloc[:5]
    for (_,t),key in zip(probes.iterrows(),['price','fx','growth','margin','g']):
        value=float(t.test.split(',')[-1])*(100 if key in ['growth','margin','g'] else 1)
        v,stand,_=evaluate(dict(BASE,fixed_share=False,**{key:value}))
        put(t.test+' NPV',t.npv,v['npv'],'Dashboard | EUR m')
        put(t.test+' DCF',t.price,stand['price'],'Dashboard | USD/share')
    df=pd.DataFrame(rows,columns=['Metric','Excel Result','Python Result','Difference','Percentage Difference','Status','Explanation'])
    df.to_csv(R/f'cross_{stage}.csv',index=False)
    print(df.Status.value_counts(),df[df.Status!='PASS'].head(6).to_string(index=False))
    return df

if __name__=='__main__':
    for stage in sys.argv[1:] or ['after']:compare(stage)
