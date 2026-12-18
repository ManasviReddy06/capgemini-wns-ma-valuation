## Native Excel reconciliation • 17 December 2026

[Selected results](Excel_Python_Reconciliation.xlsx) · [Every comparison](cross_after.csv) · [Original run](cross_before.csv) · [Audit](FORMULA_AUDIT_REPORT.md) · [Change log](CORRECTION_HISTORY.md)

Excel recalculated the source workbooks and five merger cases using CalculateFullRebuild. Across 9,568 paired observations per run the maximum absolute residual after repairs was 1.28 × 10⁻¹¹ rounded up. There were zero tolerance breaches. Counts include repeated observations across files and cases. The 1,091 selected rows have live difference, relative difference and status formulas. Their two input columns capture fixed observations. Rebuild the review after model edits.

Difference = Excel − Python. Percentage difference = difference / |Python|, undefined at zero. Accept finite pairs if |difference| ≤ 0.0000001 + 0.0000000001 × |Python| in native units. Absolute tolerance protects near-zero residuals. The relative component allows rounding of large balances. The tolerance does not license different currencies or periods.

### Evidence and interpretation

* Historical FY21–25 March WNS and FY20–24 December Capgemini figures match the historical project register where populated. Growth = sales / prior sales − 1. Margins divide operating profit or EBITDA by gross sales. The EBITDA ratios combine Excel numerator and denominator cells in Python. Capgemini's proxy includes impairments. FCF = CFO plus signed negative capex. These are register comparisons and recomputed ratios, without a new primary-source audit.
* Independent challenger audit/recalculate.py uses CAPM = risk-free yield + levered beta × equity premium. WACC weights equity and tax-adjusted borrowing costs. USD FCFF = EBIT × (1 − tax) + D&A − capex − incremental operating working capital. Scale the first period to the remaining days. Discount by actual days / 365. Perpetuity EV at expiry = next NOPAT × (1 − g / ROIC) / (WACC − g). Discount back, add explicit PV and bridge net financial assets once to obtain equity. Divide by diluted claims. The alternative exit uses EBITDA × multiple. Test both reverse roots and 50 grid prices in each DCF copy.
* Premium = 76.50 / 65.38 − 1. Convert USD millions to EUR millions by dividing by USD per EUR. Transaction NPV adds standalone and taxed benefit PV and deducts consideration PV, integration and fees. Break-even divides available value by discounted price exposure. A higher EPS can coexist with negative NPV because earnings omit the opportunity cost of equity.
* Merger keys ending 1–5 refer to December 2026–30. Loan equals prior loan less sweep. Interest uses the financing schedule. Net debt / EBITDA measures debt burden. ROIC relates after-tax operating profit to capital employed. See outputs/merger/ledger.csv for exact row definitions. m denotes millions in sheet currency, usd denotes USD, pct decimal rate, eps EUR/share, x multiple. Trading inputs use the trading export's USD scales. History retains the register scale.
* Independent deal calculations are tagged independent in the CSV. Other merger rows compare production ledger values. Trading uses the production export. Five live dashboard input perturbations compare intrinsic value and NPV. The dashboard and supporting investment documents retain the same baseline numbers. No financial forecast was recalibrated.

### Review questions

Be prepared to defend gross versus net sales, dilution, terminal reinvestment, the FX quote and the EPS comparison basis.

1. Why does a higher terminal growth rate require more reinvestment?
2. How can an accretive transaction destroy shareholder value?
3. Why is the first DCF period shorter than one year?
4. Which debt or cash adjustments could count the same claim twice?
5. What can a scenario test detect when baseline figures agree?
