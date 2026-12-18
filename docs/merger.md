# Phase 5 | Capgemini acquisition of WNS

**Announcement-date model • July 7, 2025 • EUR millions unless marked • conditional on completion**

The midpoint case creates €661.04m of operating benefits in present value against €991.35m required. Buyer NPV is **−€330.31m**. The maximum justified price is **$67.95 per share**. Normalized EPS can meet both published expectations even while the buyer earns a negative NPV. Valuation depends on the standalone DCF and the durability of benefits. The result is an ex ante scenario, not observed deal performance.

## Using the workbook

Select Midpoint, Low, High, Downside or Zero in **Control B2**. The default is Midpoint. Each choice drives a single five-year model. The home sheet compares EPS against the independent buyer forecast. A red FAIL means review Checks before interpreting any output. Blue on amber identifies analyst inputs. Blue on light blue identifies public terms, historical observations or frozen prior-phase calculations. The evidence column distinguishes them. The scenario table contains editable parameters, including the management ranges. Green figures link to other calculations. The [calculation ledger](../outputs/merger/ledger.csv) maps each row and column to Excel expressions and Python results for all cases.

- Inputs B5 is the offer, B16 is USD per EUR, B19 is cash deployed, B90 is frozen standalone equity in USD millions and B92 scales benefits. Control I is the active scenario. Use B92 = 149.97% in Midpoint to approximate break-even. Restoring 100% restores the selected path. The main workbook contains no hidden scenario calculations.
- Calendar rows 4–8 are March fiscal years 2026–31. Rows 9–13 use December 2026–30. Deal and Opening reconcile transaction costs, award cash, acquisition financing, allocation and opening balances. Acquirer provides independent EPS denominators. Purchase, Benefits and Funding support Earnings, Cashflow and Balance. Economics holds the NPV and inverse solutions.
- [Inputs and dated documents](../data/original/merger_evidence.csv), [case assumptions](../data/original/merger_cases.csv) and [results](../outputs/merger/results.csv) accompany the workbook. The spreadsheet is editable independently. CSVs are frozen build snapshots. Preserve custom spreadsheets separately before rebuilding.

## Verified terms and their limits

The [July announcement](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/) supplies consideration, premiums, run rates, expectations and financing. It expressly cautions against treating estimates as guidance. The [SEC filing index](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/0001193125-25-155862-index.htm) confirms July 7 availability. [Section 3.2(a)](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718dex21.htm) supplies the June 30 capitalization. The [8-K](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718d8k.htm) describes awards and conditional acceleration. No later closing data calibrate this model.

|Item|Calculation|Result|
|---|---|---:|
|Premium to July 3|$76.50 / $65.38 − 1|17.01%|
|Reported 30-day / 90-day VWAP premiums|Rounded by issuer, no back-solved VWAP|27% / 28%|
|Ordinary shares|June 30 outstanding, no treasury|42.893906m|
|Ordinary cash|Shares × $76.50|$3,281.38m|
|Vested rights and unvested rights at maximum|1.160368m + 1.973649m|3.134017m|
|Fully diluted gross claims|Shares + both groups, excluding 50,000 ungranted|46.027923m|
|Total face exposure|Maximum rights × $76.50 including ordinary shares|$3,521.14m|
|Closing award cash|Vested plus 20% of unvested at maximum|$118.96m|
|Subsequent service award payments|Remaining 80% of unvested at maximum|$120.79m|

