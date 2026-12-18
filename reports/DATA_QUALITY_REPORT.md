# Data quality

Checked 80 frozen file identities including archived versions of corrected code. 671 historical records, 661 populated and 10 explicitly missing.

|Company|Metric|Missing observations|
|---|---|---:|
|Capgemini|DA|5|
|Capgemini|EBITDA|5|

Capgemini D&A and EBITDA gaps reflect the lack of an isolated depreciation measure in the selected series. D&A including impairments is a separate proxy. No missing values were set to zero.

WNS amounts are USD thousands, repair-net sales USD millions and Capgemini amounts EUR millions. Ratios have no currency. The March 2023 IFRS cash flow closing balance of 127,898 differs from the US GAAP comparative of 137,309 in W25. The latter is the opening balance for March 2024. This basis change is 9,411 USD thousands.

The [supplementary schedule](../validation/equity_movements.csv) reconciles retained balances on each reported basis. Its source IDs join to [documents](../data/original/documents.csv). Capgemini 2022 includes a EUR 2m reduction for first application of the IFRIC SaaS decision. The WNS March 2023 US GAAP comparative is separate from the historical IFRS observation.

The source register and publication dates support cutoff checks. They do not authenticate every source or prove the absence of hindsight in subjective assumptions. Original filing archive limitations remain in [the audit](../audit/REPORT.md). See individual test results for executed checks.

## Independent source review · 17 December 2026

[Financial source register](../reports/Financial_Source_Register.xlsx) · [All records](../reports/VERIFIED_FINANCIAL_DATA.csv) · [Open issues](../reports/UNRESOLVED_DATA_ISSUES.md)

No historical numerical transcription error was established in the tested inputs. The analysis below distinguishes republished amounts, independently rebuilt quantities and values that remain unavailable. This is a source review for educational research. There is no independent audit opinion on the issuers.

|Scope|Review work|Result|
|---|---|---:|
|Capgemini FY2020–24|Separate label and year-column extraction from five annual reports|220 matched|
|WNS FY2021–25|SEC statement, non-GAAP and dividend disclosures|233 matched|
|Historical calculations|Re-apply documented rules to the re-extracted figures|208 reconciled|
|Historical gaps|Capgemini D&A and EBITDA|10 unresolved|
|Changes in equity|Ten historical periods plus WNS comparative under US GAAP|11 reconciled|
|Peers|Six companies, 12 SEC documents, annual and interim statements|142 matched|
|Prices|Eight tickers, two unadjusted sessions|16 vendor replays|
|Precedents|Seven transactions, multiple definitions kept separate|13 matched, 2 computed|
|Standalone inputs|Market observations, share claims and issuer outlook|20 matched, 4 contextual|
|Transaction|Announcement, agreement, FX, buyer and target notes|31 matched, 12 computed|
|Capgemini net debt|Reconstruct issuer measure including derivatives|5 reconciled|\n|Later publications|Quarantined actuals, accounting estimates, operating indicators and 19 forecasts|101 matched|

The workbook has 1,028 rows. Of these, 760 are direct comparisons and 238 are arithmetic checks. Another 16 are replays of archived vendor prices. The remaining 14 are either unresolved or context only. Rows may share the same underlying disclosure. A match to a forecast verifies the guidance text only. The difference is project value minus the original amount converted by the stated factor or minus a separately computed benchmark. Blank differences mean there was no two-sided comparison.

### Source trail and limits

