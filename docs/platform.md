# Phase 7 | Financial research platform

## Run and deploy

Use Python 3.10 with the pinned root requirements. Run from the repository root. Existing environments need no reinstall if they match the lock.

~~~powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m validation.bootstrap
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
~~~

Open http://127.0.0.1:8501 and stop the foreground process with Ctrl+C. Run a single process per instance with persistent WebSocket connections. For a managed host set the working directory to the project root, install requirements.txt and use the following start command under a POSIX shell.

~~~sh
python -m validation.bootstrap
python -m streamlit run app.py --server.headless=true --server.address=0.0.0.0 --server.port="${PORT:-8501}"
~~~

Package app.py, .streamlit/config.toml, requirements.txt, src, docs, data/original, data/post/facts.csv, outputs/statements.csv, outputs/source_register.csv, outputs/valuation, outputs/relative, outputs/merger and outputs/risk including draws.parquet. Exclude the environment, secrets and raw archives. The merger engine calls mkdir on outputs/merger during import so pre-create the directory. Use a 64-bit runtime and budget memory for 100,000 paths per active calculation. Test resource limits at expected concurrency. Put TLS and authentication at the host or proxy before external use, enable WebSocket forwarding and session affinity, and restrict access to authorized readers. No external publication or multi-user load test was performed. Probe /_stcore/health and run AppTest before promoting a build.

Deploy a consistent evidence snapshot. The published baseline must contain the original 100,000 draws. After any authorized model release, regenerate dependent files and validate the Excel cache first. Restart the process to clear cached data and imported tables. Never edit published reference files from the UI.

## Operating guide

- Open Scenario inputs from any page. Edit either the offer or the premium. Price = unaffected close × (1 + premium). The callback updates its counterpart. Full precision feeds the model even where a label is rounded.
- Default cash deployment follows Phase 5. Select Set debt percentage to fund a fixed fraction of acquisition uses, excluding legacy refinancing. Cash = uses × (1 − debt fraction). The custom percentage starts at the original base fraction. Insufficient deterministic closing liquidity blocks results. An issuance warning signals that additional financing would be needed.
- Growth applies to repair-net WNS revenue after FY26. Margin is the FY31 gross-sales EBIT endpoint. Earlier margins interpolate. DCF discounts unlevered cash flows at USD WACC. The offer changes buyer economics and leaves the standalone operating forecast intact.
- Benefit delay shifts the sales and savings ramps by zero to two whole years. Cross-sales × contribution margin plus savings gives incremental operating profit. Realization scales both. The required common capture denominator retains the announcement midpoint mix even for zero selected benefits.
- Buyer NPV = present value of adjusted standalone equity and benefits less discounted consideration, fees and implementation. EPS accretion = combined EPS / standalone buyer EPS − 1. Net debt / EBITDA measures leverage. Group ROIC uses group NOPAT over average invested capital. Its perimeter differs from WNS USD WACC.
- Save a named case at the foot of any page. Use the sidebar to load, remove or reset. View up to 20 saved cases alongside Live in the simulator. Names and snapshots are session-only. Reset preserves saved cases. Refreshing or disconnecting can end the session. Export the ZIP before leaving. It contains current inputs, model ledger, valuation, forecast, risk results, comparison, saved inputs and transaction references. Dates and units follow the respective phase guides. In input exports rates are percentage points. When fixed_share is false, debt is an inactive preset. Use draw / uses in merger.csv for the actual ratio. Risk probabilities are fractions. The model export stores user synergy adjustments in capture factors.
- History and peer evidence remain frozen. Post-acquisition observations are displayed separately and never enter pricing. Empty records mean no registered evidence.

## Conditional simulation

The base reads the validated Phase 6 sample. Each custom case reuses the same latent outcomes for paired comparison. Add the change from base to growth, final margin, USD WACC, terminal growth and coupon. Bound terminal growth between zero and simulated WACC less one percentage point. Floor coupon at zero. Multiply FX, integration spend and captures by their ratios to original assumptions. Cap total delay at two years. The original contribution and benefit discount distributions remain. These are subjective stress conventions. They preserve relative shocks but clipping can concentrate extreme draws. No fresh historical estimation takes place.

Positive NPV frequency = positive paths / all paths. Financing affects EPS and leverage directly. NPV omits a second interest deduction. Risk assumes closing and access to financing even if a stressed funding path would require extra liquidity. Each simulation result is conditional. Published alternative correlations remain anchored to the original deal. The fixed Phase 6 comparison is labeled separately.

## Controls and learning

The release gate compares twelve deterministic values to saved native Excel results within 1e−7 and checks published base risk statistics within 1e−8. AppTest visits every section, changes companies and multiples, edits all financial controls, and saves, resets, reloads and removes a case. Engine tests exercise the exported ZIP, low liquidity, invalid growth, zero realization and a custom deterministic risk replay. The local HTTP smoke test checks the shell and health endpoint. Visual behavior across devices and production concurrency remain unverified.

Defend the choice of price anchor, the cash versus debt toggle, frozen versus live data, paired simulation paths and the treatment of unavailable outcomes.

1. Why does changing the offer leave standalone intrinsic value unchanged?
2. Why would borrowing more affect reported EPS without directly changing buyer NPV?
3. Why must price and premium share a single economic assumption?
4. How do common random draws help compare scenarios, and where can clipping distort results?
5. Which controls prevent subsequent evidence and stale model outputs from contaminating the original thesis?
