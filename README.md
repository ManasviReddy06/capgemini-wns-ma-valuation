# Capgemini–WNS: A Corporate Finance Case Study

[![Financial validation](https://github.com/ManasviReddy06/capgemini-wns-ma-valuation/actions/workflows/financial-validation.yml/badge.svg)](https://github.com/ManasviReddy06/capgemini-wns-ma-valuation/actions/workflows/financial-validation.yml)
[![Code quality](https://github.com/ManasviReddy06/capgemini-wns-ma-valuation/actions/workflows/code-quality.yml/badge.svg)](https://github.com/ManasviReddy06/capgemini-wns-ma-valuation/actions/workflows/code-quality.yml)


**A quantitative and strategic evaluation of Capgemini’s acquisition of WNS**

At $76.50 per share, could Capgemini earn its required return on WNS? The base case supports $67.95 and implies a €330 million shortfall. The two closest listed peers suggest a higher value. This project examines which assumptions explain the difference.

[Research paper](release/Research.pdf) · [Excel model](release/Acquisition.xlsx) · [Pitchbook](release/Pitchbook.pptx) · [Board memo](release/Board_memo.pdf) · [Portfolio case](release/Portfolio.md)

> **Personal corporate finance research.** See the [independent review](audit/REPORT.md) for limitations, sensitivity to stock compensation and the correction record.

## Decision and counterargument

| Measure | Result | Interpretation |
|---|---:|---|
| WNS standalone DCF | $53.29 | Base perpetual growth value per diluted proxy share |
| Core and expanded peer EV/EBITDA indications | $80.67 / $52.96 | Two close peers versus five firms |
| Midpoint buyer NPV | −€330.31m | Conditional on completion and the standalone base |
| Maximum midpoint offer | $67.95 | Zero modeled buyer surplus |
| Normalized EPS change | +4.74% / +7.69% | Before 2026 benefits and including 2027 benefits |
| Positive NPV frequency | 12.14% | Central assumptions and 100,000 paths |

The core peer midpoint and upside DCF can support the bid. The broader market sample and base cash flows suggest a lower price. The case depends most on sustainable operating performance, capital costs and whether recurring benefits actually reach the buyer. The reported frequency measures the chosen assumptions. It is not an empirical prediction.

## Automated validation

[Validation and exceptions](VALIDATION.md) · [Contributing](CONTRIBUTING.md) · [Stress testing](reports/Stress_Testing_Report.pdf)

## Quick start

Use the repository root and Python 3.10.11. The following commands use Windows PowerShell. Installation requires access to Python packages. Tests and the application use local evidence snapshots. Bootstrap rebuilds the excluded Monte Carlo paths and offline plots before the first run. Allow several minutes and keep the generated caches local.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m validation.bootstrap
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
~~~

Open http://127.0.0.1:8501. Start with Executive Overview, change an assumption, then compare cases in Interactive Deal Simulator. Save the CSV export before closing the session. See [deployment and controls](docs/platform.md).

In Excel, start with Decision. Control B2 selects the merger scenario. Inputs B5 changes the price. D_Drivers column C governs standalone operations. D_Sensitivity contains both two-way grids and reverse valuation. The base DCF feeds the merger even when a different merger case is selected. Risk results in the paper are frozen. Rerun the Python engine or application for stochastic sensitivities.

## Architecture

| Location | Purpose |
|---|---|
| [data/original](data/original) | Curated standalone and deal evidence with dates, currencies and units |
| [data/post](data/post) | Later publications, expectations matrix and SHA-256 baseline |
| [src](src) | Historical extraction, valuation, merger, risk, UI adapters and publication code |
| [outputs](outputs) | Phase workbooks, formula ledger, CSV tables and locally generated paths |
| [app.py](app.py) | Streamlit entry point for twelve research views |
| [tests](tests) | Accounting identities, numerical roots, simulation, AppTest and release comparisons |
| [release](release) | Research artifacts and editable source documents |

## Method and data

1. [Historical controls](outputs/data_quality.md) preserve original signs, reporting units, US GAAP and IFRS differences. Trace each observation in the [source register](outputs/source_register.csv).
2. [Standalone DCF](docs/valuation.md) uses the March year-end, a July-to-March stub and five full forecast years. Repair-net revenue drives growth. Gross revenue drives margins. The terminal model charges for reinvestment.
3. [Relative valuation](docs/relative.md) applies dated trailing metrics and separate forward and trailing deal proxies. The [peer source index](data/original/relative/sources.csv) and [price observations](data/original/relative/prices.csv) identify inputs.
4. [Merger economics](docs/merger.md) calendarize WNS, translate USD into EUR and model employee claims, integration costs, purchase accounting, cash sweeps and EPS. Buyer NPV prices incremental operating benefits once.
5. [Risk engine](docs/risk.md) uses NumPy and SciPy with seed 20250707, continuous triangular priors and discrete delays. Alternative dependence and uniform distributions test model risk.
6. [Retrospective](docs/retrospective.md) compares later disclosures through 15 December 2026 against the original model. The [matrix](data/post/matrix.csv) separates incomplete evidence from below-expectation outcomes.

Primary materials include the [WNS FY25 filing](https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm), [Capgemini FY24 report](https://investors.capgemini.com/en/file/28667?download=1), [joint announcement](https://investors.capgemini.com/en/publication/capgemini-to-acquire-wns/), [transaction agreement](https://www.sec.gov/Archives/edgar/data/1356570/000119312525155862/d98718dex21.htm), [market register](data/original/valuation_sources.csv) and [subsequent evidence](data/post/sources.csv). Source documents retain their original ownership. The repository relies on curated observations rather than redistribution of complete issuer archives.

## Replication and release

After bootstrap, use a disposable checkout for document generation. Keep the frozen working tree byte-identical. Use a fresh copy with Git line-ending conversion disabled for integrity checks. Rebuilding Excel or serializing CSVs may change file bytes even if the values match. Never replace the original hashes to make a changed snapshot pass.

~~~powershell
.\.venv\Scripts\python.exe -c "from src.retrospective import verify; print(verify())"
.\.venv\Scripts\python.exe -m src.retrospective
.\.venv\Scripts\python.exe -m src.publication
.\.venv\Scripts\python.exe -m src.pitch
.\src\publish_excel.ps1
.\src\render_release.ps1
# Review regenerated documents and approve new release hashes before testing the rebuilt release.
~~~

The two PowerShell scripts require desktop Excel, Word and PowerPoint on Windows. Create the qa directory before export if absent. The optional visual review helper requires Poppler on PATH. Run python -m src.publication_review Research Board_memo Portfolio Pitchbook to make contact sheets. The publication scripts create the documents and model. The README is maintained separately.

For a fresh numerical build use a **separate scratch copy** and follow the phase guides in order. Run python -m src.history, src.valuation, src.relative, src.merger and src.risk --draws 100000 as separate modules, with the corresponding native Excel verification scripts after workbook generation. Compare unrounded results against the archived CSVs. Do not use a rebuilt scratch tree as the original evidence freeze. The independent comparison tests require locally supplied source PDFs. Third-party documents are excluded from this repository.

## Scope and limitations

This personal research project evaluates a single transaction using public disclosures and explicitly stated assumptions. Results are conditional on the model and are intended for research use.

The March dilution proxy differs from the June transaction claim count. The exact award perimeter, static FX assumption, dated equity premium and sparse peer set limit precision. Realized WNS-only benefits were not established by the later group disclosures. Revised June 2026 purchase accounting was provisional. No 2027 target is treated as achieved. This educational case is an independent analysis.

[Decision register](ASSUMPTIONS.md) · [Bibliography](SOURCES.md) · [Research protocol](docs/methodology.md) · [Publication checks](docs/publication.md)


## Independent review edition

Read [the audit report](audit/REPORT.md) first. Qualified educational review only. This public edition verifies current files against data/post/freeze.json with the amendments in audit/corrections.json. The superseded files referenced in audit notes remain private. Replaying their original checks requires the local archive. Supply the original archives locally for full source replay. See [validation requirements](VALIDATION.md) for the exact scope of each check.

Run from the extracted repository root with the pinned Python environment. Use `python -m validation.validation_engine` for the full automated run or add `--excel` for read-only Windows desktop Excel checks. For focused runs add `--phase` followed by history, valuation, deal, risk or release. See [validation results](reports/MODEL_VALIDATION_REPORT.md). Missing third-party archives produce three explicit skips on a clean Git checkout. The full source replay with python audit/recalculate.py requires the original archives. On Windows with desktop Excel, run .\audit\excel.ps1 in PowerShell to check cycles and perturbations without saving. Native Excel publishing overwrites release/Acquisition.xlsx. Run it only in a separate copy. See audit/before.txt, audit/after.txt and audit/excel.txt for observed runs. A fresh local environment was tested. Independent machine replication and a full SEC transcription review remain outstanding.

## Excel reconciliation · 17 December 2026

[Excel and Python reconciliation](reports/RECONCILIATION_REPORT.md) · [Control repairs and remaining risks](reports/FORMULA_AUDIT_REPORT.md). Use release/Acquisition.xlsx for interactive analysis. Disregard all figures under REVIEW.

## Investment committee stress review · 17 December 2026

[Stress report](reports/Stress_Testing_Report.pdf) · [Scenario workbook](reports/Scenario_Analysis.xlsx) · [Reproduction and interpretation](reports/stress/README.md)

## Final QA review · 17 December 2026

[QA report](reports/FINAL_QA_REPORT.pdf) · [Findings](reports/FINAL_QA_REPORT.md) · [File-level inventory](reports/END_INVENTORY.csv)

## Independent challenge · 17 December 2026

[Independent review](reports/Independent_Review_Report.pdf) · [Validation and sources](reports/FINAL_VALIDATION_REPORT.md) · [Limitations](reports/Remaining_Limitations.md) · [Recommendations](reports/Project_Improvement_Recommendations.md) · [Valuation Q&A](reports/Valuation_QA.pdf)

After bootstrap, run `python -m validation.independent_replay` and `python -m validation.duration_review` to reproduce the numerical challenge. The [initial findings](reports/INITIAL_INDEPENDENT_FINDINGS.md) predate the corrections. The report distinguishes the initial regression from the corrected solver boundary.
