# Capgemini / WNS | Independent model review
15 December 2026 • Original decision date 7 July 2025 • Qualified review, release for educational use only

## Opinion

The midpoint does not justify $76.50 on the modeled cash flows. The central estimate leaves a €330.31m shortfall even with perpetual benefits. The bull DCF alone reaches $80.24. A defensible recommendation is conditional repricing or evidence for higher standalone cash flows. A claim that the deal necessarily destroys value exceeds the evidence. Neither the €67.95 price ceiling nor the 12.14% success frequency is a market fact.

This is an technical audit. I found no demonstrated fabrication or material arithmetic error in the tested baseline. I cannot certify authenticity of every input, complete coverage of subsequent disclosures, or investment suitability. The review shares the original economic specification, so matching arithmetic cannot establish that the specification is right.

## Findings and correction register

**Critical** means the conclusion or integrity of the frozen record is demonstrably compromised. No confirmed critical finding in the work performed. Major issues can change a substantive inference or corrupt model results. Moderate issues affect controls or reproducibility. Minor issues affect interpretation or presentation.

|ID / severity|Finding and consequence|Disposition and evidence|
|---|---|---|
|01 Major|The merger API accepted an arbitrary result such as change={'npv':123}. A calculated field could bypass its formula. A misspelled driver could also disappear silently.|Corrected in src/merger.py. Reject derived fields and unknown keys. The dashboard and scalar replay now send first-year working capital through wcleft. Negative tests in tests/test_challenger.py. No evidence of a forced published result.|
|02 Major|Decision B11 could give false comfort after erasing historical sales or a peer price. A cross-sheet blank can become numeric zero. Several identical WNS facts were separate editable values.|Corrected in src/publish_excel.ps1 and release/Acquisition.xlsx. Added direct counts, peer positivity, DCF input and reverse repricing checks with error trapping. Linked cash, debt, earnings and cash-flow inputs where available across history, DCF, comparables and merger. These checks do not validate every editable fact or the meaning of a plausible number.|
|03 Major|Post-Acquisition Review showed a user-edited EPS scenario under announcement benchmarks. That could change the apparent forecast error.|Corrected in app.py. Frozen midpoint now survives an 8% borrowing-cost shock. Historical caption also identifies the IFRS / US GAAP switch.|
|04 Major|SEC downloads under data/raw for W21, W23, W24, W25, sec.json and wns.json contained access-denial HTML. A digest of the extract authenticates only the extract. Some historical and comparable inputs therefore lack an inspectable local original.|Open. Preserved the failed downloads locally, excluded them from the review package. SEC web review and independently transcribed anchors below reduce risk. Obtain complete filing snapshots and a second human sign-off on each line before external reliance.|
|05 Major|Adjusted earnings add back recurring WNS stock awards. Treatment alone flips both guidance comparisons. Normalized EPS also assumes a fixed buyer denominator.|Open judgment. See stress below. Require a management-definition bridge and explicit replacement awards, dilution and repurchase policy before attributing guidance credibility.|
|06 Major|Assumed persistence, beta blend, capture, joint tails, capital reinvestment and a two-name core peer group dominate the recommendation.|Open model risk. See replays below. No retrospective fitting.|
|07 Moderate|Checks B17 compared all program uses to the assumed bridge limit even when €1bn came from cash. The dashboard separately flags gross pressure. Scenario CSVs exported the inactive debt slider in fixed-cash mode.|Corrected. B17 checks issuance including refinancing and liquidity. Deal B30 preserves the pre-fee gross comparison. Both exports now show effective draw / uses. This is an analytical funding test, not a legal covenant opinion.|
|08 Moderate|Custom simulation paths could breach funding constraints even when the selected point passed. Aggregate positive NPV included them silently.|Corrected disclosure in app.py and src/risk.py. Flag issuance, negative draw, opening liquidity and annual cash shortfalls. Keep paths and disclose unpriced support. No issuance or annual floor misses in the four standard runs. No restructuring cost model.|
|09 Moderate|Clean rebuild lacked pypdfium2, the qa directory was assumed, and the prior ZIP omitted raw files needed for independent replication.|Pinned 5.15.2, created qa during workbook build and included the five URDs, NYU workbooks and archived price series in the review ZIP. Fresh installation on a second machine remains untested.|
|10 Minor|The sensitivity strip was called operating sensitivities although it changes price. The internal variable dta means liability here.|Renamed the strip. The positive liability sign, tax reversal and visible label were correct. Retained the historical key for compatibility.|

