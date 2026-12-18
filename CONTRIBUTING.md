# Contributing to capgemini-wns-ma-valuation

Use the [quick start](README.md#quick-start) from a clean checkout. Work in a topic branch. Keep research revisions separate from software changes. Submit small commits with a reason, an expected numerical effect and test evidence.

## Evidence and calculations

- Keep the standalone evidence set strictly before the announcement. July 7, 2025 terms belong in the transaction model. Put later evidence in data/post, including later revisions to earlier periods.
- Record issuer, native scale and sign, dates, accounting basis and a direct source locator. Distinguish reported values, derived amounts, guidance and assumptions. Leave unavailable values blank and explain the effect.
- Preserve originals and review the diff before changing an amendment hash. Never edit frozen digests to clear a failing test. Document any genuine change in [assumptions](ASSUMPTIONS.md) and [sources](SOURCES.md).
- Include independent benchmarks and adverse inputs for model changes. Check affected Excel, dashboard and publication values before release. Approval of the economic assumptions is separate from passing an arithmetic test.

## Local checks

Run the commands in [VALIDATION.md](VALIDATION.md). Stage intended files before running the repository check. Inspect the staged diff and any author metadata. Keep credentials, raw simulations, third-party archives, private folders and generated QA logs local. Do not attach confidential evidence to issues or CI artifacts.

In the pull request, explain the financial effect, tests run, any missing software or data and remaining uncertainty. Include the affected worksheet and cell or Python function for calculation changes. A failure should be reproduced and repaired at the source. Do not lower tolerances to obtain a passing check.
