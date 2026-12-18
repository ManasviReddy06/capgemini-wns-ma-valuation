# Model validation | Capgemini–WNS

20261218T031756Z UTC · all • PASSED • 218 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

Qualified educational review. A passing result supports the tested equations and controls. It cannot establish investment merit, synergy attainability or source authenticity.

|Test module|Passed|Failed or error|Skipped|
|---|---:|---:|---:|
|test_acquisition_premium|6|0|0|
|test_challenger|8|0|0|
|test_comparables|1|0|0|
|test_cross_reconciliation|3|0|0|
|test_dashboard|12|0|0|
|test_data_quality|12|0|0|
|test_dcf|10|0|0|
|test_end_to_end|9|0|0|
|test_eps_accretion|5|0|0|
|test_excel_reconciliation|1|0|0|
|test_financial_ratios|1|0|0|
|test_financial_statements|3|0|0|
|test_financing|6|0|0|
|test_history|8|0|0|
|test_independent_review|14|0|0|
|test_intake|12|0|0|
|test_merger|9|0|0|
|test_merger_model|16|0|0|
|test_monte_carlo|14|0|0|
|test_platform|3|0|0|
|test_publication|3|0|0|
|test_purchase_price_allocation|5|0|0|
|test_relative|10|0|0|
|test_retrospective|3|0|0|
|test_reverse_dcf|2|0|0|
|test_risk|5|0|0|
|test_sensitivity|1|0|0|
|test_source_verification|4|0|0|
|test_stress|4|0|0|
|test_synergies|6|0|0|
|test_valuation|14|0|0|
|test_wacc|8|0|0|

## Native Excel results

- Excel checked 40 sheets, iteration disabled
- Downside ledger reconciled 776 cells
- Low ledger reconciled 776 cells
- High ledger reconciled 776 cells
- Zero ledger reconciled 776 cells
- Midpoint ledger reconciled 776 cells
- H_WNS,F7,blank,REVIEW actual REVIEW
- R_Prices,C7,blank,REVIEW actual REVIEW
- Inputs,B5,80,PASS actual PASS
- Inputs,B5,125,REVIEW actual REVIEW
- D_Drivers,C4,-0.99,REVIEW actual REVIEW

## Methods and limits

- Absolute tolerance 1e-07 in native units, zero relative tolerance for new numeric controls. Rate-specific checks use 1e-10. Annual forecast time uses actual days / 365. Monetary identities use full precision.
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
