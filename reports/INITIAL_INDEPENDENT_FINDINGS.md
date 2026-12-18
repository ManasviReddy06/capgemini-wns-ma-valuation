# Initial findings before corrections

17 December 2026 | Git 2e21e084e4713f9c149e0c7631cbc416d4949e6a | read-only assessment

This is the first review output. No implementation or evidence file was changed before this record. The working tree was clean. Inventory covered 252 tracked files, including syntax parsing of 77 Python files, Office package integrity and text inspection of six PDFs. These checks do not establish semantic correctness. Prior pass counts were not used.

## Findings

1. Major model risk. The July claim bridge is estimated. WNS FY25 Note 18 describes 46,396,722 as outstanding excluding treasury. The equity roll-forward also shows 2,800,000 treasury shares separately. The project deducts them. Including gross awards gives 46.831409m modeled claims versus 49.631409m under a literal alternative. At unchanged equity that is $53.29 versus $50.28. No grant-level reconciliation supports an exact fully diluted number. The $46m interim distribution is an estimate.
2. Major objection to economic confidence. Terminal benefits add €478.60m of €661.04m operating benefit PV. Eliminate all benefits after 2030 and NPV becomes -€808.92m. A 12.14% simulation success frequency is conditional on bounded subjective marginals. No sample of comparable integrations supports an objective probability. The raw paths imply 72.82% loss frequency conditional on meeting both modeled EPS goals.
3. Major implementation issue. src/risk.py simulate silently ignores a scenario column named offer. Adding offer=55 to the mode still returns -€330.31m. The supported keyword differs. Reject ambiguity to prevent silent price mistakes.
4. Moderate implementation issue. src/merger.py accepts a zero price (+€2,625.55m NPV) and a first revenue ramp of 150% (-€305.28m), inconsistent with Excel. A cash discount rate of -100% or two zero target amounts produces division by zero. A no-benefits scenario is available through zero realization against positive targets. Reject undefined bases explicitly.
5. Moderate implementation issue. src/stress.py permits terminal operating margin 120%, producing +€13,704.38m NPV. Reject impossible rates, including after shifts.
6. Moderate reporting issue. data/post/matrix.csv attributes the revised goodwill gap solely to lower net assets. Against the model, consideration differs by -€15.73m and identifiable assets by -€726.67m. The net effect is +€710.94m. The separate €388m downward revision from the original reported schedule did hold consideration fixed.
7. Moderate evidence risk. Incomplete source custody, missing separate Capgemini D&A and EBITDA, weak two-peer inference, award service allocation, static exchange rates, flat lease balances and group versus deal returns constrain reliance. No independent proof of authorial originality or actual synergy delivery.
8. Reproducibility. Prior reports and manual narrative are dated snapshots. CI depends on regenerating byte-identical serialized simulation files. Hosted runner, other architectures and all external URLs remain unverified.

## Independent results

Reviewed WNS FY25 SEC 10-K statements, Capgemini FY24 local audited PDF pp. 380 and 383, July 7 announcement and SEC agreement section 3.2, FRED DGS10 July 3 and ECB July 4. Kept June 2026 Note 10 separate. Reconstructed WACC 8.489715576%, EV $2,483.170m, equity $2,495.664m, break-even $67.95125 and NPV -€330.31268m. A fresh vector calculation using the saved input paths found maximum NPV difference less than €0.00000001m. This tests propagation, not independence of random number generation. No demonstrated baseline arithmetic failure. No certification.
