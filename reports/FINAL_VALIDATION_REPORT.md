# Independent review of Capgemini–WNS

Beyond the Acquisition Price: A Quantitative and Strategic Evaluation of Capgemini's Acquisition of WNS

17 December 2026 | Independent educational review of the working project at and after Git 2e21e08. Information cutoff 7 July 2025. Subsequent evidence is segregated. This technical review provides no audit assurance.

## Investment conclusion

**The base case favors a lower offer.** The technical implementation is credible. Precision in valuation and probability exceeds the economic evidence. The model supports repricing under the chosen assumptions. It does not establish that Capgemini actually destroyed value.

**Financial modelling accuracy.** Statement ties, currency units, claim timing and independent arithmetic are strong. The share roll, interim cash estimate, leases and recurring compensation require economic reconciliation.

**Valuation methodology.** Sound FCFF and reverse valuation. A dated risk premium, judgmental beta mix, sparse comparables and heavy terminal dependence limit conviction.

**Research depth.** Substantial primary-source and post-close work. The research would be stronger with client-level economics, grant records and an independent price tape.

**Quantitative sophistication.** Reproducible simulation, dependence alternatives and model challenges are useful. The distribution bounds, dependence and benefit lives remain largely subjective.

**Originality.** Connecting earnings, buyer value, dilution and subsequent evidence is distinctive. The methods are standard. The analysis applies established valuation methods.

**Technical implementation.** Native Excel, Streamlit, regression tests and an isolated rebuild work. Some interfaces previously failed silently. Byte-level portability, limited coverage of report builders and dependence on desktop Office remain concerns.

**Business judgment.** The analysis distinguishes earnings accretion from value. More evidence is needed on customer repricing, implementation costs and alternatives to acquisition.

**Professional presentation.** Clear institutional layout, native charts and a usable board memo. Several dated reports coexist. A short evidence guide and clearer distinction between proxies and observed figures would improve reviewability.

## Reconstructing the price

**Historical anchors [1–3].** WNS FY25 generated $1,314.942m of gross revenue and $175.439m of EBIT. Revenue excluding repair payments was $1,265.5m. FY25 CFO less gross investment equals $207.161m minus $54.117m, or $153.044m. Capgemini FY24 revenue, EBIT, attributable income and operating cash flow were €22,096m, €2,356m, €1,671m and €2,526m.

**Challenge the margin story.** Reported WNS EBIT rose $34.519m. A $30.882m FY24 impairment explains most of the comparison. Simply adding that charge back moves FY24 margin from 10.65% to 12.98%, versus 13.34% in FY25. This single adjustment is a diagnostic, not a complete normalization. A 14% terminal margin needs operating evidence.

**The offer [4–6].** $76.50 / $65.38 minus one gives 17.01%. The exact close is a vendor input. The issuer corroborates the rounded premium. June common shares of 42.893906m imply $3,281.384m. Adding 1.160368m vested and 1.973649m maximum unvested units increases gross exposure to $3,521.136m. Immediate payout of all rights is not assumed.

**Funding [4–7].** With 20% conditional acceleration assumed, closing claims total 44.4490038m. Multiply by $76.50 and divide by 1.1767 USD per EUR to get €2,889.73m. Add €206.91m debt refinancing and €35m fees, less €1,000m cash. The resulting loan is €2,131.64m. Adding €800m legacy refinancing produces €2,931.64m issuance. Gross uses and borrowing are different. No separate $400m charge is added on top of overlapping liabilities.

**Accounting challenge.** Financial borrowing of $243.468m less cash and investments of $263.815m gives $20.347m net cash. Lease and award treatment must be consistent across comparisons. The calendar blend is 25% of one March year plus 75% of the next. It ignores seasonality. The €79.94m first-year interest estimate is 3.75% of opening acquisition debt.

## Standalone value and the opposing case

