# Phase 2 • Historical data quality

**Decision • suitable for historical analysis with disclosed limits.** The sample contains five consolidated annual periods per company available before 7 July 2025. It does not establish a bid valuation. Read the source register alongside the wide tables.

## Coverage and provenance

|Evidence|Scope|
|---|---|
|WNS|March 2021–25. USD thousands except EPS in USD and adjusted revenue in USD millions. FY2021 balance sheet from W21. FY2021–23 flows and FY2022–23 balances from W23. FY2024–25 US GAAP comparatives and current year from W25. W24 provides independent IFRS comparisons.|
|Capgemini|December 2020–24. EUR millions except EPS in EUR. Each year's Universal Registration Document supplies consolidated statements and notes. Dates use English publication metadata.|
|Register|671 records comprising 443 statement or note extractions, 10 supplementary issuer disclosures, 208 calculations and 10 explicitly missing results. Blue workbook inputs include supplementary disclosures.|
|Verification|Statement extraction means read from an audited statement or note. It does not imply a separate audit of this database. Adjusted revenue and dividend policy are issuer disclosures outside the audited statements. Calculations carry formulas and parent IDs.|

No FX translation, calendar interpolation or estimated values. A March year includes nine months of the preceding calendar year. For calendar alignment use the March year plus the current April–December period less the preceding April–December period. Obtain actual December balances separately. No year-on-year ratio is calculated for the first observation.

## What reconciles

- **40 of 40 residuals equal zero** in checks.csv. Both companies reconcile assets to liabilities plus total equity and opening cash plus operating, investing, financing and FX movements to closing cash. WNS also reconciles gross profit and pre-tax income less tax. Capgemini reconciles EBIT from functional expenses and CFO from pre-tax operating cash, cash tax and working capital.
- Fifty separately transcribed key totals matched. All 17 same-basis WNS comparative observations agreed. No second human reviewer has signed off on the remaining cells.
- WNS's FY2024 and FY2025 cash flow closing amounts include USD 6,853 thousand and USD 7,145 thousand of client cash respectively (W25 balance sheet and cash flow footnote). Do not treat these balances as excess cash. Capgemini subtracts overdrafts of EUR 8, 10, 7, 19 and 2 million in chronological order (CG20–24 PDF pages 261, 281, 305, 317 and 419). Use balance-sheet cash with gross debt to avoid counting overdrafts twice.
- All 308 Excel formulas, including 100 overview links, were recalculated in desktop Excel. Results matched Python-backed workbook values under the test tolerances. A read-only trial blanked WNS revenue and then increased it by one native unit. The overview flagged the blank and refreshed the changed input. The trial closed without saving.
- The final offline suite passed 20 tests. See tests/test_history.py and tests/test_intake.py. The CSV encoding issue caught during development was corrected at export.

## Comparability risks and treatment

**WNS reporting transition.** The main series uses internally matched full statements for each year. The FY2024 column uses the comparative in the FY2025 10-K. The original FY2024 20-F is IFRS. For FY2024 both show USD 1,323,365 thousand of revenue. IFRS operating profit was 153,264 versus 140,920 under US GAAP, while CFO was 229,237 versus 200,828. The USD 28,409 thousand CFO difference is a reporting-basis difference for the same period. Do not read it as operating deterioration. The overlap file computes alternate minus primary in USD thousands. FY2023 has the opposite primary basis. Use the same standard on both sides when attributing growth.

**Leases and interest.** IFRS lease principal appears in financing and depreciation includes right-of-use charges. WNS US GAAP operating lease payments affect operations and the right-of-use reduction is separate from D&A. WNS IFRS interest comes from the cash flow reconciliation, excluding separately shown debt issue cost amortization. Capgemini presents borrowing interest as net through 2023, with lease interest separate. Cash interest is financing at Capgemini. Normalize lease costs and interest classification before cross-company cash conversion or leverage analysis.

**Operating definitions.** Gross margin uses reported revenue. WNS revenue less repair payments is rounded and kept separate. WNS operating expense is gross profit less operating income. Capgemini's published operating expense includes service costs and excludes other operating items. NETOPEX provides a below-gross-profit equivalent. Use statutory operating profit for EBIT. Capgemini's operating margin amount is an alternative measure. NI is consolidated profit and OWN is the parent share. EPS uses issuer figures.

**Capital and cash.** WNS ST uses disclosed current maturities and any separately stated short borrowing line. Long debt excludes current maturities. Leases are tracked separately. WNS WC sums five cash-flow movements, excluding separate tax and lease lines. Capgemini WC is the reported subtotal. Positive WC releases cash. FCF equals CFO plus signed gross capex. It differs from Capgemini organic FCF and unlevered FCFF. Acquisitions cover net investing cash from combinations, including WNS business transfers, deferred investing payments and working capital settlements. WNS FY2024 positive 972 reflects receipts. Exclude financing contingent consideration and separate Altran securities transactions from this definition. Buybacks use cash paid by WNS and net own-share payments at Capgemini. WNS zero dividends follow explicit issuer statements of no dividends.

## Open limitations

1. Capgemini's combined depreciation, amortization and impairment charges are EUR 649, 672, 719, 700 and 683 million. Each agrees to charges and provisions in the intangible, PPE and lease schedules (PDF pages 248/250/252, 267/269/271, 293/295/297, 305/307/309 and 407/409/411). A clean impairment split was not established. The 2022 intangible schedule even includes a goodwill charge. DA and EBITDA are missing for all five years. PROXY adds the broader line to EBIT and must stay separately labeled. See data/gaps.csv.
2. SEC direct file downloads returned automated-access notices for WNS FY2021, FY2023 and FY2024 Forms 20-F and FY2025 Form 10-K. All four were readable on EDGAR through web access. Local SHA-256 entries cover the shared numeric extract only. No SEC error response is a financial source. WNS FY2022 was covered by audited comparatives in FY2023. A separate FY2022 filing was not needed for the chosen series.
3. Five Capgemini PDFs are archived locally and excluded from Git. The data manifest identifies each source and what was hashed. Refresh the independent review before relying on this dataset for a transaction decision. No interim data, market series, projections or valuation were added.

## Reading the files

Use source_register.csv as the authority for values, signs, dates and units. Statements.csv uses native units and mixed signs as reported. A structural blank in a wide export means no corresponding observation. Check the register and gap log before any aggregation. The formulas in the register refer to same-company, same-period metric IDs unless PRIOR identifies the preceding revenue observation. Source URLs on calculated rows point to the latest-dated parent document. Follow all parent IDs for full lineage.
