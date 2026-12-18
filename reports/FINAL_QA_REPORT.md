# Capgemini–WNS | End-to-end validation report

17 December 2026 · Independent educational project

## Executive summary

Capgemini–WNS   /   A Corporate Finance Case Study

### Reliability assessment

Suitable for academic scenario analysis under the stated assumptions. The tested cash flows, deal arithmetic and core publication figures reconcile. Source completeness and economic forecasts remain qualified. This technical review provides no professional audit certification or assurance opinion.

### Test results

Final run 20261217T124129Z UTC. Total 218    |    Passed 218    |    Failed or error 0    |    Skipped 0. Initial suite 195 passed. Nine regression tests added. Counts refer to one final pytest run. Native recalculations and comparison rows are separate checks.

### Decision implication

At $76.50 the midpoint produces -€330.31m buyer NPV and a $67.95 ceiling. The standalone DCF is $53.29 per diluted proxy claim. Normalized EPS increases 4.74% in 2026 before benefits and 7.69% in 2027 including benefits. The pricing conclusion remains conditional on achievable margins, cash flows and benefit duration.

### Findings in this review

No confirmed critical issue. Three major findings, four moderate and two minor. Seven corrections implemented and two evidence limitations open. Earlier phase corrections remain in audit/REPORT.md and reports/CORRECTION_HISTORY.md. A critical issue compromises the decision or frozen record. Major issues can change an inference, moderate issues affect controls and minor issues affect usability.

### Preservation

The recoverable local checkpoint qa/pre_final_review.zip contains tracked and non-ignored working files before edits. ZIP integrity was checked. Its SHA-256 is f51dd5874855ba47ef6d6865719e1c017e4ad147801a72de81580bb497b7e88f. Ignored raw downloads and environment files were outside the checkpoint. Frozen originals were preserved separately under audit/baseline.

## Evidence and reconciliation

Announcement-date model   /   Cutoff 7 July 2025

### Data quality

The 1,028-row register records 760 matches, 238 recomputations, 16 vendor replays, 10 unresolved entries and four context rows. These are inherited evidence statuses. The check did not independently retrieve each source. WNS March history spans FY21–25 and Capgemini December FY20–24. WNS source amounts in USD thousands are converted to millions where needed. Gross sales and revenue excluding repairs remain separate.

### Accounting and cutoff

The WNS comparative cash difference of USD 9.411m arises across IFRS and US GAAP presentations. Calendar estimates combine 25% of one March year with 75% of the next. USD amounts are divided by USD per EUR. Eighty frozen file entries reconcile through preserved originals and the amendment register. Later disclosures remain under data/post.

### Formula verification

The 18-book Excel run covered 103 worksheets and 10,599 formula cells, including ten embedded chart workbooks and two legacy input books. No native cycle, baseline formula error or external Excel workbook link was flagged. Two additional 11-sheet reports were recalculated. Original archive copies were checked separately for package integrity.

### Numerical reconciliation

9,568 paired observations passed the bound |Excel - Python| <= 1e-7 + 1e-10 × |Python| in native units. The maximum residual was below 1.28e-11. Counts include repeated observations and production exports. The independent challenger recalculates core valuations. Every row is not an independent financial model.

### Range and control exceptions

108 forecast translation flags reflect moving dates, interpolation and fixed driver references. Two ledger formula variants reflect guarded premium calculations. Cash-funded issuance, missing inputs, scenario changes and price and capture roots were tested. Ignore outputs whenever the gate reports REVIEW or FAIL, including intentionally invalid negative discount rates.

## Risk and publication review

Scenario behavior   /   Coverage limits

### Stress tests

28 deterministic cases and 140 annual records were rebuilt. No synergy produces -€991m NPV. The severe contraction gives -€2,368m, 4.66x minimum interest cover and 1.62x peak leverage. Operating upside produces +€407m. Named scenarios carry no probability weights.

### Simulation

Four designs used 100,000 paths each with common random numbers. The central frequency of positive NPV is 12.14%. Mean NPV is -€646m and average loss in the worst 5% is €1,595m. All 100,000 central NPVs matched the original engine within 1e-7. Alternative designs span 5.72% to 19.20% positive NPV. These subjective distributions omit some named shocks.

### Publications and dashboard

Regenerated a 29-page research paper, two-page board memo, one-page portfolio and 18-slide presentation. Reviewed rendered contact sheets. Tests replayed ten editable chart datasets and selected tables. Streamlit AppTest exercised controls, scenarios and exports. No independent hosted browser or device matrix was tested.

### Remaining limitations

END_INVENTORY.csv records file-level checks. Python syntax and targeted behavioral tests do not prove every branch. Document scans do not verify every sentence or citation. Source custody, separate retained earnings and historical borrowing components, alternative peer definitions and exact grant settlement remain limitations. No assumption was changed to obtain a pass.

### Reproduction and interpretation

Use python -m validation.validation_engine --excel from the project root with desktop Excel. See MODEL_VALIDATION_REPORT.md for module counts, RECONCILIATION_REPORT.md for formulas and review questions, and Stress_Testing_Report.pdf for scenario definitions. The end-to-end review is a dated snapshot. Rebuild after any change.

