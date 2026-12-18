# WNS | Relative valuation as of 7 July 2025

**Conclusion.** The $76.50 offer is supportable at the midpoint of two direct peers, but that midpoint depends on EXL’s much higher rating. Genpact and the broader peer median each imply $52.96 on trailing EBITDA. Both are the same observation. The independent perpetual-growth DCF gives $53.29. I would retain the DCF as the standalone anchor and ask what operating gains could justify paying more. Trading prices alone do not establish a control premium or buyer NPV.

## Research design

The [evidence index](../data/original/relative/sources.csv) maps every source ID to a public document. SEC filing dates come from the linked indexes. The [price register](../data/original/relative/prices.csv) records July 3 and July 2 closes, exact query URLs and hashes of the locally archived responses. These are historical quotes, retrieved retrospectively. The model selects only pre-announcement unadjusted closing prices in USD rounded to cents. No dividend-adjusted prices or later financial results enter the calculations. Historical vendor records can be revised and are not a contemporaneous exchange tape. For the offer benchmark see [Capgemini's announcement](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/).

The screen prioritizes listed process operations, vertical analytics, offshore delivery and recurring enterprise workflows. First compare direct BPM providers, then test a broader group with related delivery models. Exclude take-private situations, loss-making distressed comparables and diversified consulting groups where group economics would overwhelm BPM economics. This is a purposive sample. Its two-company core and five-company expansion are not independent. See [selection matrix](../data/original/relative/screen.csv).

### Peer selection

|Company|Economics and geography|Decision|
|---|---|---|
|WNS|FY25 revenue $1.315bn, growth −0.64%, EBIT margin 13.34%, North America 45%. Repair pass-through is included.|Subject only.|
|Genpact|Q1 about 52% digital operations and 48% Data-Tech-AI. Over 70% North America and over 15% Europe in FY24. Larger than WNS.|Core. Strong process overlap and offshore transformation. Use as a lower-multiple cross-check.|
|EXL|Q1 53% data and AI-led, 47% digital operations and 83% North America. Closest core scale at $1.90bn LTM sales.|Core. Highly relevant analytics and operations mix. Its 14.8% interim growth makes transferring its full multiple aggressive.|
|ibex|About $536m LTM sales, customer support focus, 96% US customer revenue in the March quarter and 15.8% HealthTech.|Expanded. Offshore exposure, smaller scale and narrower mix.|
|Concentrix|Global CX, technology and consumer electronics about 28% of H1 sales. Philippines, US and India are major service delivery locations. Delivery geography differs from customer location.|Expanded. Scale, leverage, Webhelp acquisition amortization and lower margins weaken the match.|
|Cognizant|North America 75% in Q1, common healthcare and finance clients but $20.1bn LTM sales.|Expanded as a technology and offshore delivery comparator. Much larger and more IT-intensive.|
|TTEC|80% Engage and 20% Digital, 69% US and Canada in Q1. LTM EBIT and FCF negative. FY24 includes large impairments.|Diagnostic row only. Retain negative cash yield, mark negative profit multiples NM.|
|Accenture|Q3 FY25 sales $17.73bn, 8% USD growth, 16.8% margin. Americas $8.97bn. Consulting $9.01bn and managed services $8.72bn.|Exclude. A single quarter dwarfs WNS annual revenue. Its consulting mix would dominate the comparison.|
|Infosys|FY25 sales $19.277bn, 4.2% constant-currency growth and 21.1% operating margin. India-led global IT delivery.|Exclude. The listed parent combines technology and consulting with BPM. No separate traded BPM price. Constant-currency growth is not ranked with reported USD growth.|
|TaskUs|Digital CX and outsourcing overlap. The May 9 signed $16.50 take-private agreement changes the economics of a July market quote.|Exclude before ranking. The then-current price would include deal probability.|

## How to audit the numbers

The [flows](../data/original/relative/flows.csv) and [balances](../data/original/relative/balances.csv) preserve statement units and outflow signs. The source suffix 0 identifies a financial year and 1 identifies the following interim report, with its prior-year comparator. All valued peers use US GAAP. Scale each native input by its own multiplier / 1,000,000. No FX translations are required.

1. **Trailing flows** = FY24 + current interim − same interim last year. This removes months already inside FY24. Genpact, EXL, Cognizant and TTEC use three months to March. ibex uses nine months to March following a June year-end. Concentrix uses six months to May following a November year-end, based on the June 26 earnings exhibit. WNS uses March FY25. Interim growth = current interim revenue / comparative interim revenue − 1. This captures momentum over different windows. It is not an LTM growth series. EBIT margin = LTM operating income / LTM sales.
2. **Market equity** = July 3 price × latest period-end shares outstanding. No weighted EPS share counts. Balance sheet shares are proxies for July. Cognizant rounds to millions. Timing, repurchases and equity awards can change equity values between reporting and valuation dates. Prices are keyed by symbol. Do not sort individual Excel input tables in isolation.
3. **EV** = market equity + current and long financial debt + disclosed noncontrolling interest − cash − current financial investments. Exclude operating leases and restricted cash. Use carrying values and separately identified balances. The fixed capital-structure columns intentionally leave non-applicable components blank. Genpact shows nil short investments at March. TTEC includes its line of credit and $17.532m minority interest. No estimates are inserted for embedded obligations. These are simplified market EVs, not fully diligenced deal values.
4. **EBITDA** = operating income + operating depreciation and amortization. Genpact separately reports acquired amortization in cash flows. EXL and Cognizant use income-statement D&A to avoid unrelated cash reconciliation items. Concentrix annual depreciation and amortization come from cash flows. Its interims sum depreciation excluding step-ups, step-ups and intangible amortization once. Acquisition integration costs and stock compensation remain expenses. No goodwill impairment reversal for TTEC.
5. **EV/revenue, EV/EBITDA and EV/EBIT** divide operating value by the matching trailing denominator. These measure the price per dollar of sales, pre-D&A earnings and operating profit. **P/E** = market equity / trailing common earnings. Concentrix uses income allocated to common stockholders, TTEC uses parent income. **FCF yield** = (CFO + signed PP&E purchases) / market equity. Use gross purchases rather than disposals. WNS includes intangible purchases. This levered cash proxy differs from Phase 3 unlevered FCFF and is sensitive to working capital.
6. **Statistics** use equal company weights. Sort the sample and interpolate at zero-based position (N − 1) × percentile. The middle ordered observation is the median for five. At two observations Q1 and Q3 are 25% and 75% along a line, and median equals arithmetic mean. No quartile is a confidence bound. Yield inversion means the highest yield maps to the lowest price.
7. **WNS application.** The matching FY25 denominators in USD millions are 1,314.942 revenue, 232.031 EBITDA, 175.439 EBIT, 170.114 net income and 153.044 FCF. Use statutory gross sales throughout the WNS calculation. Revenue less repairs is $1,265.5m, so pass-through makes EV/sales less useful. Peer service revenue recognition varies. Never compare a repair-net number to a gross revenue multiple without a bridge.
8. **Per-share value** = (EV multiple × corresponding WNS financial measure + 20.347) / 46.831409. The March trading convention adds $106.902m cash and $156.913m current investments and subtracts $243.468m debt. P/E multiplies net income directly, while FCF is divided by yield. Divide both equity results by the same modeled diluted shares, with no second debt adjustment. Peer equity uses basic period-end shares while WNS retains Phase 3 gross rights to reconcile with that valuation. It is a conservative denominator and the original treasury-share ambiguity remains. P/E is particularly sensitive to WNS's nonoperating income and tax benefits.

## Reconciliation to intrinsic value

|Measure|Direct median|Expanded median|Direct USD/share|Expanded USD/share|
|---|---:|---:|---:|---:|
|EV / sales|2.824×|1.790×|79.72|50.70|
|EV / EBITDA|16.194×|10.602×|80.67|52.96|
|EV / EBIT|19.067×|12.633×|71.86|47.76|
|P/E|24.651×|15.356×|89.54|55.78|
|FCF yield|5.408%|5.345%|60.43|61.14|

Genpact and EXL have similar EBIT margins, yet their rates of growth and market multiples differ sharply. Applying each EV/EBITDA individually gives $52.96 and $108.37. WNS's recent top-line decline offers limited evidence for treating it as a high-growth EXL equivalent. The July 2 sensitivity gives $79.44 for the direct midpoint and $51.98 for the expanded median. This one-session change is much smaller than peer-selection uncertainty. It is not a formal rumor or event study.

The Phase 3 enterprise value of $2,483.17m equals 10.702× FY25 EBITDA. Its $12.494m July bridge includes a cash reserve, contingent liability and estimated retained cash. Using the trading bridge instead would add $0.168 per share to any EV-based DCF result. The expanded multiple is about 0.10× lower and the bridge partly offsets this difference. The net result is $52.96 versus $53.29. Phase 3's exit-multiple present value is $58.68. The 10× exit multiple capitalizes FY31 earnings, whereas 10.60× here capitalizes trailing FY25 earnings. Do not compare the two multiples as if the denominators were dated alike.

On the modeled share count, $76.50 implies 15.35× trailing EBITDA, 20.30× EBIT, 21.06× earnings and a 4.27% FCF yield. The offer falls inside the core EV/EBITDA interval but above its FCF-yield price interval. The broader median, cash yield and DCF warrant greater weight than a two-name midpoint. No arbitrary weighted average or probability is assigned.

## Control transactions

Five announcements fall inside July 2020–July 2025. Two older deals are labeled separately. Only verified ratios or disclosed numerator/denominator pairs are used. Dashes mean no comparable observation in the selected source. Source IDs match the [document register](../data/original/relative/sources.csv).

|Target and buyer|Date|EV / sales|EV / EBITDA|Definition and use|
|---|---|---:|---:|---|
|Health Advocate / Teleperformance|Oct 2020|—|13.5×|JPM, post-IFRS 16 and estimated FY20 revenue/margin. Separate diagnostic.|
|Sykes / Sitel|Jun 2021|1.2×|10.3×|R1 supplies $2,157m EV and trailing sales multiple. JPM excludes share compensation expense. R1 separately quotes 10.0× adjusted. Do not average or count twice.|
|OneLink / Webhelp|Jul 2021|—|14.8×|JPM trailing adjusted EBITDA for a CX platform. Adjustment detail limited.|
|Webhelp / Concentrix|Mar 2023|1.6×|9.6×|WH estimated $4,800m including net debt divided by 2023E $3,000m sales and $500m adjusted EBITDA. Issuer used $1.08 per euro and a $120 Concentrix stock price.|
|Majorel / Teleperformance|Apr 2023|—|8.3×|TP offer comparison against 2023 consensus EBITDA. Distinct lease basis.|
|Intelenet / Teleperformance|Jun 2018|2.2×|12.0×|R1. Strong offshore BPM relevance, outside five years.|
|Convergys / SYNNEX|Jun 2018|1.0×|7.9×|R1. Older CX context. JPM quotes 7.2× before SBC expense. Excluded from current summaries.|

R1 is a historical advisor exhibit, page 22. Its displayed adjacent operating statistics are forward figures. Use the printed LTM multiples instead of reverse-engineering them from those operating statistics. JPM is the June 2023 preliminary proxy for the Webhelp transaction. Older evidence is intentionally separated. Multiples are dimensionless. No FX rate is applied to WNS figures.

The two trailing adjusted multiples have a 12.55× midpoint. Applied mechanically to WNS's unadjusted FY25 EBITDA they imply $51.47–73.76 per share. WNS FY25 stock-based compensation was $37.542m. Adding it back to narrow the Sykes mismatch gives (10.3 × 269.573 + 20.347) / 46.831409 = $59.72 instead of $51.47. Other adjustments may remain. Do not apply this add-back to peers without evidence of their conventions.

The two forecast multiples center at 8.95×. Use full-year FY26 base revenue $1,427.442m and EBITDA $242.665m, not the remaining stub. Both cases use FY25 March net cash for consistency. The $43.44–50.18 result is indicative because the deal EBITDA definitions differ and forecast horizons are imperfectly aligned. Webhelp's 1.6× sales gives $49.20. Sykes's 1.2× trailing sales gives $34.13. A one-deal sales observation supplies no dispersion. Reported adjusted versus statutory earnings, differences in leases, business mix and market conditions preclude a single pooled control multiple. No additional control premium or synergy is added.

## Controls, rebuild and review

Run from the repository root in PowerShell. Workbook caches require native Excel recalculation after the Python build. The publication graphic reads the generated CSVs.

```powershell
.\.venv\Scripts\python.exe -m src.relative
.\src\verify_relative.ps1
.\.venv\Scripts\python.exe -m src.relative_chart
.\.venv\Scripts\python.exe -m pytest -q
```

The suite passed 44 tests, including ten Phase 4 tests. It checks evidence dates, quote hashes where archived, trailing totals, membership, missing multiples, quartiles, inverse yields, deal math, native Excel against Python, and the 14 chart intervals. Excel was repriced with a temporary $1 increase in Genpact then restored. These controls do not independently verify each third-party price or resolve the share disclosure ambiguity. Financial extractions are curated from the linked filings. The SEC source documents were read online. No second human transcription has been performed.

## Model review questions

1. How can nearly equal EBIT margins coexist with a twofold difference in EBITDA multiples?
2. Why might adding more peers reduce the quality of a comparable set?
3. Why do you add net cash to enterprise value but leave it out of a P/E valuation?
4. Why can the same Sykes acquisition have two defensible published multiples?
5. How would you reconcile the trailing multiple on the DCF with the FY31 exit multiple?

Be prepared to defend the peer boundary, the unadjusted price date, the mixed interim periods, gross versus net revenue, preferred multiple, dilution proxy, and the separate treatment of historical control deals. The question of value creation remains open pending explicit buyer economics.