Capgemini values use original consolidated statements and notes from [2020](https://investors.capgemini.com/en/file/16754?download=1), [2021](https://investors.capgemini.com/en/file/22708?download=1), [2022](https://investors.capgemini.com/en/file/24133?download=1), [2023](https://investors.capgemini.com/en/file/26225?download=1) and [2024](https://investors.capgemini.com/en/file/28667?download=1). Page numbers in the register are one-based PDF file pages. The independent parser selected the latest year by matching row labels, distinguished amount from common-size percentages and excluded the net-of-disposals capex row. FY2024 gross spending was €315m and net spending €310m. The project uses gross spending.

WNS FY2021 balance sheet and net sales use [FY2021 Form 20-F](https://www.sec.gov/Archives/edgar/data/1356570/000119312521161742/d287375d20f.htm). The [FY2023 Form 20-F](https://www.sec.gov/Archives/edgar/data/1356570/000119312523146121/d443901d20f.htm) provides the three IFRS flow years and FY2022–23 balances. The [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm) provides FY2024–25 US GAAP and comparative figures. Selected reported amounts and signs were read from the statements by row and year, including dashes in numeric columns. Dividend zeroes reflect the explicit issuer statement. Local SEC extracts retain numerical observations. The internal web line references in verification are extraction aids. Use the document sections in the register for citation.

### Ten material distinctions

1. **FX.** The [ECB fixing](https://eur-lex.europa.eu/eli/C/2025/3613/oj/eng/pdf) of 1.1767 USD per EUR is dated July 4 and the journal was published July 7. The register distinguishes these dates. USD 243.468m / 1.1767 = EUR 206.907m. The [Federal Reserve DGS10 series](https://fred.stlouisfed.org/data/DGS10) confirms 4.35% on July 3. FX is a static model assumption after the fixing.
2. **Fiscal year.** Compare March WNS and December Capgemini separately. Calendar forecasts interpolate 25% of the March year ending in the same calendar year and 75% of the next. This assumes no seasonality. Stock balances are point observations. FY2023 IFRS EBIT of USD 167.323m and later US GAAP comparative EBIT of USD 156.142m are different accounting bases.
3. **Revenue.** WNS FY2025 statutory revenue of USD 1,314.942m and non-GAAP net sales of USD 1,265.5m imply a USD 49.442m repair bridge, subject to rounding. The [FY2026 outlook](https://www.sec.gov/Archives/edgar/data/1356570/000119312525092158/d946724dex991.htm) is repair-net. The model adds the bridge once.
4. **EBITDA.** WNS EBIT 175.439 plus D&A 56.592 gives USD 232.031m calculated EBITDA. Capgemini operating profit 2,356 plus combined D&A and impairments 683 gives a EUR 3,039m proxy. The latter charge ties to 187 + 199 + 297 in FY24 notes 13–15. Adjusted transaction multiples can exclude further items.
5. **EPS.** Capgemini FY24 basic €9.82, diluted €9.47 and normalized €12.23 use different numerators or denominators. Attributable income €1,671m plus €412m after-tax adjustments gives €2,083m normalized income. WNS FY25 GAAP diluted EPS of $3.71 differs from adjusted diluted EPS of $4.55. Management's 4% and 7% accretion targets are normalized forecasts.
6. **Equity and EV.** The [June 30 capitalization in §3.2(a)](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718dex21.htm) gives 42.893906m ordinary plus 1.160368m vested plus 1.973649m maximum unvested claims. At $76.50 this yields USD 3,281.384m ordinary equity or USD 3,521.136m maximum claims. Deducting USD 20.347m net cash gives USD 3,500.789m gross-rights EV. The [announcement](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/) headline is approximately USD 3.3bn excluding net financial debt. Footnote 8 includes RSU consideration in the USD 0.4bn funding estimate.
7. **Debt.** WNS borrowings 15 + 68.680 + 159.788 = USD 243.468m. Deduct cash 106.902 and investments 156.913 to obtain negative USD 20.347m. Cash-flow closing cash of 114.047 includes restricted cash. The DCF separately reserves operating liquidity. Capgemini FY24 financial debt 5,144 less cash 2,789 and management assets 268 gives EUR 2,087m before derivatives. The EUR 20m derivative liability gives issuer net debt of EUR 2,107m. Note 22, PDF 419, shows overdrafts of EUR 2m already included in balance sheet short-term debt. The alternative cash-flow presentation nets overdrafts against cash and reduces borrowings by the same amount. The modeled net debt ratio excludes derivatives. Adding an assumed future derivative liability without evidence would change the forecast.
8. **Leases.** WNS 28.139 + 166.318 = USD 194.457m and Capgemini 262 + 671 = EUR 933m. Standalone WNS operating costs retain rent. The merger reclassifies rent using the right-of-use charge proxy. Lease balances remain separate from refinanced borrowings.
9. **Shares.** Weighted WNS FY25 basic 43,956,070 and diluted 45,891,262 are EPS denominators. DCF uses 46,396,722 issued less 2,800,000 treasury plus 3,234,687 plan rights. The separate narrative count of 3,190,697 RSUs is not additive. June contractual claims govern the deal layer.
10. **Vintage.** [Later records](../reports/../data/post/verified_review.csv) are isolated. [FY25 accounts, Note 2B](https://investors.capgemini.com/en/file/30106?download=1) show €2,874m consideration, €70m provisional net assets and €2,804m goodwill. [June 2026, Note 10](https://investors.capgemini.com/en/file/30861/?download=1) revises net assets to €458m and goodwill to €2,416m. €29m is estimated total post-combination service cost including the €6m recognized in 2025. The €13.3bn opportunity pipeline is a commercial indicator. Neither establishes realized synergies.

### Model impact and evidence preservation

No historical numeric correction or recalibration was warranted. The review corrects the FX publication-date presentation, distinguishes the award estimate from realized charges and labels pipeline activity separately. It preserves the original evidence, freeze and outputs. The analytical CSV and workbook are review exports only. Monetary factors apply to scale and expense sign conventions. Source identifiers join to the original and post registers. Percentages are in percentage points unless the model unit is rate. A percentage-point input has a 0.01 conversion factor when the model uses a decimal.

Independent here means separate source extraction and arithmetic. Peer rows were located using project magnitudes and reviewed against the line, column and sign. Formula checks reuse documented definitions. Neither a second human review nor independent exchange-level verification of the archived quote feed has occurred.

Run 20261218T031756Z UTC.
