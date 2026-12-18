"""Tolerance policy. All monetary checks in the source's native scale."""
ATOL = 1e-7
RATE = 1e-10
CUTOFF = '2025-07-07'
SEED = 20250707
CASES = ('Midpoint','Low','High','Downside','Zero')
PHASES = {
    'history':'data_quality financial_statements financial_ratios',
    'valuation':'wacc dcf reverse_dcf comparables sensitivity',
    'deal':'acquisition_premium merger_model purchase_price_allocation synergies financing eps_accretion',
    'risk':'monte_carlo stress',
    'release':'excel_reconciliation cross_reconciliation dashboard end_to_end independent_review'
}