**Discount rate [8–10].** The July 3 ten-year yield was 4.35%. January implied ERP was 4.33%. Weighting unlevered industry betas 0.92 and 1.09 at 70/30 and relevering at 8% debt with a 21% tax rate gives 1.038. Cost of equity is 8.84%. Weighting that at 92% and 5.60% × (1 − 21%) at 8% gives 8.4897% USD WACC. The beta weights and debt spread are analyst choices. The ERP predates July.

**DCF mechanics.** Start with $1,378m net guidance midpoint and restore $49.442m of repair payments. Grow net revenue 5% and ramp gross EBIT margin from 13% to 14%. FCFF is taxed EBIT plus D&A less capex and working capital investment. Include 267/365 of the first year. Mature reinvestment equals 2.5% growth divided by 15% ROIC. Discounting produces $695.85m explicit PV and $1,787.32m terminal PV.

**Equity bridge.** Enterprise value $2,483.17m plus net cash, less operating reserve and contingency, plus estimated elapsed retention gives $2,495.66m equity. Divide by the modeled 46.831409m claims to get $53.29. Note 18 can also support 49.631409m gross claims and $50.28. Neither is an exact award settlement calculation. The offer needs 14.81% net growth or 20.98% terminal EBIT margin standalone, varying one driver at a time.

**Strongest opposing case.** Recompute Genpact and EXL EV/EBITDA as 8,683.72 / 819.036 and 7,340.52 / 336.941. Apply each to $232.031m WNS EBITDA and add $20.347m net cash. Values span $52.96 to $108.37. Their $80.67 midpoint is above the offer. The two-peer result is highly sensitive to EXL. Expanded peers imply $52.96. A two-deal proxy or a two-peer median cannot settle the question.

**What could justify the deal.** The 8% growth, 16.5% margin and high-delivery operating case produces about +€407m. A buyer who has credible evidence of sustained cross-selling and pricing power could rationally reach a different conclusion. That evidence is not observable in the public model.

## Benefits, risk and durability

**Buyer economics.** €120m of extra sales at 30% contribution plus €60m savings yields €96m steady EBIT. Average the opening and exit ramps, apply 28% tax and deduct incremental working capital. Discount at 9%. Benefit PV is €661.04m. Required PV is €991.35m. The €330.31m gap means 149.97% common capture or a $67.95 offer at midpoint. The 2030 terminal benefit alone is €478.60m in present value.

**Independent duration challenge.** The following alternatives retain the same 100,000 input paths and costs. Only benefit survival changes. The tail is truncated without recovery of working capital. Each line shows last benefit year, base buyer NPV, offer ceiling and frequency of positive NPV.

**2030**   −€808.92m   |   $55.56   |   3.30%

**2035**   −€641.37m   |   $59.90   |   5.45%

**2040**   −€532.48m   |   $62.72   |   7.37%

**2050**   −€415.71m   |   $65.74   |   9.92%

**Perpetual**   −€330.31m   |   $67.95   |   12.14%

**EPS trap.** Both modeled EPS benchmarks were met on 35,067 paths. Among those, 25,537 lost buyer value, or 72.82%. A board monitoring EPS alone could miss an expensive acquisition. These are conditional scenarios. They do not show that either target has actually been achieved.

**Uncertainty.** Mean NPV was −€645.55m. The fifth percentile was −€1,446.14m. Sampling error around 12.14% is about 0.10 percentage point. Alternative dependency assumptions move the result from 5.72% to 19.20%. The stronger common shock also increases severe losses. The bounded central model excludes some named stresses, including zero savings and a discrete client departure. A precise point forecast is unsupported.

## Corrections and validation

**Findings preserved.** The first output was INITIAL_INDEPENDENT_FINDINGS.md, before code or evidence edits. SHA-256 29f17cfc482cf7e74077fa497c3b527af97efa010d79b77ed83b5ca98886c3e3. Read-only inventory covered 252 tracked files, including 77 Python syntax checks, Office ZIP integrity and headline inspection across six PDFs. This was targeted semantic review rather than independent proof of every line.