[Historical price](https://chartexchange.com/symbol/nyse-wns/historical/) uses the July 3 close. The [ECB July 4 reference rate](https://eur-lex.europa.eu/eli/C/2025/3613/oj/eng/pdf) is $1.1767 per euro. Divide dollar amounts by this rate. This last pre-deal fixing is held constant for balance sheet, payment and forecast flows. Economic growth in both companies is in nominal reporting currencies, with no speculative FX drift, translation reserve or hedge P&L. Fixed exchange rates allow one consistent EUR scenario. Changing FX retranslates the target and price together.

The $3.3bn headline rounds the ordinary cash amount. Do not add the entire disclosed $0.4bn gross-obligation estimate to fully diluted value. Footnote 8 includes award consideration. March borrowings of $243.468m plus modeled gross awards of $239.752m exceed that rounded indication by $83.22m. Measurement dates, performance conditions, cash settlement and precision differ. The exact reconciliation is unavailable. The ledger shows the discrepancy explicitly.

With March net financial debt of −$20.347m, ordinary-only EV is $3,261.04m and gross-rights EV is $3,500.79m. The closing allocation instead uses $3,400.35m paid at close, adds borrowing and subtracts estimated December cash and investments to obtain $3,336.40m operating EV. Gross rights, purchase accounting consideration and closing cash have different scopes. The June count supersedes the proxy of 46.831409m used in Phases 3–4 for transaction calculations. It does not overwrite those analyses.

Assume no ordinary issuance or award movement after June, all holders acknowledge the 20% clause, no additional acceleration, full eventual service and maximum performance. Model remaining awards evenly over 2026–28. Actual vesting schedules, employee departures and the division between past and future service were unavailable. Closing award payments are assumed to represent acquisition consideration, later payments incremental compensation with no tax benefit. This deliberately conservative split is illustrative. The target forecast includes ordinary recurring compensation for future services. Do not duplicate legacy settlements in recurring pay. Actual award accounting would require allocation under IFRS 3 B56–B62 and IFRS 2.

## Timing, financing and opening balance sheet

December 31, 2025 is an analyst close convention based on anticipated completion by year-end. The first full consolidated period is CY2026. WNS annual figures come from the [Phase 3 base forecast](../outputs/valuation/forecast.csv). Divide the FY26 stub flows by 267/365 for annual equivalents. CY t = 25% of March FY t + 75% of March FY t+1, divided by FX. This assumes even activity without pretending to have unpublished quarterly figures. The December target balance sheet starts in March, adds nine months of forecast earnings and operating investment and estimates cash after interest, tax and buybacks. Never sum two closing balances.

The $46m estimated cash reduction reflects the approximate 0.703m difference between the prior March economic share proxy and June ordinary shares at the July 3 quote. Issuance, cancellations and buyback timing are unresolved. It is a sensitivity input, not historical cash flow. The corresponding DCF reduction is used only in the valuation bridge. Removing it improves midpoint NPV to −€291.22m. There is no second addition for acquired cash in NPV.

|Acquisition uses|EUR m|Acquisition sources|EUR m|
|---|---:|---|---:|
|Ordinary purchases|2,788.63|Existing buyer cash|1,000.00|
|Closing award payments|101.10|New acquisition debt|2,131.64|
|Target debt retirement|206.91|||
|Transaction costs|35.00|||
|Total|3,131.64|Total|3,131.64|

Add €800m on both sides for replacement of Capgemini's June redemption. Program funding totals €3,931.64m including fees. Total modeled gross issuance is €2,931.64m. The €4bn commitment is a capacity check. The release’s approximate amounts imply €3,944.39m including the legacy bond before fees. The existing bond replacement has no incremental EPS burden versus the same buyer standalone. The model assumes immediate permanent takeout, no separate bridge carrying period and no debt issuance fees. No contingent termination fee is charged to a successful deal.

The 3.75% analyst coupon rises to 5.25% in Downside. Interest = opening acquisition borrowing × rate. Cash use costs 2.25% per year in foregone interest. There is no benefit on additional idle cash. Required principal is the lesser of 10% of original borrowing and opening borrowing. Sweep the lesser of remaining principal, 50% of positive residual annual cash after capital returns and required repayment, and cash above the €1.2bn floor. Principal is paid at year-end. This sequencing avoids circular interest and cash. An uncovered floor breach fails the integrity gate. Residual borrowing outside the five-year horizon would require later repayment or refinancing.

### Illustrative purchase accounting

At closing, expense €35m of nondeductible transaction costs separately. Remove old WNS goodwill and eliminate target equity. Retain the remaining book values as fair value proxies and add incremental customer, technology and brand values equal to 65%, 15% and 5% of annual FY26 gross sales. These are scenario coefficients. No customer attrition study, relief-from-royalty calculation or third-party fair value opinion was available. Legal tax bases are presumed unchanged.

|Allocation|EUR m|
|---|---:|
|Customer relationships|788.51|
|Technology|181.96|
|Brand|60.65|
|Total incremental identifiable intangibles|1,031.13|
|Opening deferred tax liability at 25%|257.78|
|Identifiable net assets after deferred taxes|1,184.67|
|New goodwill|1,705.06|
|Purchase consideration|2,889.73|

Goodwill = purchase consideration − identifiable net assets. It is the acquisition residual, never a balance sheet balancing adjustment. No goodwill amortization or impairment forecast. Straight-line step-up amortization uses 12, 5 and 3 years respectively. Annual charge = asset / life × remaining fraction of the year, capped at one year. CY26 incremental amortization is €122.32m, reducing the DTL by €30.58m. No cash tax deduction arises from that reversal. Goodwill, legacy amortization and the DTL are shown separately. See [IFRS 3](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-3-business-combinations/).

## Operating assumptions and consolidation

- **Buyer.** Start from FY24. Flat 2025 sales and 13.4% operating margin are midpoints of the announcement outlook under fixed FX. Thereafter use 3% sales growth and unchanged margin. Other operating costs of 2.5% approximate 2024's 2.62%. Statutory EBIT equals management operating margin amount less those costs. Use 28% buyer tax, 21% target operating tax, fixed legacy net finance income of €13m and €6m minority earnings. Treat the net finance result as recurring and omit separate associates income. Gross buyer interest uses FY24 borrowing and lease interest. Underlying D&A including impairment remains €683m, hence EBITDA is a proxy. The June bond is replaced at existing economics.
- **Reinvestment.** Buyer capex is 1.5% of sales and WC absorbs 10% of sales changes. Hold lease and residual liability balances flat. Roll PP&E and reinvested spending by gross capex less depreciation other than ROU and intangible charges. Capitalize all new non-lease spending in a common PP&E and investment pool. Hold ROU assets constant through replacement, with principal approximated by depreciation. Remaining legacy intangibles run down at FY24/25 acquisition amortization until exhausted. Group distributions and buybacks are 65% of standalone owner income. Keep shares constant as a dilution-neutral simplification. Model ordinary share compensation as cash-equivalent economic cost without a separate increase to reserves.
- **Accounting alignment.** WNS gross sales include repair pass-through. Its disclosed adjusted operating margin applies to a different denominator. Add back fixed US GAAP lease cost and deduct ROU depreciation, an EBIT increase of ($45.326m − $29.602m) / FX. Put the same amount in financing so pretax income is unchanged. WNS short and variable rentals remain expenses. Capgemini lease principal proxy is €297m. The main leverage ratio excludes leases from debt while IFRS-like EBITDA excludes lease interest and depreciation. It is an analytical indicator, not a covenant. ROIC includes lease financing in invested capital.
- **Synergies.** Management ranges apply to exit rates at December 2027. Midpoint uses €120m sales and €60m savings, with an assumed 30% contribution after recurring costs and maintenance. Sales ramp exits at 30% then 100%, savings at 50% then 100%. Annual benefit uses the average of start and end run rates. Recognized sales are €18m, €78m and €120m over 2026–28. Savings are €15m, €45m and €60m. EBIT benefits are €20.4m, €68.4m and €96m. Additional WC is 12% of incremental recognized sales changes. Assume negligible separate growth capex and recurring maintenance embedded in contribution. Integration costs of €120m are twice midpoint savings, allocated 60/30/10%. These are analyst judgments.
- **Downside.** Allow only 40% of sales and 65% of savings, with a 20% margin. Sales exit ramps are 10/50/85/100% and savings 20/65/90/100%. Implementation costs rise to €180m. The delay reflects cross-selling execution, overlap and retention risk, not a management forecast. The Zero case incurs the same acquisition and implementation costs without benefits.
- **Combined earnings.** Add buyer EBIT, calendarized target EBIT and realized benefits. Deduct PPA amortization, integration expense and post-service awards. Deduct net financing costs. Current tax equals standalone buyer tax plus target operating tax plus buyer-rate tax on incremental synergies less integration, interest and lost interest income. Book tax subtracts DTL release. Subtract minority income for parent earnings. No new equity is issued.
- **EPS.** Basic and diluted EPS divide parent earnings by 170.201409m and 176.375256m shares respectively, held constant at CG24 figures. Normalized EPS uses ordinary shares under CG24 Note 11. Add back after-tax buyer other operating costs, WNS share compensation and legacy acquired amortization, integration expense, PPA amortization net of DTL release and incremental awards. WNS compensation scales with sales. Lost income and new interest remain expenses. The normalization is an analyst approximation. Pre-benefit EPS subtracts current after-tax benefit, holding the debt path fixed. Accretion = combined EPS / comparable standalone EPS − 1. EPS goals appear only in the comparison, never as forecast drivers.
- **Cash and balance sheet.** CFO starts from consolidated income, adds D&A, subtracts the DTL release and WC investment and reverses net interest for financing classification. CFI is negative gross capex. CFF includes interest net, lease principal, distributions and repayments. Closing cash = opening cash + CFO + CFI + CFF. Closing equity = opening equity + consolidated income − distributions. Operating WC investment increases current assets, with operating liabilities constant. Balance rows 22–29 independently reconstruct aggregated asset and liability categories. No retained-earnings or cash balancing plug.
- **Returns.** Net debt = financial loans − cash − current treasury investments. Interest coverage = EBIT / gross interest including leases. NOPAT = EBIT less income tax adjusted to remove financing tax effects. Group ROIC = NOPAT / average opening and closing equity plus net debt and lease liabilities. This includes acquisition goodwill and is not a deal IRR.

## Shareholder value and break-even

Use announcement-date EUR. Discount deterministic closing and implementation outlays at the 2.25% cash rate assuming completion. Closing is 177/365 years away. Use actual days / 365 for each subsequent December. Discount risky synergy FCFF at 9% in the range cases and 10.5% in Downside. These are analyst hurdle rates, not observed EUR WACCs. Use a flat perpetuity after CY2030 with no perpetual real growth or further WC investment. An alternative removes benefits after 2035 with no WC recovery.

1. Standalone equity = (Phase 3 $2,495.66m − estimated $46m outflow) / FX = €2,081.81m. Full acquired equity includes retained interim value. No dividend leakage assumed. Funding and target debt are already handled in the equity perimeter.
2. Synergy FCFF = (savings + incremental sales × contribution) × (1 − buyer tax) − incremental WC. Present value equals €182.44m explicit plus €478.60m continuation. The tail is a major risk. Implementation PV includes integration net of tax and remaining award cash.
3. Buyer NPV = €2,081.81m + €661.04m − €2,858.72m upfront PV − €34.62m fees PV − €179.82m implementation PV = **−€330.31m**. Borrowing proceeds, debt service and lost cash yield affect funding and EPS but are not deducted again. No incremental financing tax shield is capitalized separately. Changing the coupon alone leaves this unlevered value test unchanged.
4. Required PV = discounted gross award-linked and share consideration + fee PV + after-tax integration PV − standalone equity. Minimum common capture = max(0, required PV / PV at 100% of selected targets). Hold ramp, contribution and costs fixed. Midpoint requires 149.97%, equivalent to €143.97m steady pretax benefit versus €96m modeled. A requirement above 100% exceeds the chosen opportunity set. The downside figure is measured against its original gross targets with its slower ramp and lower margin, not relative to its unequal realized capture fractions.
5. Maximum USD offer = (standalone EUR value + synergy PV − fee PV − integration PV) / PV of paying one USD on each eligible share and right. That factor includes closing shares, vested and accelerated awards, plus the other awards discounted over three annual installments, all divided by FX. The maximum is $67.95 in Midpoint. It is a break-even economic price, not a bid recommendation.
6. At the midpoint, a 2035 sunset gives −€641.37m. A 40% sales contribution improves NPV to −€247.16m. Substituting the Phase 3 bull standalone equity of $3,757.90m gives +€742.38m, an isolated valuation sensitivity holding the EPS forecast fixed. The conclusion depends heavily on WNS standalone economics.

## Interpreting the model

The purchase price compensates sellers. Cash synergies must pay back the difference between that price and standalone value. Accounting profit can increase through consolidation even when the added cash flows are too small. At the midpoint, normalized EPS rises 4.74% before 2026 benefits and 7.69% including 2027 benefits. Reported EPS falls 5.94% and 1.45% because amortization and integration hit earnings. A model that meets an EPS target can still destroy shareholder value.

**Model review questions**

1. How can $3.3bn of cash consideration coexist with $3.52bn of maximum diluted exposure?
2. Why is a €4bn bridge commitment different from €2.13bn of incremental acquisition borrowing?
3. How does a deferred tax liability increase goodwill and then affect reported profit?
4. Why does €120m of revenue opportunity contribute only €36m of mature EBIT before savings?
5. What must change for the midpoint buyer NPV to reach zero despite EPS accretion?

Defend the completion convention, interim buyback estimate, award split, comparison denominator, marginal tax rates, lease reclassification, integration schedule and synergy duration. No historical closing accounts or subsequent financial evidence are included.

## Rebuild and controls

From the project root in PowerShell, run the following. Native recalculation requires desktop Excel. The exported workbook is already recalculated.

```powershell
.\.venv\Scripts\python.exe -m src.merger
.\src\verify_merger.ps1
.\.venv\Scripts\python.exe -m pytest -q
```

The full suite passed **53 tests**. Desktop Excel matched **3,880 formula evaluations** across five cases within €0.000001m or the equivalent native numerical tolerance. It also identified a cleared required input and repriced both midpoint break-even controls to zero NPV. Tests independently reconstruct cash flows, award consideration, purchase accounting and numerical roots. Annual balance sheets, cash, DTL, debt, earnings and independent component roll-forwards reconcile. Verification establishes calculation consistency, not external confirmation of illustrative terms.
