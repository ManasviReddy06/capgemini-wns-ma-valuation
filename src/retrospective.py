"""One-way audit. python -m src.retrospective from repository root."""
from pathlib import Path
import json
from hashlib import sha256
import pandas as pd
from src.intake import check

D=Path('data/post')
def verify():
    hashes=json.loads((D/'freeze.json').read_text())
    changes=json.loads(Path('audit/corrections.json').read_text())
    assert changes.keys() <= hashes.keys()
    drift=[]
    for name,digest in hashes.items():
        # Public snapshot excludes superseded files. Verify all current files.
        expected = changes.get(name, digest)
        if sha256(Path(name).read_bytes()).hexdigest() != expected:
            drift.append(name)
    if drift: raise ValueError(f'Frozen file mismatch {drift}')
    return len(hashes)

def build():
    print('Frozen',verify())
    sources=pd.read_csv(D/'sources.csv').set_index('id',verify_integrity=True)
    fields=(D/'facts.csv').read_text().splitlines()[0].split(',')
    rows=[]
    for line in (D/'observations.txt').read_text(encoding='utf8').splitlines():
        if not line or line.startswith('#'): continue
        src,company,start,end,basis,loc,items=line.split('|')
        published=sources.loc[src,'published']
        if published>'2026-12-15': raise ValueError(src)
        forecast=basis.startswith('forecast')
        for pair in items.split():
            key,value=pair.split('=')
            value,_,code=value.partition(':')
            code=code or 'EUR'
            currency='' if code in ['pct','years'] else code[:3]
            unit='percent' if code=='pct' else 'years' if code=='years' else 'per share' if code.endswith('share') else 'amount'
            scale=1 if unit!='amount' else 10**9 if code.endswith('bn') else 10**6
            row=dict(zip(fields,['POST_'+key,company,key,start,end,published,'post',
                'management_forecast' if forecast else 'reported',basis,
                'IFRS' if basis.startswith('IFRS') else 'US GAAP' if basis=='US GAAP' else 'Other',
                currency,unit,scale,value,'present',src,loc,'','','later outlook' if forecast else 'later disclosure']))
            check(row,'post',sources.index)
            rows.append(row)
    df=pd.DataFrame(rows)
    t=df.set_index('metric',verify_integrity=True).value.astype(float)
    v=pd.read_csv('outputs/merger/ledger.csv').dropna(subset=['key']).set_index('key').Midpoint
    eqs={
        'First PPA':t.INTANG0+t.PPE+t.LIQUID+t.CASH+t.BORROW+t.PENSION+t.TAX0+t.OTHER0-t.NET0,
        'Second PPA':t.INTANG1+t.PPE+t.LIQUID+t.CASH+t.BORROW+t.PENSION+t.TAX1+t.PROVISIONS+t.OTHER1-t.NET1,
        'Unchanged consideration':t.PAID-t.PAID1,
        'Original goodwill':t.PAID-t.NET0-t.GW0,
        'Revised goodwill':t.PAID1-t.NET1-t.GW1,
        'Intangibles':t.INTANG1-t.INTANG0-t.CUSTOMER-t.TECHNOLOGY,
        'Award expense allocation':t.ACCRUAL+t.FUTURE_EXP-t.AWARD_EST,
        'Nine month revenue':t.Q3_REV+t.H1_REV-t.M9_REV,
        'Goodwill difference':(t.PAID1-v.cost)-(t.NET1-v.netfair)-(t.GW1-v.good)}
    if any(abs(x)>1e-7 for x in eqs.values()): raise ArithmeticError(eqs)
    changes=[]
    for name,k,y,unit in [
        ('Offer','price',t.PRICE,'USD/share'),('Takeover cash','cost',t.PAID,'EUR m'),
        ('Acquisition costs','tfee',t.FEES,'EUR m'),('Refinancing magnitude','refi',-t.REDEMPTION,'EUR m'),
        ('Customer uplift','customer',t.CUSTOMER,'EUR m'),('Technology uplift','software',t.TECHNOLOGY,'EUR m'),
        ('Total uplift','uplift',t.INTANG1-t.INTANG0,'EUR m'),('DTL magnitude','dta',-t.PPA_DTL,'EUR m'),
        ('Net identifiable assets','netfair',t.NET1,'EUR m'),('Goodwill','good',t.GW1,'EUR m'),
        ('Annualized amortization proxy','am1',t.CUSTOMER/t.LIFE_C+t.TECHNOLOGY/t.LIFE_T,'EUR m/year')]:
        changes.append([name,k,unit,v[k],y,y-v[k],y/v[k]-1])
    df.to_csv(D/'facts.csv',index=False)
    pd.DataFrame(changes,columns=['item','ledger_key','unit','midpoint','later_basis','later_minus_model','relative_delta']).to_csv(D/'variances.csv',index=False)
    pd.Series(eqs,name='residual').to_csv(D/'checks.csv')
    print(len(df),'records',len(eqs),'checks')
    print('EIR',sum(t['FACE'+j]*t['EIR'+j] for j in ('27','28','31','34'))/4)
    print('H1 burden',t.SEP_COUPONS+t.SEP_AMORT)
    print('Preclose margin',t.EBIT/t.REV,'stub margin',t.STUB_NET/t.STUB_REV)
    print('Debt increase',t.NET_CASH25-t.NET_CASH_H1)
    print('Remaining sales',v.sales1-t.M9_REV)
    print('Required net debt decline',-t.NET_CASH_H1-v.net1)
    verify()
if __name__=='__main__': build()
