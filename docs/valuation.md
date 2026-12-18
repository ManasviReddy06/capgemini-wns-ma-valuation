# Phase 3 | WNS standalone valuation

**7 July 2025, immediately before announcement • nominal USD millions • March year ends**

The base perpetual-growth model estimates $53.29 a share. Capitalizing EBITDA at 10× gives $58.68. At $76.50, the modeled equity consideration exceeds the first estimate by $1,086.94m on a common gross-rights share count. This comparison uses a hypothetical cash price on the valuation date. It is neither the announced aggregate purchase consideration nor a buyer NPV. No synergy, acquisition financing, control premium, later filing or closing adjustment enters operating forecasts.

|Case|WACC|Perpetuity EV|Equity|Per share|Exit method per share|Terminal share of EV|
|---|---:|---:|---:|---:|---:|---:|
|Bear|8.47%|1,485.08|1,490.34|$31.82|$34.93|67.5%|
|Base|8.49%|2,483.17|2,495.66|$53.29|$58.68|72.0%|
|Bull|8.51%|3,739.81|3,757.90|$80.24|$88.36|76.0%|

The bull case clears the offer. It requires several favorable developments at once. There is no assigned probability. The exit approach is a market-based cross-check. Do not average the two valuations mechanically.

## Audit trail

The [input ledger](../data/original/valuation_inputs.csv) records original units. The [evidence index](../data/original/valuation_sources.csv) separates market data, reported figures, forecasts and the deal price. The [driver matrix](../data/original/valuation_cases.csv) contains analyst decisions. Supplementary award detail for leverage is in Inputs rows 53–56, from W25's service awards table. Market data dates refer to the observation or release indicated. NYU files are January vintages, without an assumed publication day. W25 includes the 10-K historical base from [Phase 2](../outputs/source_register.csv). Values scale by native multiplier / 1,000,000. No FX conversion. WNS management's USD outlook embeds its own FX expectations.

In Excel blue indicates source or driver inputs. The three case tabs calculate live values independently. Inputs and Drivers hold historical comparisons and WACC. Sensitivity shows the price grids and inverse solutions. Calculations exposes every trial. Value contains live charts and their numeric tables. Each source ID maps to Sources. CSV and chart exports are snapshots. Rebuild after an input change.

## Forecast decisions and formulas

The revised scope uses a stub to March 2026, then the five years ending March 2027–31. This supersedes D03 for WNS alone. It avoids inventing a calendar-year split of management guidance. No June 2025 results are used. Forecasts are unlevered operating schedules. No full balance sheet or financing policy forecast is implicit.

|Analyst assumption|Bear|Base|Bull|
|---|---:|---:|---:|
|FY26 revenue less repair payments|1,326|1,378|1,404|
|Subsequent annual net sales growth|2%|5%|8%|
|FY26 → FY31 EBIT margin|11.5 → 11%|13 → 14%|14 → 16.5%|
|Gross capex / sales|4.7%|4.2%|4.0%|
|D&A / sales|4.1%|4.0%|3.8%|
|Incremental operating WC / sales change|15%|12%|9%|
|Normalized tax|24%|21%|18%|
|Perpetual growth|2%|2.5%|3%|
|Incremental terminal ROIC|10%|15%|20%|
|Exit EV / EBITDA|8×|10×|12×|

