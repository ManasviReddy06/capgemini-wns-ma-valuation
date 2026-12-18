# Cross-platform corrections | 17 December 2026

Original release SHA-256 5ae472e38f53721fdf159b9971762f3c179511d6a099fea5ffebc6ae4645d62e. Local original and builder retained in qa/cross/original. New release SHA-256 f0ee8744875e7cad96af5981408dfb1befaab6614519901655efef946f5f2a19. Release manifest refreshed.

1. **Broken investment propagation.** Changing USD 156,913 thousand to 150,000 changed the relative bridge alone. Linked D_Inputs B11 to Inputs B60. DCF now falls from $53.290395 to $53.142781 and buyer NPV from −€330.313m to −€336.188m. The $6.913m decline divided by 46.831409m shares explains the per-share change.
2. **Duplicate closing values.** Linked Inputs B23:B42, B96, B99 and B100 to December Capgemini balances and results. March WNS B101, B104 and B105 use historical thousands divided by 1,000. Linked R_WNS B14 to compensation B64 divided by 1,000. Changing Capgemini sales to €23,000m now reaches B23, previously fixed at €22,096m. These test values were discarded.
3. **False assurance.** Added Decision B11 completeness and denominator checks, guarded Deal B5 and D_Inputs B55:B56. Reference price and award denominator zero both changed from PASS to REVIEW. Rebuilt using src/publish_excel.ps1. All five selected cases still reconcile.
4. **Review harness.** Initially mapped Decision B9 to after-benefit 2026 accretion. Four differences appeared, except zero benefits. The displayed basis and Summary C11 establish pre-benefit as correct. Matched B9 to pre1 and retained post1 in Earnings comparisons. B10 uses post2. No changes to EPS or its assumptions.
5. **Retest.** Both runs agree on all 9,568 numerical observations against their benchmarks. The 13 input perturbations are separate from baseline comparisons. Validation passed 191 tests with zero skips and native Excel passed. No corrective change to baseline dashboard, paper, pitchbook or memo figures was indicated. Do not infer fresh verification of each published sentence.

[Original controls](controls_before.csv) · [Retest](controls_after.csv) · [Complete log](ERROR_LOG.md)
