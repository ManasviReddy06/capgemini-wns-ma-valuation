# Decision register • design vintage 1

These are analyst choices. No historical inputs, numeric economic assumptions or management targets have been loaded.

|ID|Choice and rationale|Challenge before use|
|---|---|---|
|D01|Value at July 7, 2025 immediately before release. Use last completed local sessions for market variables to avoid reaction.|Check trading holidays, rumors, prior abnormal returns and earlier windows.|
|D02|Use nominal USD millions for WNS DCF and EUR millions for consolidated reporting to match operating disclosures.|Test FX paths and alternative currency-consistent discounting.|
|D03|Use a partial year to December 2025 then CY2026–30 for comparable full years and EPS tests. End-period discounting with actual days/365.|Test midyear timing and longer competitive fade.|
|D04|Compare cash offer and intrinsic equity on the same date and fully diluted perimeter. Model closing date as a scenario before actual close is observed.|Test timing, award treatment and interim cash generation.|
|D05|Use recurring synergy only while supported by retention and continuing investment.|Test finite duration, delayed adoption and no benefits.|
|D06|Use conditional simulations to quantify uncertainty, not empirical deal success frequencies.|Vary dependence and distribution families, publish sampling error.|

Before activating any economic driver add ID, owner, vintage, scenario, unit, period, low/base/high or distribution, source or rationale, dependencies, sensitivity and review status. Unknowns remain missing. No implicit zero defaults.

## Phase 2 • Historical conventions

H01 uses WNS IFRS through March 2023 and US GAAP from March 2024 to keep full annual statements internally consistent. Preserve the alternative comparatives. H02 defines FCF as CFO less gross capex, excluding acquisition spend. H03 uses operating profit as EBIT and keeps combined impairment add-backs separate. H04 retains as-filed expense signs and defines current debt inclusive of current term maturities, excluding leases. H05 uses reported revenue for margins and net operating working capital cash effects for WC. H06 treats net acquisition settlements as investing activity. No FX assumptions or impairment estimates. See [definitions and limitations](outputs/data_quality.md).

## Phase 3 • WNS standalone

The [full register and formula rationale](docs/valuation.md) and [scenario inputs](data/original/valuation_cases.csv) govern this phase. D03 is revised for WNS standalone to March 2026 stub plus five full March years through FY2031. No post-announcement evidence. The 70/30 beta blend, 8% target debt, 125 bp borrowing spread, 3% cash reserve, share-rights proxy, normalized tax, operating drivers and exit haircuts are analyst judgments. The share count ambiguity and January ERP vintage are open limitations. No probability weights assigned.

## Phase 4 • Relative valuation

The [selection matrix](data/original/relative/screen.csv) and [methodology](docs/relative.md) govern this phase. Two primary BPM names, five including extended peers, equal weights, July 3 closes with July 2 stress, last available balance-sheet shares and native US GAAP LTM results. Trading EV uses the March WNS cash bridge of $20.347m and Phase 3 diluted proxy. Trailing and forecast deals use distinct WNS periods. Proxies using unadjusted EBITDA are diagnostic only. No pooled control premium or automatic valuation weights.

## Phase 5 | Integrated acquisition

[Assumptions, conventions and formula explanations](docs/merger.md) and [case inputs](data/original/merger_cases.csv) govern the model. Assume December 31, 2025 completion and flat USD 1.1767 per EUR. Midpoint assumes 30% incremental contribution, 3.75% debt cost, 50% excess cash sweep and 9% discounting for operating benefits with a flat perpetuity. Award settlement, purchase accounting and financing are estimates. See the [formula ledger](outputs/merger/ledger.csv) for individual drivers.

## Phase 6 | Conditional risk assumptions

