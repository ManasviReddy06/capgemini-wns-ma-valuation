# Data dictionary v1

Each facts.csv row describes one observation or model result. UTF-8, comma separated, ISO dates, decimal point, blank for inapplicable fields. Record IDs are immutable across layers. Never overwrite a source value with a transformation.

|Fields|Contract|
|---|---|
|record_id, entity, metric|Unique key, issuer or deal identifier, stable code below|
|start, end|Inclusive flow dates. Blank start for a point balance or market quote. Forecast end may follow publication.|
|published, layer|Original public date or latest parent availability for calculations. standalone precedes July 7, deal on or before July 7, post after July 7. Use 2025 throughout this boundary. Analyst assumptions use information vintage, record actual creation separately in register.|
|kind|reported, management_forecast, analyst_assumption or calculated. A published adjusted figure remains reported with adjusted basis.|
|basis, standard|statutory, adjusted, market or model. US_GAAP, IFRS or NA. Preserve issuer terminology in locator.|
|currency, unit, scale|ISO currency or NA. money, shares, money_per_share, percent, ratio, multiple or fx. Scale is native multiplier such as 1000. Keep percent points as printed, divide by 100 once for calculations.|
|value, status|Signed numeric transcription, no grouping, finite. present requires value. missing requires blank and gap entry. Zero is observed or derived explicitly.|
|source_id, locator|Bibliography/manifest key and section plus row for external evidence. For assumptions use register ID and driver entry.|
|parents, rule|Pipe-separated record IDs and formula ID for calculated rows. Preserve dependencies, reject cycles and later evidence.|
|scenario|actual, base, upside, downside or named simulation run|

### Initial metric families

|Codes|Definition and normalized convention|
|---|---|
|REV, REPAIR, REV_NET|Statutory revenue, positive repair payments and revenue less repair payments. Money flows.|
|EBIT, EBITDA, DA, TAX, NI|Operating profit, pre-D&A operating earnings, depreciation and amortisation, tax expense, attributable earnings. Identify basis and adjustments separately.|
|CASH, DEBT, LEASE, NWC, PPE, ASSETS, LIAB, EQUITY|Point balances. Cash eligibility and lease perimeter require separate bridges. NWC excludes financing and cash.|
|CFO, CAPEX, FCFF|Operating cash, positive capital investment and unlevered free cash flow.|
|SHARES_FD, SHARES_WA, PRICE, OFFER, EPS|Deal diluted count, weighted diluted count, market quote, cash per share, earnings per share. Use millions of shares with millions of currency.|
|FX_USD_EUR, RF, ERP, BETA, KD, WACC, G|USD per EUR, risk-free rate, equity premium, beta, pre-tax debt rate, discount rate and perpetual growth. Rates normalized as decimals, beta unitless.|
|EV, EQ_VALUE, PREMIUM, BUYER_NPV|Operating and equity values, relative premium, buyer gain in money.|
|COST_SAVE, CROSS_SALES, CONTRIB_MARGIN, INTEGRATION, SYNERGY_PV|Positive savings, incremental sales, contribution ratio, positive one-time spend and discounted net benefits.|
|GOODWILL, INTANGIBLES, DTL, INTEREST, PRINCIPAL, EPS_CHANGE|Acquisition balances, positive financing flows and relative EPS change.|

Extend codes before extraction. Money is in native units until a linked conversion produces USDm or EURm. Preserve as-filed signs before normalizing costs to positive magnitudes.

## Historical extension

The [source register](../outputs/source_register.csv) is the full Phase 2 dictionary by company and year. Its accounting_definition, scale, unit, locator and rule fields override generic shorthand for as-filed inputs. Source statements use native signs, including negative CAPEX. Derived FCF therefore adds the signed purchase line. Negative parentheses become negative numbers and reported nil dashes become zero. Empty amounts are missing. REV_NET is USD millions, EPS is per share, other WNS money is USD thousands and Capgemini money is EUR millions. Ratios are decimals. Read the [quality report](../outputs/data_quality.md) before comparing accounting bases.