**Chain of custody.** Original ZIP SHA-256 CFCB596A4C063F1731E2E3963CD5463EAFC357507B072541CFBE397910D97F2C. Unchanged data/post/freeze.json covers 80 originals. Five superseded files are preserved in audit/baseline. src/retrospective.verify checks their original bytes plus the five live replacement hashes in corrections.json. Original phase workbooks are evidence snapshots. Use the integrated release for corrected controls. The publications retain their original financial conclusions. This report qualifies them. No transaction assumption or historical figure was overwritten.

## Independent reconstruction

Run python audit/recalculate.py from the root. It imports no project pricing routines, calculates independently from assumptions, then compares with the saved results. The file recalculation.csv gives number of observations, means and maximum absolute error for each comparison. Tolerance 1e-7 in each native unit, no relative tolerance. 1,232 comparisons passed, maximum difference below 8e-12. This includes 727 deterministic DCF, sensitivity, reverse and merger comparisons. Array tests use the worst path difference. Counts are arithmetic tests, not independent sources.

### 1. History, source integrity and cutoff • questions 1–4, 6 and 17

- Checked 220 Capgemini records for matching source lines and signed amount presence on the specified pages of the archived annual reports. This does not independently prove column choice. Detailed URLs and dates are in [documents](../data/original/documents.csv). In €m FY24 assets 25,660 equal liabilities 13,863 plus **total** equity 11,797. Owners alone 11,775 omit €22m minority equity. Apparent discrepancies of €12m–22m in the five years disappear on this basis.
- Independently checked sales, EBIT, operating cash flow and purchases for all five WNS years using the [FY23 20-F consolidated statements](https://www.sec.gov/Archives/edgar/data/1356570/000119312523146121/d443901d20f.htm) and [FY25 10-K consolidated statements](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm). FY25 USD thousands 207,161 less 54,117 gives 153,044 historical FCF. Capgemini FY24 €2,526m less €315m gives €2,211m on the same simple convention. Historical CFO includes financing and tax classifications. It cannot be discounted as unlevered FCF. Balance sheet, cash roll, EBIT and FCF identities passed for ten company-years.
- [SEC screen](source_screen.csv) covers 432 items. 396 nonzero magnitudes appeared in retrieved filing excerpts. 36 zero entries require semantic review. Numeric presence cannot verify sign, year, scale, taxonomy or a missing disclosure. Peer filing locators are in [relative sources](../data/original/relative/sources.csv). No exhaustive negative assurance on fabrication, references or page citations.
- FY23 IFRS EBIT and CFO of $167.323m and $204.961m compare with US GAAP comparatives of $156.142m and $175.966m. Treat FY23–24 margin and cash conversion trends cautiously. A uniform-basis panel would be preferable. FY25 gross revenue $1,314.942m differs from rounded repair-net revenue $1,265.5m. The [April FY26 guidance](https://www.sec.gov/Archives/edgar/data/1356570/000119312525092158/d946724dex991.htm) range $1,352m–1,404m is net. Add $49.442m only once to modeled net sales.
- Calendar 2026 combines 25% of March FY26 with 75% of March FY27, assuming flat quarterly seasonality. Calendar forecasts are full-year estimates, not October stub results. Divide USD amounts by 1.1767 USD per EUR, the [July 4 ECB fixing published July 7](https://eur-lex.europa.eu/eli/C/2025/3613/oj/eng/pdf). The fixing date and gazette date differ. Static translation suppresses currency path risk.
- The standalone uses pre-event operating data and a July 7 valuation origin. The [July 7 announcement](https://investors.capgemini.com/en/publication/capgemini-to-acquire-wns/) supplies deal terms and comparison hurdles. No later outcome was used to tune the challenger. Historical price archives are retrospective downloads. Checked hashes, July 3 session and raw closes for eight tickers. These are vendor records, not exchange-certified point-in-time snapshots.

### 2. DCF and relative value • questions 5–8 and 10

A dollar next year is worth less today. FCFF is EBIT × (1 − normalized tax) + D&A − capex − incremental operating working capital. Only the unelapsed FY26 fraction is discounted. The elapsed cash roll enters the equity bridge. A flat 12% investment in incremental revenue ignores payment-term shocks.

The July 3 [10-year yield](https://fred.stlouisfed.org/data/DGS10) was 4.35%. The January [ERP](https://aswathdamodaran.blogspot.com/2025/01/data-update-2-for-2025-party-continued.html) of 4.33% and [NYU industry betas](https://pages.stern.nyu.edu/~adamodar/pc/archives/betas24.xls) are lagged proxies. Verified H24 and H30. Weighting 0.92 and 1.09 at 70/30 yields 0.971. Relever with 1 + (1 − 21%) × 8/92. CAPM yields 8.8433%. Blending 92% equity with 8% debt at 5.6% after the tax shield gives 8.4897%. The spread, weights and no separate country premium require a defense.

|USD unless specified|Challenger|
|---|---:|
|PV of explicit FCFF / continuing operations, millions|695.85 / 1,787.32|
|Operating EV / equity, millions|2,483.17 / 2,495.66|
|Bear / base / bull per share|31.82 / 53.29 / 80.24|
|Base 10× exit alternative|58.68|
|Offer-implied annual net growth or terminal EBIT margin, one at a time|14.81% or 20.98%|

Terminal FCFF equals final NOPAT × (1 + g) × (1 − g / ROIC). Dividing by WACC − g and discounting gives 71.98% of EV at 2.5% growth and 15% ROIC. These returns must persist. The exit method replaces that terminal stream. The $12.49m equity bridge includes liquid balances, reserve, debt, other deduction and elapsed cash. Keeping operating leases in operating costs avoids deducting those liabilities again.

The 10-K uses conflicting issued and outstanding wording. Subtracting 2.8m treasury shares from 46.396722m issued and adding 3.234687m rights gives 46.831409m claims. Taking March outstanding literally instead yields $50.28. The separate May-based alternative is $50.26. June claims after a $46m estimated cash adjustment give $53.22. The cash deduction is a proxy for intervening repurchases. Removing it raises NPV by €39.09m. Neither the buyback cash amount nor exact award settlement follows from a net share change.

Peer LTM = annual less prior interim plus current interim. EV includes debt and minority claims less cash and liquid investments. P/E and FCF yield use equity. Recalculated five ratios across five profitable peers, both sets of quartiles and implied prices. Core median EV/EBITDA 16.19× gives $80.67 versus expanded 10.60× giving $52.96. Core is simply the midpoint of Genpact and EXL. Adding lower-margin operators moves the result materially. Adjusted precedent EBITDA differs from statutory EBIT plus D&A. Checked seven implied prices and [proxy benchmarks](https://www.sec.gov/Archives/edgar/data/1803599/000114036123031208/ny20009488x1_prem14a.htm) including Sykes 10.3× and OneLink 14.8×. Forward and legacy rows are separate evidence. Do not average all methods to imply precision.

### 3. Deal accounting and economics • questions 9–14 and 19

The premium is 76.50 / 65.38 − 1 = 17.01%. The [agreement §3.2](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718dex21.htm) count of 42.893906m ordinary plus 1.160368m vested plus 1.973649m maximum unvested gives $3,521.14m gross equity. Adding $243.468m debt and subtracting $263.815m liquid assets gives $3,500.79m EV. The gross claim ceiling differs from the approximately $3.3bn headline and from the assumed upfront amount. The allocation of unvested awards between purchase and service is illustrative.

- €2,889.73m upfront plus target debt takeout and fees gives €3,131.64m uses, financed by €1,000m cash and €2,131.64m borrowing. The €800m legacy rollover affects issuance, not purchase cost. Interest equals opening acquisition debt times coupon. Scheduled paydown precedes the surplus sweep and liquidity floor. 2026 net debt / EBITDA 1.112×. Group ROIC 9.95% includes legacy operations and cannot establish incremental deal returns.
- Remove historic goodwill, add identifiable uplift €1,031.13m and deduct deferred tax €257.78m. Net fair assets €1,184.67m imply €1,705.06m goodwill. Tax liability unwinds with amortization. The challenger rolled debt, cash, income, assets, liabilities and equity through five years for five cases. Balance identities alone cannot prove purchase accounting. Aggregate lease reclassification, constant legacy debt and simplified amortization limit comparability.
- €120m sales × 30% contribution + €60m savings = €96m pretax exit benefit. Timed average realization, tax and incremental working capital yield €661.04m PV. No separate capitalized synergy belongs in standalone EV. Subtract discounted claims, integration and fees from standalone equity plus benefits. Financing interest belongs in EPS and debt service. Deducting it again from unlevered value would double count financing. The fixed hurdle means coupon changes have zero direct NPV effect. Refinancing distress and leverage-dependent capital costs are omitted.
- Midpoint NPV −€330.31m, high −€220.14m, downside −€770.42m, zero −€991.35m. Common break-even realization is 149.97%, equivalent to €143.97m pretax at the same mix and timing. It is a requirement beyond the plan. €478.60m of benefits PV comes after year five. Ending benefits in 2035 reduces midpoint NPV to −€641.37m.
- Reported EPS changes −5.94% and −1.45% versus normalized +4.74% before benefits and +7.69% including benefits. Retaining WNS recurring stock compensation reduces the latter by calendar sales × 37.542 / 1,314.942 × 79% / buyer normalized profit. The results become 3.45% and 6.37%, below 4% and 7%. This isolates one adjustment while holding the buyer benchmark fixed. It is not a restatement of management guidance.

### 4. Simulation, publications and controls • questions 15–22

Recreated latent correlations, independent inverse triangular transformations, discrete delay and 100,000 draws per design with seed 20250707. Compared central paths and all four sets of published summary statistics. Central mean −€645.55m, median −€692.93m, fifth / 95th −€1,446.14m / +€318.87m. Conditional loss €781.05m. Both EPS thresholds clear on 35.07% of paths. Both clear while NPV is negative on 25.54% of all draws.

|Design|Positive NPV|
|---|---:|
|Central|12.140%|
|Independent|5.721%|
|Stress dependence|19.203%|
|Uniform marginals|15.877%|
|Central, 2035 benefit expiry|5.446%|

Stronger common shocks increase favorable joint extremes too. Stress dependence is not a recession forecast. Sampling error near 0.10 percentage points understates specification risk. The assumed WACC band of 7–11% exceeds terminal growth of 1–3.5% throughout. A single growth rate, flat FX per path, bounded costs, delay capped at two years and subjective factor loadings omit structural breaks. WACC, growth and margin have the widest published one-at-a-time NPV swings. Those are local tests, not causal shares of variance. Gross program pressure of 31.195% is distinct from actual borrowing failure.

The [FY25 accounts, Note 2B](https://investors.capgemini.com/en/file/30106?download=1) report €2,874m cash and initial goodwill €2,804m. The [interim report, Note 10](https://investors.capgemini.com/en/file/30861/?download=1) revises provisional goodwill to €2,416m, €710.94m above modeled goodwill. Cash was €15.73m below the model. Allocation error dwarfs consideration error. The €272m revenue stub cannot establish incremental cross-sales. Group half-year debt movement cannot settle a December 2026 test. Neither 2027 achievement nor isolated realized synergy follows from these figures.

[Excel log](excel.txt) records the native rebuild, 40-sheet cycle and formula-error scan with iteration off, link check and five perturbations. The publisher also tested all five cases against ledger formulas, a growth shock and the price root. No detected circular references or error cells in the release baseline. Static cached-value tests cover the two DCF grids and relative ranges. These checks cannot exclude every conditional cycle, hidden hardcode or feasible edit combination.

Automated checks cover all 12 Streamlit sections, bidirectional price controls, driver changes, saving, loading, reset, deletion, export contents and frozen EPS. No cross-browser, load, security or hosted deployment audit. Checked 10 native deck charts, generated Word tables and selected headline values in the 29-page paper, 18-slide deck, two-page memo and one-page case PDFs. Shared generator tables detect publication drift only. No claim of line-by-line verification of prose or independent reproduction of every chart label.

## Analytical judgment

The strongest evidence of finance judgment would be explaining why a seemingly accretive transaction still has a negative cash surplus. The weakest defense would be quoting precise probabilities, calling a blended beta observed, treating earnings adjustments as free money or relying on a passing test count. Reconstruct the consideration bridge from original disclosures.

1. Why does changing the discount rate dominate the case, and what evidence supports the beta weights and country-risk treatment?
2. How do you reconcile the March treasury ambiguity, June award count and approximate headline consideration without deducting cash twice?
3. Why should a buyer pay for perpetual savings when staff, technology and customer contracts must be renewed?
4. Which accounting adjustment flips the EPS result, and why can EPS rise while discounted shareholder wealth falls?
5. Why does stronger dependence increase the success rate, and what evidence would make you revise your prior?

Defend the revenue basis, calendar interpolation, cash perimeter, mature reinvestment return, comparable exclusions, award policy, financing boundary, synergy duration and conditions for abandoning the thesis. A strong answer states which new evidence would change the decision and keeps it outside the frozen forecast.



## Test record

[Original run](before.txt) 67 passed in 19.85 seconds. [Corrected run](after.txt) 73 passed in 28.73 seconds. During remediation the old replay tried to set derived fywc0 and was changed to supply its working-capital input. A new CSV test also needed numeric parsing for a mixed-type saved column. All original assertions on financial outcomes were retained. [Calculation log](recheck.txt) and [comparison table](recalculation.csv) accompany the native Excel log. Run python -m pytest -q from the extracted review archive after installing requirements.txt.