[Distribution register, reasons and sensitivities](docs/risk.md) and [numeric bounds and loadings](outputs/risk/drivers.csv) form the Phase 6 register. All 12 laws are subjective. Seed 20250707. Central Gaussian copula with triangular continuous priors and discrete delays. Compare independence, shared stress and uniform marginals. Peak leverage screens 1.15x, 1.25x and 1.50x are analyst thresholds. Prior phases frozen.

## Phase 7 | Live scenario conventions

[Platform assumption guide](docs/platform.md) and [field bounds and units](src/platform_model.py). Editable limits are UI stress ranges. The model defaults to fixed cash with optional debt percentage. Live risks shift rate draws and scale amounts around Phase 6. Retain at least one percentage point between simulated WACC and perpetual growth, cap delay at two years and floor coupons at zero. Published references remain frozen.

## Phase 8 | Retrospective conventions

[Research chapter](docs/retrospective.md) and [variance table](data/post/variances.csv) use later amount less frozen estimate, divided by frozen estimate for relative differences. Financing costs use nominal principal weights on rounded effective rates, with no deal-only allocation. The annualized amortization proxy assumes full years and straight-line recognition of two newly identified assets. Group debt and sales hurdles are directional. No new original-model assumptions or conversion rates.

## Phase 9 | Publication basis

No new economic calibration. Price sensitivities hold operating cash flows, claim counts and payment dates fixed. Printed values round from the selected case. The PowerPoint exhibits use the announcement midpoint unless identified as comparative or retrospective. [Release guide](docs/publication.md).


## Audit overlays | 15 December 2026

The original economics remain fixed. Review-only tests retain WNS recurring stock compensation after 21% tax against the existing normalized buyer denominator, vary the March treasury interpretation, remove the estimated USD 46m buyback adjustment in isolation and distinguish cash-funded uses from actual issuance including legacy refinancing. Funding flags show paths requiring support without changing NPV. See audit/REPORT.md for sensitivities and limitations.

## Validation controls | 17 December 2026

No financial assumptions changed. Validation uses the existing 20250707 seed and the approved scenarios. Financial and rate tolerances are in validation/validation_config.py. Distribution tests use absolute CDF distance 0.02, frequency tolerance 0.02 and latent correlation tolerance 0.04 at 20,000 draws. The four-standard-error half-sample test checks simulation noise. These diagnostics do not estimate real-world forecast accuracy. Loss conditional on no observed negative paths is undefined.

## Source reconciliation | 17 December 2026

Preserve the separate debt definitions. Historical issuer net debt includes signed derivatives on borrowings. The simplified forecast excludes future derivatives. EUR 20m explains the FY24 difference. ECB July 4 fixing and July 7 gazette date are distinct. The source register converts currency scales, percentage points and expense signs explicitly. No DCF or transaction driver was reset.

## Excel reconciliation · 17 December 2026

No economic assumption changed. Reconciliation uses absolute 1e-7 plus relative 1e-10 times the absolute benchmark. Invalid stress inputs are discarded. Review peer omissions before relying on EV.

## Investment committee stress review · 17 December 2026

Analyst stresses and credit screens are in reports/stress/inputs.csv and reports/Stress_Testing_Report.pdf pages 3 and 7–8. FY26 target anchor fixed. 6x minimum cover, 1.5x maximum leverage and full payoff by 2030 are screens only. Frozen announcement assumptions unchanged.

## Final QA review · 17 December 2026

The issuance check compares committed funding with acquisition borrowing plus legacy refinancing. Gross program uses remain a separate disclosure. No economic assumptions changed.

## Independent challenge · 17 December 2026

The duration challenge in validation/duration_review.py removes the present value of after-tax operating benefits after the indicated last year, without working-capital recovery. Discount rates, reinvestment, timing and saved inputs are unchanged. The alternative March denominator is a diagnostic. No numerical base assumption changed.

## Portfolio presentation · 18 December 2026

No financial assumptions changed. The merger and valuation methodology hashes were updated for wording changes only. Original files and digests are preserved in revision 2b9193b.
