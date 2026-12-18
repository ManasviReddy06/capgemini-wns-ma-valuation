# Verified starting bibliography

Links and coverage checked December 14, 2026. Availability is determined by publication date. This register establishes provenance candidates only. Local archive, hashes and line-level extraction remain pending.

|ID|Published|Primary evidence and locator|Allowed use|
|---|---|---|---|
|C24|2025-02-18|[Capgemini FY 2024 results](https://investors.capgemini.com/en/publication/fy-2024-results/), full-year highlights and alternative performance measures|Standalone cross-check, obtain audited notes separately|
|W25|2025-05-13|[WNS FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm), Items 7 and 8, basis of preparation. [EDGAR filing date](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/0001193125-25-118506-index.htm)|Standalone US GAAP, repair payment reconciliation|
|A07|2025-07-07|[Joint announcement](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/), transaction terms and normalised EPS paragraphs|Deal terms and management claims only|
|P17|2025-10-17|[Completion release](https://www.capgemini.com/wp-content/uploads/2025/10/Capgemini_-_2025-10-17_-_Capgemini_completes_the_acquisition_of_WNS.pdf), opening paragraph|Post only, actual closing event|

The [investor event hub](https://investors.capgemini.com/en/event/capgemini-to-acquire-wns/) mixes vintages. Verify each linked document independently. Do not import the whole page as announcement evidence.

## Phase 2 • Annual financial history

The [machine-readable bibliography](data/original/documents.csv) lists nine documents, publication dates and exact links. The [register](outputs/source_register.csv) adds the fiscal date, accounting standard, metric, definition, scale, locator, lineage and verification status. [Manifest](data/manifest.csv) distinguishes original PDFs from numeric extracts.

WNS EDGAR filing indexes confirm dates for [FY2021](https://www.sec.gov/Archives/edgar/data/1356570/000119312521161742/0001193125-21-161742-index.htm), [FY2023](https://www.sec.gov/Archives/edgar/data/1356570/000119312523146121/0001193125-23-146121-index.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/1356570/000119312524135966/0001193125-24-135966-index.htm) and FY2025 above. W23 supplies FY2022 comparatives. W24 provides IFRS overlap. W25 includes US GAAP comparatives.

Capgemini issuer publication pages for [2020](https://investors.capgemini.com/en/publication/2020-universal-registration-document/), [2021](https://investors.capgemini.com/en/publication/2021-universal-registration-document/), [2022](https://investors.capgemini.com/en/publication/2022-universal-registration-document/), [2023](https://investors.capgemini.com/en/publication/2023-universal-registration-document/) and [2024](https://investors.capgemini.com/en/publication/2024-universal-registration-document/) link to the archived English reports. PDF page numbers count from the file cover.

## Phase 3 • Standalone valuation

The [dated valuation register](data/original/valuation_sources.csv) and [input ledger](data/original/valuation_inputs.csv) map the rates, management outlook, share claims and investment balances. The sole transaction benchmark is A07. No later information enters the valuation.

- [WNS FY2026 outlook](https://www.sec.gov/Archives/edgar/data/1356570/000119312525092158/d946724dex991.htm) and [ISG April industry evidence](https://ir.isg-one.com/news-market-information/press-releases/news-details/2025/Global-IT-and-Business-Services-Market-Remained-Resilient-in-Q1-Despite-Heightened-Economic-Uncertainty-ISG-Index/default.aspx).
- [July Treasury curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202507&type=daily_treasury_yield_curve), [January implied ERP](https://aswathdamodaran.blogspot.com/2025/01/data-update-2-for-2025-party-continued.html) and [NYU industry archive](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/dataarchived.html). Use January 2025 links whose filenames end in 24. Local NYU files reside under data/raw.
- W25 share capital, share-based compensation, equity compensation plans and Note 13. March award service units of 1,024,002 have aggregate intrinsic value USD 62,966 thousand. Unbilled revenue USD 108,057 thousand, accounts payable 29,224 and current contract liabilities 15,824 are from the March consolidated balance sheet.

## Phase 4 • Relative valuation

The [Phase 4 source register](data/original/relative/sources.csv) contains 20 dated filing and announcement links, including EDGAR indexes. The [quote register](data/original/relative/prices.csv) records exact Yahoo Finance historical queries and SHA-256 hashes. The archived JSONs are kept locally. The deal price is A07 above. Source IDs in flows, balances and transaction matrices resolve through these registers. See [basis and adjustments](docs/relative.md).

## Phase 5 | Announcement evidence

[Transaction source register](data/original/merger_evidence.csv) records the evidence for the [merger model](docs/merger.md). The June 30 contractual capitalization governs deal claims. Phase 3 retains its original share basis. The review explains rounding and unresolved scope differences.

## Phase 6 | Risk inputs

Reuse [WNS FY21–25 history and native locators](outputs/source_register.csv), [standalone inputs](data/original/valuation_inputs.csv), [deal evidence](data/original/merger_evidence.csv) and the [July 7, 2025 announcement, value creation section](https://www.capgemini.com/gb-en/news/press-releases/capgemini-to-acquire-wns-to-create-a-global-leader-in-agentic-ai-powered-intelligent-operations/). Probability laws are original research assumptions documented in [Phase 6](docs/risk.md).

## Phase 7 | Platform lineage

No new historical claims. The application reads [Phase 2 evidence](outputs/source_register.csv), [DCF inputs](data/original/valuation_inputs.csv), [peer matrix](outputs/relative/trading.csv), [transaction evidence](data/original/merger_evidence.csv), [risk baseline](outputs/risk/summary.csv) and [Excel validation](outputs/risk/base_check.csv). [Later evidence](data/post/facts.csv) is display-only. Full conventions are in the [platform guide](docs/platform.md).

## Phase 8 | Quarantined subsequent disclosures

[19 primary documents with dates, links and locators](data/post/sources.csv) and [annotated bibliography](docs/retrospective.md#primary-disclosure-bibliography). The [publication archive](https://investors.capgemini.com/all-publications/) distinguishes the February 13 and July 30 earnings releases from the February 20 and August 3 financial statements. Post evidence remains separate from the [frozen file manifest](data/post/freeze.json).

## Phase 9 | Literature and release

See research pages 27–28 for linked references and the [release checks](docs/publication.md). Framework sources include [Damodaran on synergy](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/synergy.pdf), [Moeller, Schlingemann and Stulz on acquirer returns](https://www.nber.org/papers/w10200), [relative pricing principles](https://pages.stern.nyu.edu/~adamodar/pdfiles/country/valueversuspriceShort.pdf) and [cross-border transactions](https://www.nber.org/papers/w30597). These publications contribute conceptual framing only.


## Independent review | 15 December 2026

See [audit evidence and primary links](audit/REPORT.md) and [filing token screen](audit/source_screen.csv). [Federal Reserve DGS10](https://fred.stlouisfed.org/data/DGS10) corroborates July 3, 2025 at 4.35%. The [ECB Official Journal](https://eur-lex.europa.eu/eli/C/2025/3613/oj/eng/pdf) printed the July 4 fixing on July 7. Failed SEC HTML downloads are excluded as evidence. No change to the historical input register.

## Validation inputs | 17 December 2026

No new historical estimates. The cash transition check uses W25, [WNS FY25 Form 10-K](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm), consolidated cash flows, 2023 comparative closing cash, and W23, [FY23 Form 20-F](https://www.sec.gov/Archives/edgar/data/1356570/000119312523146121/d443901d20f.htm), consolidated cash flows. Native amounts and dates remain in data/original/wns_extract.csv and documents.csv. See audit/recalculate.py and reports/RECONCILIATION_REPORT.md for the independent calculations.

The supplementary validation/equity_movements.csv uses W23 and W25 statements of changes in equity and CG20 through CG24 consolidated changes in equity at PDF pages 222, 243, 269, 283 and 385 respectively. Source IDs link to data/original/documents.csv for publication dates and URLs. USD thousands and EUR millions remain separate. Direct equity includes opening accounting policy adjustments. WNS 2024 owner movements combine the 93,005 cancellation debit and 636 reserve credit.

## Financial source review | 17 December 2026

The [review register](reports/Financial_Source_Register.xlsx) and [row-level CSV](reports/VERIFIED_FINANCIAL_DATA.csv) carry document links, dates, locators, scales and source versus model values. SEC observations in verification/wns_review.csv and peer_review.csv are numerical transcriptions from filing tables. The web_line field is a temporary extraction coordinate, not a printed page. Use the document sections in the register. The five issuer net debt tables are at PDF file pages 261, 281, 305, 317 and 419 of CG20 through CG24. Post-announcement review inputs and outputs are in data/post/primary_review.csv and verified_review.csv. No later value feeds the original model.

## Excel reconciliation · 17 December 2026

Internal evidence only. See reports/FORMULA_INVENTORY.csv, controls_before.csv and controls_after.csv in reports, and reports/cross_after.csv. Native Excel rebuilds and audit/recalculate.py do not add post-announcement facts.

## Investment committee stress review · 17 December 2026

No new historical inputs. Stress anchors use A07 through data/original/merger_cases.csv, the original valuation cases and the verified historical register. All additional shocks in reports/stress/inputs.csv are hypothetical.

## Final QA review · 17 December 2026

End-to-end QA uses archived project evidence and release outputs only. No additional external data entered the financial model.

## Independent challenge · 17 December 2026

[Review source map](reports/FINAL_VALIDATION_REPORT.md#source-notes-and-scope) links the material transaction, market and filing anchors checked in this pass. The June 2026 interim allocation is retrospective only.

## Portfolio presentation · 18 December 2026

Presentation edits only. No new financial evidence was introduced.
