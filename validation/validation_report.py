"""Reports use observed pytest outcomes and fresh reconciliation results."""
from collections import Counter
from pathlib import Path
import pandas as pd
from .validation_config import ATOL,PHASES

def evidence():
    from src.retrospective import verify
    from src.platform_model import evaluate,BASE
    from openpyxl import load_workbook
    from audit import recalculate as a
    from .reconciliation import checked_deal,facts_check
    n=verify()
    f=facts_check(pd.read_csv('data/original/facts.csv',keep_default_na=False,na_values=['']))
    data=f"""# Data quality

Checked {n} frozen file identities including archived versions of corrected code. {len(f)} historical records, {sum(f.status=='present')} populated and {sum(f.status=='missing')} explicitly missing.

|Company|Metric|Missing observations|
|---|---|---:|
"""
    for (entity,key),group in f[f.status=='missing'].groupby(['entity','metric']):
        data+=f'|{entity}|{key}|{len(group)}|\n'
    data+="""
Capgemini D&A and EBITDA gaps reflect the lack of an isolated depreciation measure in the selected series. D&A including impairments is a separate proxy. No missing values were set to zero.

WNS amounts are USD thousands, repair-net sales USD millions and Capgemini amounts EUR millions. Ratios have no currency. The March 2023 IFRS cash flow closing balance of 127,898 differs from the US GAAP comparative of 137,309 in W25. The latter is the opening balance for March 2024. This basis change is 9,411 USD thousands.

The [supplementary schedule](../validation/equity_movements.csv) reconciles retained balances on each reported basis. Its source IDs join to [documents](../data/original/documents.csv). Capgemini 2022 includes a EUR 2m reduction for first application of the IFRIC SaaS decision. The WNS March 2023 US GAAP comparative is separate from the historical IFRS observation.

The source register and publication dates support cutoff checks. They do not authenticate every source or prove the absence of hindsight in subjective assumptions. Original filing archive limitations remain in [the audit](../audit/REPORT.md). See individual test results for executed checks.
"""
    a.R.clear()
    a.deterministic()
    a.history()
    a.relative()
    a.risk()
    v=checked_deal()
    live,d,_=evaluate(dict(BASE,fixed_share=False))
    book=load_workbook('release/Acquisition.xlsx',read_only=True,data_only=True)
    rec="""# Cross-model reconciliation

The independent implementation in audit/recalculate.py rebuilds valuations from drivers. The table compares the release workbook cache with Python and the dashboard adapter. The separate native Excel status is in the main report.

|Metric|Python|Excel|Dashboard|Largest absolute difference|
|---|---:|---:|---:|---:|
"""
    for j,k in enumerate(['price','premium','intrinsic','benefits','npv','maxprice','g26','g27'],3):
        engine=a.standalone(.05,.14,.025)[0]['price'] if k=='intrinsic' else v[k]
        excel=book['Decision']['B'+str(j)].value
        app=d['price'] if k=='intrinsic' else live[k]
        a.compare('Decision',k,[excel,app],[engine,engine])
        rec+=f'|{k}|{engine:.9f}|{excel:.9f}|{app:.9f}|{a.R[-1][-2]:.3g}|\n'
    book.close()
    df=pd.DataFrame(a.R,columns=['group','test','n','calculated','reference','max_error','ok'])
    rec+="""
Price, intrinsic and maxprice are USD per claim. Benefits and NPV are EUR millions. Premium and EPS changes are decimal rates. The intrinsic reference is the independent DCF. Other Python values use the production model.

|Comparison group|Checks|Largest difference|Failures|
|---|---:|---:|---:|
"""
    for tag,g in df.groupby('group'):
        rec+=f'|{tag}|{len(g)}|{g.max_error.max():.3g}|{sum(~g.ok)}|\n'
    rec+='\nIndependent replay covers ten company-years, five merger cases and four simulation designs. Raw source checks run separately under pytest.\n'
    review=Path('verification/review.md')
    if review.exists():
        data+='\n'+review.read_text(encoding='utf8')
    return data,rec,df

