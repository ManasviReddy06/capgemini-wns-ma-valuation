# Reproducing financial validation

The reference platform is Windows x64, CPython 3.10.11. Use the repository root, the pinned packages and the Python interpreter from an activated virtual environment. The [setup guide](README.md#quick-start) also shows commands without activation.

~~~powershell
python -m pip install -r requirements.txt
python -m pip check
python -m validation.bootstrap
python -m validation.validation_engine --coverage
python -m coverage report
python -m coverage xml -o qa/coverage.xml
python -m coverage html -d qa/coverage
python -m pytest tests/test_platform.py::test_app -q
python -m compileall -q app.py src validation verification audit tests
ruff check .
python -m validation.repository
~~~

## What runs

[Financial validation](.github/workflows/financial-validation.yml) runs pytest through the validation engine. It checks dataset units, accounting periods, statement identities, valuation, funding, sensitivities, simulated risk, source registers and dashboard behavior. It records failures and skip reasons in JUnit XML and a text log under qa/validation. The financial reports in reports are regenerated locally. Use a disposable checkout to preserve the dated copies. The workflow retains evidence, calculated differences, dashboard JUnit and branch coverage for 14 days where generated.

[Code quality](.github/workflows/code-quality.yml) checks Python compilation, critical Ruff errors, tracked paths, file size, possible embedded credentials and local Markdown file links. The scan excludes immutable archival Markdown from link resolution. Historical originals retain links as they were at the time. It checks file destinations, not anchors or web availability. A pattern scan cannot prove that every credential or personal detail has been found. Both jobs use read-only repository permissions. No deployment credentials are needed.

## Inputs that stay local

Bootstrap reconstructs 100,000 central paths and the offline risk charts from the published parameters and fixed seed. It also independently regenerates the stress NPV series. These files stay ignored. The pinned environment must reproduce the frozen SHA-256 fingerprints. A different numeric backend, operating system, serialization or line ending can cause a mismatch. Investigate drift before using the results. Do not replace evidence hashes. Bootstrap needs no market download.

## Coverage boundaries

| Check | Clean portfolio clone | Additional requirements |
|---|---|---|
| Python and Streamlit AppTest | Runs | Local snapshots and bootstrap |
| Excel content, formulas and published caches | Runs | Bundled models and saved comparison records |
| Fresh Excel calculation and scenario switching | Outside hosted CI | Windows, PowerShell and desktop Excel. Run python -m validation.validation_engine --excel |
| Independent issuer and market replay | Two skipped tests | Original Capgemini PDFs, WNS evidence and quote archives under data/raw |
| NYU workbook replay | One skipped test | Original data/raw/betas24.xls |
| Native Word and PowerPoint rendering | Outside hosted CI | Desktop Office. See [publication notes](docs/publication.md) |
| Rebuilding optional JavaScript review workbooks | Outside hosted CI | Node and the artifact-tool runtime documented in [formula audit](reports/FORMULA_AUDIT_REPORT.md) |

A clean run with unavailable archives is reported as PARTIAL even when the required checks succeed. A native run is labeled separately. Pre-existing cached results do not establish that Office ran in CI. A test failure, failed financial comparison or incomplete required suite blocks the financial job. A passing job does not authenticate unobserved disclosures or establish investment merit.

## Reading discrepancies

See [tolerances and methods](reports/CROSS_PLATFORM.md), [source limitations](reports/UNRESOLVED_DATA_ISSUES.md) and the [dated QA report](reports/FINAL_QA_REPORT.md). Coverage measures executed statements and branches in the selected modules. It does not measure the probability that a conclusion is correct.