**Corrections.** The simulation now rejects extra driver columns, including an ignored offer. Merger controls reject out-of-order ramps, invalid tax and cash rates, impossible diluted counts and undefined capture reference bases. Zero realization against a positive reference remains supported. The stress engine rejects impossible margins. No central driver changed. Original source versions and the amendment manifest remain separate.

**Initial regression and remedy.** A new zero-price rejection broke a legitimate solver bracket. The first run recorded 216 passes and one failure. The mathematical endpoint was restored. Separate tests protect the solver and reject zero in the interactive interface. The existing solver test was unchanged.

**Later evidence only [11].** Consideration of €2,874m less €458m identifiable net assets gives €2,416m provisional goodwill. Against the model, consideration fell €15.73m and assets fell €726.67m. Goodwill rose €710.94m. The post-close matrix now explains both effects. The €388m reduction between two reported schedules is a different comparison. No claim of final allocation or achieved 2027 targets is warranted.

**Final local test.** Run 20261217T124129Z recorded 218 passed, zero failed and zero skipped. Desktop Excel tested 40 integrated sheets, 776 cells in each of five cases and five perturbations. Tests covered Streamlit AppTest, workbook controls, document tables and editable charts. The separate vector replay agreed on 100,000 central NPVs to within €0.0000001m, using the saved input paths.

**GitHub assessment.** Technically suitable for a qualified educational release. A portfolio-only copy rebuilt omitted paths, verified 80 freeze entries and returned 215 passes, three archive skips and zero failures without native Excel. No hosted workflow was run. Review and stage this revision before publication. Do not rely on older bundles for these corrections. No external publication is authorized.

## Source notes and scope

**[1](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm) WNS FY25 Form 10-K.** Consolidated statements, equity movements, Note 18 and Item 12. The balance sheet and note require a share-count sensitivity.

**[2](https://www.sec.gov/Archives/edgar/data/1356570/000119312525092158/d946724dex991.htm) WNS April 24, 2025 release.** Fiscal 2026 guidance for revenue less repair payments. This is a management forecast.

**[3](https://investors.capgemini.com/en/file/28667?download=1) Capgemini 2024 Universal Registration Document.** Archived issuer PDF 28667, PDF pages 380 and 383. The local copy was read directly.

**[4](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/) Capgemini announcement, July 7, 2025.** Terms, funding, integration ambitions and normalized EPS benchmarks. The last close was taken from project vendor data.

**[5](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718dex21.htm) WNS SEC agreement, exhibit 2.1.** Section 3.2(a), June 30 capital structure. Maximum performance conditions matter.

**[6](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718d8k.htm) WNS July 7 Form 8-K.** Item 1.01, employee award mechanics and conditional 20% acceleration.

**[7](https://eur-lex.europa.eu/eli/C/2025/3613/oj/eng/pdf) ECB reference rates.** July 4 fixing, published July 7. One euro buys 1.1767 US dollars.

**[8](https://fred.stlouisfed.org/data/DGS10) Federal Reserve H.15 via FRED.** DGS10 series, July 3, 2025. July 4 has no observation.

**[9](https://aswathdamodaran.blogspot.com/2025/01/data-update-2-for-2025-party-continued.html) Aswath Damodaran.** January 17, 2025 implied equity premium commentary. A dated academic estimate.

**[10](https://pages.stern.nyu.edu/~adamodar/pc/archives/betas24.xls) NYU Stern historical beta data.** Local betas24.xls, Industry Averages H24 and H30. Industry classification remains a judgment.

**[11](https://investors.capgemini.com/en/file/30861/?download=1) Capgemini H1 2026 financial report.** Note 10, provisional allocation. Post-announcement material excluded from original pricing.

**Scope.** The results depend on analyst judgments about beta, margins, dilution and the duration of operating benefits.
