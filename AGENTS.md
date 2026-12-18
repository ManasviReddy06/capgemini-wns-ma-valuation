# Permanent project instructions

Read PROJECT_STATUS.md, PLAN.md, ASSUMPTIONS.md and SOURCES.md before work. Complete only the authorized phase. Preserve user edits. Never invent history, sources, page numbers, missing values or a conclusion. Report contradictory evidence. Follow docs/methodology.md and docs/dictionary.md.

- Prefer filings, audited accounts, official releases and presentations. Require a verified locator, publication date and exact native currency, scale, sign and period. Preserve originals. Identify gaps explicitly and keep estimates separate.
- Freeze standalone evidence before the announcement. Use July 7, 2025 public transaction information only for the deal layer. Quarantine all later publications in data/post even for earlier periods. Never calibrate the original model from outcomes.
- Separate reported, management forecast, analyst assumption and calculated values. Document drivers, rationale, ranges, units and sensitivity in ASSUMPTIONS.md and citations in SOURCES.md. Bridge US GAAP and IFRS, March and December, FX, gross and repair-net revenue, reported and adjusted metrics.
- Distinguish enterprise and equity value. Tax incremental profit and deduct reinvestment. Count debt, cash, financing benefits, integration and synergies once each. Evaluate EPS and shareholder NPV separately.
- Maintain auditable Python and live Excel formulas. Use stable metric IDs, source links, test fixtures isolated from history, versioned dependencies and deterministic seeds. Reconcile unrounded results across Python, recalculated Excel, dashboard and all publications before release. Block release on unexplained residuals.
- Update status, sources, assumptions and tests each phase. Close with beginner concepts, formulas and meaning, deliverables, actual check results, gaps, five financial review questions and key decisions. Stop at the phase boundary.

## Permanent automated financial validation

After every development phase, run python -m validation.validation_engine --phase history, valuation, deal, risk or release as appropriate. Use the full run for cross-cutting changes and before publication. Use python -m validation.validation_engine --excel for native desktop Excel verification on Windows. Maintain the configuration, independent calculations, tests, four reports and append-only correction log. Follow the workflow autonomously. Ask only for genuinely missing information or authorization.

- Validate historical periods, profitability, opening and closing cash, debt, retained earnings and total equity. Where source detail is absent, explicitly classify the check as unverified and retain the gap.
- Rebuild CAPM, WACC, discount factors, FCFF, terminal values, diluted claims, equity bridges, reverse prices, trading and deal multiples and sensitivities independently.
- Test consideration, premium, sources and uses, allocation, goodwill, amortization, deferred tax, debt, repayments, integration, incremental benefits, EPS, statements, NPV and price ceilings across all scenarios. Compare Excel formulas and cached values, dashboard interactions and published outputs with the financial engines.
- Test simulation seeds, marginal distributions, correlation matrices, boundaries, convergence, percentiles and downside losses. Include independent hand examples, invalid values, missingness, unit and currency errors, provenance dates and edge cases. Preserve the announcement freeze and quarantine later evidence.
- Document tolerances. Fail on nonfinite values and unexplained variance. Do not weaken a legitimate assertion, change an economic assumption to satisfy a check, fabricate data, or mark an unperformed check passed. Investigate failures, preserve prior evidence and record diagnostics, changes and actual rerun results. A skipped, incomplete or unavailable control must be disclosed. Block release on unresolved failures.
