# Stress review | 17 December 2026

The information cutoff remains 7 July 2025. The scenarios are hypotheses. The 28 rows include the base case and a deliberately downside-heavy sample. The proportion of positive rows has no probabilistic meaning.

## Rebuild

Run python -m src.stress from the project root with project dependencies. Then run src/stress_book.mjs with Node resolving @oai/artifact-tool, and python src/stress_report.py using ReportLab. Use validation/recalculate_excel.ps1 -Stage stress for a native Excel copy and python -m validation.validation_engine --excel for the suite. The PDF includes narrative tied to this vintage. Recheck the text against updated tables before reuse. The workbook Decision sheet computes changes, classification and credit flags. Other sheets are snapshots. Driver edits require rerunning Python. Embedded rates use decimals. The three PNGs reproduce PDF pages 4–6.

## How to read a result

Buyer NPV measures discounted value less discounted cost. A euro of cross-selling only contributes its margin before tax and investment. The steady midpoint EBIT benefit is €120m × 30% + €60m = €96m. A 150% realization assumption asks for half as much again. A month of delayed delivery reduces present value even when the final target stays the same. The stress model moves revenue and cost realization in whole-year increments while keeping spend dates fixed.

The floor of 6x cover and ceiling of 1.5x net debt / EBITDA are analyst screens. The workbook also flags remaining acquisition principal after 2030. Peak leverage uses year ends only. Gross program capacity in risk.csv compares uses before fees including legacy refinancing with the facility. It differs from the issuance headroom in scenarios.csv which deducts cash funding. Neither is an automatic default indicator.

## Validation

195 tests passed with native Excel. All 28 recalculated Decision rows matched the Python scenarios and credit rules within 1e-7 absolute tolerance where numeric. The largest empirical marginal gap was 0.0041 rounded up and largest latent correlation error 0.0081 rounded up. 100,000 paths per design share common random numbers. No named event probability is implied. See checks.csv, convergence.csv and ranks.csv.

## Financial review

1. Why does a 300 bp coupon increase leave unlevered NPV unchanged?
2. How would you defend a terminal synergy benefit that survives beyond 2035?
3. Which contract evidence could distinguish AI pricing pressure from productivity gains?
4. Why can stronger dependence increase both the upside probability and tail loss?
5. How would you set a bid below the zero-NPV ceiling?

Defend the duration of benefits, EBIT contribution, fixed FX convention, growth basis, sweep policy and the use of a group credit screen alongside deal-specific NPV. A new client loss changes the revenue level once. Repeating the same haircut every year would imply a different business failure.
