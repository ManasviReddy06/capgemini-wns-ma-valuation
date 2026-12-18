# Collection queue

Priority follows modelling dependencies. All items await extraction. Links in [SOURCES](../SOURCES.md) are entry points.

1. **WNS** • Begin W25, then prior filings for missing comparative balance sheets and quarterly reports for calendar alignment. Target March FY2023–25. Capture revenue, repair payments, client concentration, costs, share compensation, amortisation, tax, leases, debt, restricted cash, diluted awards, capex and working capital.
2. **Capgemini** • Reconcile C24 to audited universal registration documents for December FY2022–24 and latest public quarterly release. Collect segment results, normalised earnings reconciliation, shares, debt maturities, liquidity and tax notes.
3. **Transaction** • Read A07, original presentation and any agreement publicly filed by cutoff. Capture consideration scope, reference price date, financing commitments, synergy definitions, timing and EPS exclusions. Record unresolved differences between headline and reconstructed totals.
4. **Market** • Obtain dated exchange closes, corporate actions and total returns for WNS, buyer, peers and benchmark. Seek US Treasury yields, contemporaneous risk premium archive, issuer spreads and ECB FX series. Verify observation and actual release dates. Document quote direction and licensing restrictions.
5. **Comparables** • Screen listed BPM providers by service mix, geography, size and margins before seeing multiples. Search prior five years of control deals in outsourced operations using acquirer releases and target filings. Record exclusions, stake, contingent price, leases, LTM availability and sample size. Do not force a median from incompatible observations.
6. **Separate review** • Archive P17 and subsequent audited acquisition notes, financing disclosures and interim results under post. Do not inspect outcomes to select base assumptions.

### Chain of custody

Check issuer, date, vintage and time zone. Save the lawful original under data/raw, compute Get-FileHash -Algorithm SHA256 and enter data/manifest.csv with ISO dates, URL, relative path and reviewer. Retain superseded versions with new IDs. Add a precise section/table/row to each fact. Cross-read original statements and notes, re-key material inputs independently and resolve differences before approval. Log inaccessible, conflicting or undisclosed fields in data/gaps.csv with consequences and next action. Block dependent conclusions if material. Separate distribution rights from access rights.