1. **Sales.** Revenue less repair payments rose from $868.7m in FY21 to $1,265.5m in FY25. Four-year CAGR = (ending / starting)^(1/4) − 1 = 9.86%. FY25 declined 1.46% from $1,284.3m. Management's April 24 guidance (G24) covers $1,352–1,404m in FY26. Set FY26 net sales = low + position × (high − low). Positions −0.5, 0.5 and 1 represent a miss half a range below guidance, midpoint and high end. I10 reports a 39% year-over-year drop in global first-quarter BPO contract value. This measure covers large contract awards, not recognized WNS revenue. The recent slowdown motivates sustainable growth below the historical CAGR. Contract renewals and automation could dampen headcount-led expansion. The bull case assumes stronger analytics demand and retention. No separate acquisition revenue is stacked on guidance.
2. **Annual revenue** = prior net sales × (1 + growth) + fixed repair payments. For the first year substitute guided net sales. Repair payments are approximated by $1,314.942m − $1,265.5m = $49.442m. The second number is rounded. Flat pass-through is a simplifying assumption. Gross revenue is the consistent denominator for costs and margins.
3. **Period exposure** = 267/365 for the first column and 1 thereafter. All stub flows use the same straight-line assumption. Years to payment = actual days from July 7 to each March 31 / 365. This includes the 2028 leap day. Timing is end-period. The elapsed 98 days appear only in the cash bridge. Valuation time within the day is ignored.
4. **Operating earnings.** Margin in year j = initial + j/5 × (final − initial), j = 0…5. EBIT = period sales × margin. FY25 earned 13.34%. FY24 operating income before the identified intangible impairment = (140.920 + 30.882) / 1,323.365 = 12.98%. This diagnostic is distinct from reported EBIT. Base assumes modest productivity improvement, bear assumes pricing pressure and bull assumes sustained improvements above recent performance. Forecast margins include future equity compensation and retention costs. Existing awards are modeled as outstanding claims. No separate add-back for compensation or deduction for the same future grants. W25 Note 4 employment-linked Kipi earnouts are treated within operating costs rather than additional debt.
5. **Tax.** Effective rate = reported tax / pretax profit = 37.290 / 207.404 = 17.98% in FY25. FY24 was 17.522 / 164.999 = 10.62%. The G24 guidance discussion flags unusual tax and disposal benefits. Use 21% as a prudential normalized assumption above recent realized rates, not a statutory determination. Stress ±3 points for mix and incentive risk. Tax on EBIT = EBIT × normalized rate. NOPAT = EBIT − operating tax, the after-tax operating earnings before financing. No interest deduction enters FCFF.
6. **Reinvestment.** Gross capex = sales × investment ratio. D&A = sales × noncash expense ratio. FY25 ratios are 4.12% and 4.30% respectively. The base ratio for capex is near recent levels. Modest D&A decline allows acquired amortization to run off. Downside needs greater replacement spending and upside benefits from utilization. The model approximates total investment intensity rather than forecasting asset vintages. Operating leases remain operating expenses. Do not add the ROU reduction or subtract the $194.457m operating lease liability again.
7. **Working capital.** Incremental WC = annual change in gross revenue × assumed incremental WC ratio × period exposure. The FY25 trade and unbilled balance less payables and current contract liabilities was (129.714 + 108.057 − 29.224 − 15.824) / 1,314.942 = 14.66% of revenue (W25 balance sheet). This partial stock ratio anchors the 15% stress. Base assumes somewhat better collection and supplier funding, bull assumes further improvement. It is an incremental requirement, distinct from the cash-flow-statement subtotal. A negative revenue change releases cash.
8. **FCFF** = NOPAT + D&A − gross capex − incremental WC. This cash is available to both lenders and owners after reinvestment. Discount factor = (1 + WACC)^(−years). PV = FCFF × discount factor. Explicit value = sum of those present values.

### Base forecast

|USD m|FY26 remainder|FY27|FY28|FY29|FY30|FY31|
|---|---:|---:|---:|---:|---:|---:|
|Revenue for period|1,044.18|1,496.34|1,568.69|1,644.65|1,724.41|1,808.16|
|EBIT|135.74|197.52|210.20|223.67|237.97|253.14|
|NOPAT|107.24|156.04|166.06|176.70|188.00|199.98|
|D&A|41.77|59.85|62.75|65.79|68.98|72.33|
|Capex|43.86|62.85|65.88|69.08|72.43|75.94|
|Increase in WC|9.88|8.27|8.68|9.12|9.57|10.05|
|FCFF|95.27|144.78|154.24|164.30|174.98|186.32|
|PV of FCFF|89.76|125.73|123.44|121.19|118.97|116.77|

### Discount rate

- T03 is the July 3 US Treasury 10-year par yield of 4.35%, the last US session before announcement. E17 is Damodaran's 4.33% implied US ERP at the start of 2025, published January 17. This is a dated pre-deal benchmark rather than a verified July ERP. No separate size or country premium is assumed. A one-point higher ERP cuts base value to $46.01. This is a material limitation for a globally delivered business.
- B25 gives cash-corrected unlevered US industry betas of 0.92 for 152 business and consumer service firms and 1.09 for 63 computer service firms. Use 70% and 30% as judgmental weights for process services and technology exposure. These are not reported segment weights. Asset beta = 0.971. The use of industry betas limits single-stock noise but retains industry composition risk.
- W25's award schedule implies approximately $61.49 per share = $62.966m aggregate intrinsic value / 1.024002m zero-price service awards. With 43.596722m economic shares and $243.468m gross debt this indicates roughly 8.33% debt / capital in March. Round to an 8% long-run target. It is a leverage proxy, not a July share quote. Equity weight = 1 − debt weight. Debt / equity = 8 / 92. Gross borrowing carrying value approximates market value.
- Equity beta = asset beta × [1 + (1 − tax) × D/E] = 1.0377, assuming negligible debt beta. CAPM return = risk-free yield + equity beta × ERP = 8.84%. This compensates owners for market exposure.
- W25 Note 13 shows floating borrowing spreads including 115 and 125 bp. Choose 125 bp over the long Treasury yield for a through-cycle synthetic dollar borrowing rate of 5.60%. It is not a spot SOFR coupon. After-tax cost = 5.60% × (1 − 21%) = 4.424%, assuming deductible interest. WACC = E/V × CAPM + D/V × after-tax borrowing rate = 8.4897%. Only the tax shield changes among cases. Lower bull tax mechanically raises WACC slightly.

### Terminal value and equity

**Perpetuity.** Steady reinvestment fraction = g / incremental ROIC. At 2.5% and 15%, 16.67% of next year's NOPAT must be retained. FY32 cash = FY31 NOPAT × (1 + g) × (1 − g / ROIC). This resets reinvestment at maturity and avoids assuming perpetual growth without investment. The assumed mature ROIC is a scenario input, not a measured history. The base assumes continuing competitive advantages and reinvestment above explicit-year levels. A sudden change in reinvestment at maturity is a model risk. Terminal EV = FY32 cash / (WACC − g). Discount it once from March 2031. Terminal share = PV terminal / EV.