def write_reports(stamp,phase,cases,failed,native,out):
    root=Path('reports')
    root.mkdir(exist_ok=True)
    counts=Counter(c[2] for c in cases)
    note='Not run' if native is None else ('Passed' if native else 'Failed')
    detail='\n'.join(f'- {a}.{b} — {s} — {msg[:500]}' for a,b,s,msg in cases if s!='passed')
    if native is False:
        detail+='\nNative Excel did not complete all checks. Review '+out.as_posix()+'/excel.txt.'
    if phase=='all':
        try:
            data,rec,df=evidence()
            if (root/'CROSS_PLATFORM.md').exists():
                rec+='\n'+(root/'CROSS_PLATFORM.md').read_text(encoding='utf8')
            df.to_csv(out/'comparisons.csv',index=False)
            failed |= not df.ok.all()
            if not df.ok.all():
                detail+='\n'+df.loc[~df.ok].to_string(index=False)
        except Exception as e:
            failed=True
            detail+='\nEvidence generation failed: '+repr(e)
            data=rec='Evidence generation incomplete. See ERROR_LOG.md.'
        for file,body in [('DATA_QUALITY',data),('RECONCILIATION',rec)]:
            (root/(file+'_REPORT.md')).write_text(body+'\nRun '+stamp+' UTC.\n',encoding='utf8')
    status='BLOCKED' if failed else ('PARTIAL' if counts['skipped'] else 'PASSED')
    summary=f"{phase} • {status} • {counts['passed']} passed, {counts['failure']} failed, {counts['error']} errors, {counts['skipped']} skipped • native Excel {note}"
    with (root/'ERROR_LOG.md').open('a',encoding='utf8') as log:
        log.write(f'\n## {stamp} UTC\n\n{summary}\n\n{detail or "No test exceptions reported."}\n')
    if native is False:
        detail+='\nNative Excel did not complete all checks. Review '+out.as_posix()+'/excel.txt.'
    if phase=='all':
        md=f"""# Model validation | Capgemini–WNS

{stamp} UTC · {summary}

Qualified educational review. A passing result supports the tested equations and controls. It cannot establish investment merit, synergy attainability or source authenticity.

|Test module|Passed|Failed or error|Skipped|
|---|---:|---:|---:|
"""
        for module in sorted(set(c[0] for c in cases)):
            tally=Counter(c[2] for c in cases if c[0]==module)
            md+=f"|{module}|{tally['passed']}|{tally['failure']+tally['error']}|{tally['skipped']}|\n"
        if native:
            md+='\n## Native Excel results\n\n'+''.join('- '+s+'\n' for s in (out/'excel.txt').read_text(encoding='utf8').splitlines() if s)
        md+=f"""
## Methods and limits

- Absolute tolerance {ATOL:g} in native units, zero relative tolerance for new numeric controls. Rate-specific checks use 1e-10. Annual forecast time uses actual days / 365. Monetary identities use full precision.
- Seed 20250707. Four 100,000-draw replays. Distribution screens use 20,000 draws per design, maximum CDF deviation below 0.02, delay frequencies within 0.02 and latent correlations within 0.04. These are diagnostic limits, not calibration evidence. The positive-NPV standard error must be under 0.002 and half-sample differences within four estimated standard errors.
- Assets equal liabilities plus total equity including minorities. Projected equity increases by group profit less distributions. The supplementary equity schedule tests WNS retained earnings and Capgemini consolidated retained earnings plus other reserves. A separate Capgemini retained earnings balance and a complete historical cash borrowing roll-forward remain unverified. Debt components and projected repayments are tested separately.
- FCFF equals after-tax EBIT plus D&A less investment and incremental working capital. Terminal reinvestment equals growth divided by mature ROIC. Acquisition value deducts discounted claims and implementation costs once. EPS is an earnings ratio and does not measure the price paid for future cash flows.
- Dashboard tests use Streamlit AppTest and the pricing adapter. Browser layout and hosting remain outside scope. Native Excel is optional and separately labeled. Cached formula values cannot demonstrate recalculation on their own.

[Data quality](DATA_QUALITY_REPORT.md) · [Reconciliation](RECONCILIATION_REPORT.md) · [Corrections and exceptions](ERROR_LOG.md)

## Review questions

1. Why does changing the accounting basis affect the opening cash comparison?
2. Why does the perpetual model need reinvestment when growth is positive?
3. How does the zero-benefit case expose double counting?
4. Why can normalized EPS rise alongside negative acquisition NPV?
5. Which assumptions remain uncertain even after simulation convergence?

Be prepared to defend the share denominator, dollar discount rate, calendar interpolation, recurring compensation treatment, reinvestment and synergy duration.
"""
        (root/'MODEL_VALIDATION_REPORT.md').write_text(md,encoding='utf8')
    print(summary)
    return int(failed)