## Correction register   /   1

Finding   /   Evidence   /   Disposition

### 01   MAJOR   /   Standalone workbook could reject a fundable offer

Location    src/merger_excel.py and merger Checks B17  
Root cause    Gross program uses included cash funding in the facility test.  
Financial impact    A hypothetical $85 offer triggered a misleading constraint. Base NPV unaffected.  
Recommendation    Test total issuance, retain gross uses separately.  
Implemented    Linked B17 to Deal B31. Dashboard distinguishes gross uses, issuance headroom and minimum projected cash.  
Verification    Desktop Excel accepted $85 and rejected $125. Five cases matched 3,880 ledger values.

### 02   MAJOR   /   Invalid denominators in phase workbooks

Location    src/valuation_excel.py Inputs B50 and B55:B56, src/merger_excel.py Deal B5 and Checks B21  
Root cause    Protections existed only in the combined publication.  
Financial impact    Zero close or award count could generate unusable premium or debt diagnostics.  
Recommendation    Check denominators before division and flag invalid inputs.  
Implemented    Added guarded formulas and driver checks in the two phase generators.  
Verification    Recalculated both books. Zero close failed as expected. Formula tests and integrated zero-denominator probes passed.

### 03   MODERATE   /   Scenario selector failed in PowerShell

Location    src/verify_merger.ps1, Control B2 assignment  
Root cause    COM coerced a scenario name to a double.  
Financial impact    Standalone scenario replay stopped before checking the ledger.  
Recommendation    Pass an explicit string through Formula.  
Implemented    Changed selector assignment and added high-price and zero-close tests.  
Verification    Initial execution failed. Repaired verifier completed both break-even roots, blank input and all five cases.

## Correction register   /   2

Finding   /   Evidence   /   Disposition

### 04   MODERATE   /   Stress function accepted impossible parameters

Location    src/stress.py calc, entry and repayment ratio  
Root cause    Input domain omitted several bounds and the denominator for principal repayment.  
Financial impact    A negative or zero loan made the repayment fraction misleading or undefined.  
Recommendation    Reject unsupported stresses before reporting ratios.  
Implemented    Added finite economic bounds and required positive funded borrowing.  
Verification    Six invalid cases rejected. Published scenarios and central paths reproduced.

### 05   MODERATE   /   Key figures duplicated in publication prose

Location    src/publication.py and src/pitch.py, decision and risk headings  
Root cause    Manual values could become stale on a future rerun.  
Financial impact    A future headline could diverge from its chart. Current central values agreed.  
Recommendation    Bind recurrent headline values to model output.  
Implemented    Linked principal DCF, price ceiling, shortfall magnitude and probability where repeated. Regenerated Word, slides and PDFs.  
Verification    All four release PDFs show 67.95, 330.31 and 12.14. Native slide series and selected document tables matched. Narrative still needs review on re-underwriting.

### 06   MINOR   /   Misleading scenario column heading

Location    src/merger_excel.py Control B3  
Root cause    Heading suggested selected drivers were displayed in empty column B.  
Financial impact    Could confuse selection with active assumptions. No numerical effect.  
Recommendation    Identify the active column.  
Implemented    Updated header to point to column I.  
Verification    Rebuilt both workbooks. Scenario selector passed native tests.

## Correction register   /   3

Finding   /   Evidence   /   Disposition

### 07   MINOR   /   Relative links resolved from the wrong folder

Location    release/README.md and verification/review.md  
Root cause    Repository-root and generated-report links were reused in nested files.  
Financial impact    Reviewers could not navigate to the evidence or model.  
Recommendation    Resolve paths from each document directory.  
Implemented    Adjusted relative links and refreshed release hashes.  
Verification    Local Markdown target scan repeated. External URL availability is outside this test.

### 08   MAJOR   /   Incomplete local primary-source archive

Location    data/raw, audit/REPORT.md finding 04 and reports/UNRESOLVED_DATA_ISSUES.md  
Root cause    Some SEC download attempts returned denial pages.  
Financial impact    Offline reauthentication of all historical and peer evidence remains incomplete.  
Recommendation    Obtain issuer copies, verify signatures or hashes and repeat independent extraction.  
Implemented    Preserved the reported gap and prior register. No unsupported substitution.  
Verification    OPEN. No new independent SEC archive recovered in this QA pass.

### 09   MODERATE   /   Disclosure and comparability limits

Location    Financial_Source_Register.xlsx History and R_Balance peer claims  
Root cause    Combined charges, limited debt detail and differences in awards and market conventions.  
Financial impact    EBITDA proxies, diluted claims and peer EV may differ from exact economics.  
Recommendation    Retain impairment labels and verify any omitted peer claims before investment use.  
Implemented    Kept ten unavailable values blank. No reclassification of missing amounts as reported zeroes.  
Verification    OPEN. Five DA and five EBITDA fields unavailable. Peer SUM formulas omit blank claims.
