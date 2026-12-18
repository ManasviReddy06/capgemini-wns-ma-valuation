# Research protocol

## Identification

Estimate incremental wealth for existing Capgemini shareholders against buying nothing. Condition on completion. Compare the quoted premium, intrinsic overpayment and net buyer gain independently. Freeze the pre-release forecast before testing announced targets. A favorable result requires positive incremental NPV under defensible assumptions. Report ranges crossing zero as conditional. Later group growth alone cannot identify deal causality.

## Comparable historical periods

Keep WNS US GAAP and buyer IFRS ledgers. Reconcile lease rent versus depreciation and interest, acquisition amortisation, share compensation, exceptional items, tax and cash-flow classifications line by line. Use operating lease treatment for analytical valuation where reconstructible, restoring rent and excluding corresponding lease debt. Retain statutory accounting for consolidation. Flag irreconcilable differences and test alternatives. Reconcile REV_NET = REV − REPAIR. Label every margin denominator and never remove repair costs twice.

For calendar year t use WNS FY ending March t plus April–December t less April–December t−1. Use actual point balances at December, never sum stocks. Where quarters are unavailable flag estimates, test seasonality and keep unpublished results out. Bridge March balances to valuation date separately. Translate USD to EUR by dividing by USD per EUR. Use period averages for flows, closing rates for stocks and valuation spot for present values. Record rate source, dates, weighting, rounding and translation reserve.

## Standalone value

Link volume, pricing, churn and mix to revenue, staffing and utilization to costs. Roll PPE with capex and depreciation, working capital with collection/payment days, retained earnings with profit less distributions and cash with operating, investing and financing flows. Avoid counting the elapsed portion of 2025. Model the stub and five full years per D03.

- FCFF = EBIT × (1 − operating tax rate) + D&A − capex − change in operating NWC. Adjust exceptional tax and noncash items explicitly. Treat stock compensation as economic cost consistently.
- Estimate peer equity betas from matched weekly total returns against a broad market, unlever and relever to target market leverage. Test windows and peer exclusions. Ke = risk-free + beta × equity premium. WACC = E/(D+E) × Ke + D/(D+E) × marginal debt yield × (1−tax rate). Match nominal USD cash flows and rate.
- EV = sum of dated discounted FCFF plus discounted terminal value. Terminal value = next normalized FCFF / (WACC − g). Require WACC > g and sustainable reinvestment consistent with g / incremental ROIC. Disclose terminal share.
- Equity = EV + excess cash + nonoperating assets − financial debt − minority and other senior claims. Divide by matched diluted shares. Reconcile awards separately. Compare offer / unaffected close − 1 against offer / intrinsic value per share − 1. Test earlier closes and volume-weighted windows.
- Reverse DCF uses a bracketed SciPy root for growth or margin separately to match offer-implied EV. Report infeasible roots. Contrast with peers and precedents using matched EV/EBITDA and EV/revenue bases. Precedent prices can already include control benefits.

## Buyer case

At a common valuation date use standalone equity plus PV of incremental after-tax cash flows less PV of equity consideration and distinct fees. Reconcile interim distributions and award settlement. Compare with an EV bridge on identical debt and cash perimeter. Never deduct assumed debt again. Discount operating benefits at risk-matched rates. Keep incremental financing effects separate and exclude shields already reflected in WACC.

Build savings from eligible spend × removal fraction × ramp. Build cross-sales from eligible accounts × adoption × contract value, less cannibalization. Multiply net revenue by contribution margin before tax. Deduct lost contribution from attrition, tax-adjusted integration spend, capex and working capital. Solve for break-even capture. Challenge overlap between automation savings, pricing pressure and standalone productivity.

Balance sources and uses. Roll debt by tranche with draws, mandatory payments, surplus cash sweeps and liquidity floor. Compute date-weighted interest, fees and lost cash income. Estimate goodwill as consideration plus applicable minority and prior interests less fair value of net identifiable assets including deferred taxes. Identify useful lives and amortization. Consolidate from modeled control date, eliminate target equity and intercompany flows, bridge FX and balance cash.

EPS = attributable income / weighted diluted shares. Compare combined / buyer-alone EPS − 1 on matched statutory and management-normalised bases. Test A07's 2026 pre-synergy and 2027 post-synergy claims separately. Solve for required earnings and financing cost. Flag nonpositive denominators. Leverage can raise EPS despite negative NPV.

## Uncertainty and later validation

Stress WACC versus growth, margin versus sales growth, funding spread versus repayment, and synergy delay versus integration spend. Fit bounded drivers to documented ranges only. Couple growth, margins, capture, delays and costs through a validated correlation matrix and copula. Compare independence and adverse dependence. Reject invalid combinations transparently. Report seed, draws, rejection rate, quantiles, mean downside and p = count(NPV > 0)/valid draws with sampling error sqrt(p(1−p)/n). Double draws until stable and distinguish model risk from sampling noise.

Freeze input hashes, code and outputs before post review. Bridge actual versus assumed timing, FX, perimeter, financing and performance. Separate observed, inferred and undisclosed effects. Compare only equivalent periods. Reconcile all delivery formats by metric, scenario, currency, period and vintage before rounding. Use explicit tolerances tied to source precision and report exceptions.
