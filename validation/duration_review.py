"""Value flat benefit tails of varying lengths without modifying original inputs."""
import numpy as np
import pandas as pd
from validation.independent_replay import rebuild, tau


def review():
    paths=pd.read_parquet('outputs/risk/draws.parquet')
    results=rebuild(paths)
    tail=(60*paths.savecap+120*paths.salescap*paths.cm)*.72/paths.hurdle/(1+paths.hurdle)**tau(2030)
    base_tail=96*.72/.09/1.09**tau(2030)
    factor=(44.4490038/1.0225**tau(2025)+1.5789192*np.mean([1.0225**-tau(i) for i in range(2026,2029)]))/1.1767
    case=rebuild(pd.DataFrame([dict(growth=.05,margin=.14,g=.025,wacc=.08489715576,fx=1.1767,savecap=1,salescap=1,cm=.30,hurdle=.09,delay=0,intcost=120)])).iloc[0]
    rows=[]
    for extra in [0,5,10,20,None]:
        gap=0 if extra is None else base_tail/1.09**extra
        y=results.npv if extra is None else results.npv-tail/(1+paths.hurdle)**extra
        rows.append(['Perpetual' if extra is None else str(2030+extra),case.npv-gap,case.price-gap/factor,y.mean(),y.gt(0).mean()])
        if extra==5:np.testing.assert_allclose(y,paths.finite,atol=1e-7,rtol=0)
    out=pd.DataFrame(rows,columns=['last_year','base_npv_eurm','ceiling_usd','mean_npv_eurm','probability_positive'])
    assert out.ceiling_usd.is_monotonic_increasing
    out.to_csv('reports/benefit_duration.csv',index=False)
    print(out.to_string(index=False))


if __name__=='__main__':
    review()