**Exit.** Terminal EV = (FY31 EBIT + FY31 D&A) × trailing EV/EBITDA. M25 positive-EBITDA sector ratios of 16.75× and 14.29× imply a weighted 16.02× reference. The base 10× applies a judgmental 37.6% discount for maturity, narrower business exposure and sector composition. The 8–12× band is analyst stress, not observed WNS trading multiples. Base perpetuity implies 8.76×. The methods are alternatives.

**Bridge.** EV = PV of explicit cash + PV of terminal cash = $695.85m + $1,787.32m. Add March cash less a 3% FY25 revenue reserve ($67.45m available), plus $156.913m current investments. Exclude client money and noncurrent investments. Subtract debt of $83.680m + $159.788m and $0.482m contingent consideration. Assume current investments are realizable at book value. Excluding them reduces price to $49.94. Minimum cash approximates eleven days of sales. Increasing it to 5% reduces price to $52.73. Net cash retained before July 7 = (full FY26 FCFF − debt × after-tax debt cost) × 98/365 = $32.08m. Assume no distributions, issuance, buybacks or incremental M&A through the valuation date. Debt repayment from cash alone is net-debt neutral. No pre-July cash enters the prospective DCF. This is a modeled bridge, not an observed July balance sheet.

**Share count.** March issued 46.396722m less 2.800000m treasury = 43.596722m. Add 3.234687m gross equity-plan rights = 46.831409m. Equity / these shares gives $53.29. The equity compensation table includes vested and unvested rights. Full settlement is conservative, with no exercise proceeds assumed for zero-price units. The narrower outstanding-awards narrative says 3.190697m. Its 43,990 difference is unresolved. Do not add both. W25 Note 18 describes 46.396722m as excluding treasury, in tension with the statement of equity and issued share count. Taking the May 5 cover count of 46.416689m literally and adding the same rights gives $50.26. FY25 weighted diluted shares of 45.891262m measure period EPS. FY26 guidance of 44.9m adjusted diluted shares implies $55.58. Neither is a verified July fully diluted count. Use this range when interpreting any premium. No later proxy or closing counts enter the model.

### Reverse DCF and grids

Offer equity = $76.50 × modeled shares. Offer EV = offer equity − net equity adjustments. The modeled equity gap = offer EV − standalone EV. Python uses Brent's method to solve price(driver) − 76.50 = 0. Excel independently halves a bracket 40 times, retaining the side that contains the target under monotonicity. Growth runs from −10% to 40% and terminal margin from 1% to 50%. A failed price check displays NO ROOT. Growth changes only post-guidance sales ex repairs. Margin changes the slope from 13% to the FY31 target. Hold the other base drivers fixed, including WACC and terminal growth.

The solutions are 14.81% annual net sales growth or 20.98% FY31 EBIT margin. Each reprices the offer alone. Neither is a prediction. The first exceeds the historical 9.86% CAGR. The second implies about 7.6 percentage points of improvement from FY25. The base offer premium to standalone value = offer / base price − 1 = 43.55%. This differs from an unaffected market-price premium.

The financial grid varies WACC by ±2 points and g by ±1 point around base. The operating grid varies final margin and annual net growth by ±4 points each. Each point recomputes discounted cash flows and reinvestment. The waterfall shows additions and deductions in USD millions. The football field displays minima and maxima in dollars per share. These intervals carry no probabilities.

## Controls and reproducibility

From the repository root in PowerShell run the following. The Excel step must follow regeneration because XlsxWriter leaves placeholder caches until recalculation. It uses installed Windows Excel, checks a missing input, a terminal growth breach and a higher risk-free rate, restores the original inputs, saves and exports both charts.

```powershell
.\.venv\Scripts\python.exe -m src.valuation
.\src\verify_valuation.ps1
.\.venv\Scripts\python.exe -m pytest -q
```

Reject g ≥ WACC or g ≥ ROIC, negative terminal growth in this specification, nonpositive exit multiples, invalid leverage, unsupported operating rates and nonfinite inputs. Excel displays INVALID or #N/A for key invalid cases. Stop interpretation on errors. The operating and WACC sensitivities are domain stress tests, not statistical distributions. Tests compare three forecast schedules, two inverse roots, 50 grid prices and independent recursive discounting. An initial test incorrectly read the repair row as annual sales. Correcting the test mapping resolved that failure without modifying valuation outputs.

## Model review questions

1. Why does growth require reinvestment in the terminal year?
2. How would you distinguish the market premium from the standalone valuation gap?
3. Why use an industry operating beta and then reintroduce WNS leverage?
4. Why are the EPS denominator and the point-in-time dilution estimate different?
5. Which combination of growth and margin could make the offer defensible without synergies?

Defend the guidance haircut, the margin path, the March stub, the average cost of capital, the unobserved cash roll, the treatment of equity awards and the sustainability of excess returns. The independent work ends at standalone value.
