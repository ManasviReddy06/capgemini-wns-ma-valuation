# Corrections and test history

## 17 December 2026 | Development

- History first run 14 passed and one failure. Pandas treated the literal NA ratio currency as null. Explicit parsing restored the unit distinction. Rerun 15 passed.
- Valuation group 19 passed. The WACC example uses an independent 25% debt case with a 25% tax rate, 10.25% cost of equity and 6% pretax debt. Weighted cost is 8.8125%.
- Deal group 40 passed and one failure. My challenger carried the downside year-three ramp into year four. The approved schedule reaches 100% of the reduced capture from year four. Corrected the independent schedule and reran all 41 successfully.
- Direct invalid-input probes returned NPV €1,572.24m for FX −1 and €12,380.35m for a 110% margin. The simulator also accepted fractional delays, negative coupons and misspelled designs. Standalone rates accepted 120% tax. Added finite, denominator and economic domain checks in src/risk.py, src/merger.py and src/valuation.py. An empty conditional loss set now returns None. No forecast assumptions changed. Preserved original valuation code in audit/baseline and updated only the three amended hashes in audit/corrections.json. Targeted regression 67 passed, 103 deselected.
- Excel and dashboard group 12 passed and one failure. Three intentional blanks in R_Deals J4, J5 and J7 correspond to absent EV/sales. Required matching absent source, blank input and explicit conditional formula. All 13 passed on rerun.
- Frozen source and outcome files are unchanged. The initial audited revision is recoverable from commit 40e6e03. Subsequent automated results follow below.

## 20261217T044736Z UTC

all • BLOCKED • 183 passed, 0 failed, 0 errors, 0 skipped • native Excel Failed

No test exceptions reported.

### Native Excel host diagnosis

The initial 183-test run passed pytest but Windows PowerShell blocked script execution. Native Excel was not tested on that attempt. Selected installed PowerShell 7 when available without altering execution policy. Added live comparisons of every merger ledger formula in the five cases to the existing cycle and error checks.

## 20261217T044856Z UTC

all • PASSED • 183 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T045143Z UTC

history • BLOCKED • 15 passed, 1 failed, 0 errors, 0 skipped • native Excel Not run

- test_financial_statements.test_reported_equity_movements — failure — AssertionError: 
Not equal to tolerance rtol=0, atol=1e-07

Mismatched elements: 1 / 11 (9.09%)
Max absolute difference among violations: 2.
Max relative difference among violations: 0.00037383
 ACTUAL: array([   3444.,    4233.,    5352.,    6518.,    7559.,  688957.,
        818402.,  951601.,  979280., 1034388., 1207964.])
 DESIRED: array([   3444.,    4233.,    5350.,    6518.,    7559.,  688957.,
        818402.,  951601.,  979280., 1034388., 1207964.])

### Equity evidence extension

The first supplementary schedule missed a EUR 2m Capgemini FY2022 opening adjustment. The 2022 URD, section 5.2.5, PDF page 269, shows the first application of the IFRIC SaaS decision. Added the disclosed negative adjustment to the validation schedule only. Original accounts, tolerance and model forecasts unchanged.

## 20261217T045210Z UTC

history • PASSED • 16 passed, 0 failed, 0 errors, 0 skipped • native Excel Not run

No test exceptions reported.

## 20261217T045222Z UTC

all • PASSED • 184 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## Source review | 17 December 2026

The independent Capgemini extractor initially found two total equity labels and two FY24 capex measures. It stopped on ambiguity. Restricted matching to the numeric total equity row and gross purchases excluding the net-of-disposals disclosure. Corrected the peer balance parser to exclude scale metadata. The source register separates the FX observation and publication dates, the issuer debt definition and the model debt definition. No underlying numeric historical transcription change was indicated. Original files retained.

## 20261217T051343Z UTC

all • PASSED • 188 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T052619Z UTC

all • PASSED • 191 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T053413Z UTC

all • PASSED • 195 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T053813Z UTC

all • PASSED • 195 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T121836Z UTC

all • PASSED • 204 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T122009Z UTC

all • PASSED • 204 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261217T123944Z UTC

all • BLOCKED • 216 passed, 1 failed, 0 errors, 0 skipped • native Excel Passed

- test_merger.test_independent_valuation — failure — ValueError: Invalid price, discount rate, tax denominator or diluted shares

## 20261217T124129Z UTC

all • PASSED • 218 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.

## 20261218T031756Z UTC

all • PASSED • 218 passed, 0 failed, 0 errors, 0 skipped • native Excel Passed

No test exceptions reported.
