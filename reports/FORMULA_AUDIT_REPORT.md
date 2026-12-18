# Formula audit | Capgemini–WNS

**17 December 2026 · Baseline amounts reconciled. Interactive control defects repaired in the integrated release.**

## Scope and method

[Inventory by sheet](FORMULA_INVENTORY.csv) · [Structural differences](formula_exceptions.csv) · [Changes](CORRECTION_HISTORY.md) · [Numerical testing](RECONCILIATION_REPORT.md)

Desktop Excel opened local copies with macros disabled and external updates suppressed. Full rebuild with iteration disabled covered 103 sheets in 18 source workbooks. Two legacy XLS files were converted on copies. Ten value-only spreadsheets embedded in the pitchbook are chart data. Generated duplicates in qa are evidence copies. The new 11-sheet reconciliation file was separately rebuilt and all 1,091 status cells passed. No native circular-reference alert, formula error (including division by zero), external Excel file link or XML #REF! token appeared in the 18 rebuilt baseline books. Links to websites are distinct from workbook dependencies.

| Workbook | Formula cells after fixes | Principal checks |
|---|---:|---|
| Acquisition | 4,726 | Imported formulas retained, control probes, independent outputs, native case ledger |
| Merger | 895 | Five cases, monthly timing represented by model dates, annual ledger |
| WNS valuation | 3,021 | Stub, forecast, bridge, reverse price and sensitivity |
| Relative valuation | 366 | Trading output comparison, missing sales and claims |
| Historical analysis | 308 | Matched register keys, cash flow and margins |
| Financial source register | 1,091 | Formula references and native errors |
| NYU input books | 192 | Mechanical checks only |
| Embedded PowerPoint books | 0 | Static series, no live calculations |
| **Total** | **10,599** | Includes duplicate formulas in phase files and release |

## Findings

* **Major, repaired.** Source edits did not consistently reach other modules. Base results alone could not reveal these faults. The [before](controls_before.csv) and [after](controls_after.csv) perturbations isolate each input. Source values and USD thousands versus millions are linked explicitly. Changes to historical CFO alone should not alter a forward FCFF model driven by operating assumptions.
* **Major, repaired for release.** Two zero denominators returned a false PASS. The release now reports REVIEW and guards premium and award diagnostics. Negative 100% cash discount still produces an Excel error code in the intentionally invalid probe. REVIEW blocks use. Empty net revenue can also produce a spurious valuation under REVIEW. Never use output under REVIEW. The preserved originals remain in audit/baseline. The active phase copies now include denominator guards.
* **Range and continuity.** Tokenized formula references were inspected for empty endpoints. For imported modules, formula coordinates survive the integration. Merger ledger comparisons used row, column and case. No missing expected ledger formula or percentage format flag. The 108 forecast translation flags cover rows 3, 5, 6, 9, 11, 13–15 and 17 in four later columns across three cases. Dates and interpolation steps advance while cross-sheet drivers stay fixed. Mechanical Excel fill-right would move those relative addresses. Existing outputs reconcile. Preserve fixed drivers when extending the horizon. Both merger copies use the intentional Deal B5 guard.
* **Hardcodes.** Numeric constants in the integrated workbook are confined to source/history, assumption and scenario tables and the five Decision price offsets. Calculated DCF case, sensitivity and financial statement tabs have no numeric literal cells. Some formulas intentionally contain constants such as interpolation fractions. Upstream module imports can contain fixed snapshots. This check does not prove the economic validity of every embedded constant.
* **Moderate, open.** Peer Balance short investments, current debt and NCI include blanks. SUM gives them no contribution. Excel and the export can agree even if a disclosure is incomplete. Verify any omitted claim before relying on a peer as a precise EV benchmark. Deals E4/E5/E7 lack sales. Keep unavailable multiples blank. Register comparisons include optional blank inputs. No invented values were inserted.
* **Units.** Merger percentage cells were checked against ledger metadata. Historical signs, WNS scale and deal FX direction were challenged through numerical checks. Decimal ratios in the reconciliation workbook use a common decimal display and the residual percentage column uses percent formatting. Formatting across every free-text label and every non-ledger cell has no comprehensive semantic test.

## Reproduction and limits

From the repository root, extract the ten xl workbooks under ppt/embeddings in release/Pitchbook.pptx to qa/cross/embedded using their file names. With desktop Excel and PowerShell, run validation/recalculate_excel.ps1 -Stage after. Use python -m validation.cross_audit after and python -m validation.formula_inventory. Preserve the original before snapshot to reproduce historical probes. Run python -m validation.cross_book and execute validation/cross_book.mjs in a Node environment resolving @oai/artifact-tool. Then run validation/recalculate_excel.ps1 -Stage review and python -m validation.validation_engine --excel. The before directory is local audit evidence. The archived CSVs retain both runs.

The Python challenger covers material deterministic outcomes. The wider validation suite tests simulation, scenarios and reporting. No corresponding live Excel Monte Carlo engine exists. Register, vendor spreadsheet and chart checks are structural. Source equivalence, every possible input combination, every Python branch, every chart point and every formula's economic meaning are not independently certified. Historical data and post-deal evidence remain separate.
