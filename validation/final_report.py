"""Compose the technical QA report from observed local validation evidence."""
from pathlib import Path
import csv,hashlib,re
from xml.etree import ElementTree as ET
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
R=Path('reports')
run=sorted(Path('qa/validation').glob('*/pytest.xml'))[-1]
root=ET.parse(run)
tests=list(root.iter('testcase'))
failed=sum(t.find('failure') is not None or t.find('error') is not None for t in tests)
skipped=sum(t.find('skipped') is not None for t in tests)
passed=len(tests)-failed-skipped
stamp=run.parent.name
summary=(R/'MODEL_VALIDATION_REPORT.md').read_text(encoding='utf8')
assert stamp in summary and 'native Excel Passed' in summary and not failed and not skipped
def read(n):
    with (R/n).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
pairs=read('cross_after.csv')
assert len(pairs)==9568 and all(t['Status']=='PASS' for t in pairs)
assert all(x['errors']==x['cycle']=='none' and x['links']=='0' for x in read('FORMULA_INVENTORY.csv'))
assert len(read('stress/scenarios.csv'))==28
data=read('VERIFIED_FINANCIAL_DATA.csv')
assert len(data)==1028 and sum(t['verification_status']=='Unresolved' for t in data)==10
digest=hashlib.sha256(Path('qa/pre_final_review.zip').read_bytes()).hexdigest()
issues=[
('Major','Standalone workbook could reject a fundable offer','src/merger_excel.py and merger Checks B17','Gross program uses included cash funding in the facility test.','A hypothetical $85 offer triggered a misleading constraint. Base NPV unaffected.','Test total issuance, retain gross uses separately.','Linked B17 to Deal B31. Dashboard distinguishes gross uses, issuance headroom and minimum projected cash.','Desktop Excel accepted $85 and rejected $125. Five cases matched 3,880 ledger values.'),
('Major','Invalid denominators in phase workbooks','src/valuation_excel.py Inputs B50 and B55:B56, src/merger_excel.py Deal B5 and Checks B21','Protections existed only in the combined publication.','Zero close or award count could generate unusable premium or debt diagnostics.','Check denominators before division and flag invalid inputs.','Added guarded formulas and driver checks in the two phase generators.','Recalculated both books. Zero close failed as expected. Formula tests and integrated zero-denominator probes passed.'),
('Moderate','Scenario selector failed in PowerShell','src/verify_merger.ps1, Control B2 assignment','COM coerced a scenario name to a double.','Standalone scenario replay stopped before checking the ledger.','Pass an explicit string through Formula.','Changed selector assignment and added high-price and zero-close tests.','Initial execution failed. Repaired verifier completed both break-even roots, blank input and all five cases.'),
('Moderate','Stress function accepted impossible parameters','src/stress.py calc, entry and repayment ratio','Input domain omitted several bounds and the denominator for principal repayment.','A negative or zero loan made the repayment fraction misleading or undefined.','Reject unsupported stresses before reporting ratios.','Added finite economic bounds and required positive funded borrowing.','Six invalid cases rejected. Published scenarios and central paths reproduced.'),
('Moderate','Key figures duplicated in publication prose','src/publication.py and src/pitch.py, decision and risk headings','Manual values could become stale on a future rerun.','A future headline could diverge from its chart. Current central values agreed.','Bind recurrent headline values to model output.','Linked principal DCF, price ceiling, shortfall magnitude and probability where repeated. Regenerated Word, slides and PDFs.','All four release PDFs show 67.95, 330.31 and 12.14. Native slide series and selected document tables matched. Narrative still needs review on re-underwriting.'),
('Minor','Misleading scenario column heading','src/merger_excel.py Control B3','Heading suggested selected drivers were displayed in empty column B.','Could confuse selection with active assumptions. No numerical effect.','Identify the active column.','Updated header to point to column I.','Rebuilt both workbooks. Scenario selector passed native tests.'),
('Minor','Relative links resolved from the wrong folder','release/README.md and verification/review.md','Repository-root and generated-report links were reused in nested files.','Reviewers could not navigate to the evidence or model.','Resolve paths from each document directory.','Adjusted relative links and refreshed release hashes.','Local Markdown target scan repeated. External URL availability is outside this test.'),
('Major','Incomplete local primary-source archive','data/raw, audit/REPORT.md finding 04 and reports/UNRESOLVED_DATA_ISSUES.md','Some SEC download attempts returned denial pages.','Offline reauthentication of all historical and peer evidence remains incomplete.','Obtain issuer copies, verify signatures or hashes and repeat independent extraction.','Preserved the reported gap and prior register. No unsupported substitution.','OPEN. No new independent SEC archive recovered in this QA pass.'),
('Moderate','Disclosure and comparability limits','Financial_Source_Register.xlsx History and R_Balance peer claims','Combined charges, limited debt detail and differences in awards and market conventions.','EBITDA proxies, diluted claims and peer EV may differ from exact economics.','Retain impairment labels and verify any omitted peer claims before investment use.','Kept ten unavailable values blank. No reclassification of missing amounts as reported zeroes.','OPEN. Five DA and five EBITDA fields unavailable. Peer SUM formulas omit blank claims.')]
pages=[]
def page(title,sub):pages.append((title,sub,[]))
def note(h,t):pages[-1][2].append((h,t))
page('Executive summary','Capgemini–WNS   /   A Corporate Finance Case Study')
note('Reliability assessment','Suitable for academic scenario analysis under the stated assumptions. The tested cash flows, deal arithmetic and core publication figures reconcile. Source completeness and economic forecasts remain qualified. This technical review provides no professional audit certification or assurance opinion.')
note('Test results',f'Final run {stamp} UTC. Total {len(tests)}    |    Passed {passed}    |    Failed or error {failed}    |    Skipped {skipped}. Initial suite 195 passed. Nine regression tests added. Counts refer to one final pytest run. Native recalculations and comparison rows are separate checks.')
note('Decision implication','At $76.50 the midpoint produces -€330.31m buyer NPV and a $67.95 ceiling. The standalone DCF is $53.29 per diluted proxy claim. Normalized EPS increases 4.74% in 2026 before benefits and 7.69% in 2027 including benefits. The pricing conclusion remains conditional on achievable margins, cash flows and benefit duration.')
note('Findings in this review','No confirmed critical issue. Three major findings, four moderate and two minor. Seven corrections implemented and two evidence limitations open. Earlier phase corrections remain in audit/REPORT.md and reports/CORRECTION_HISTORY.md. A critical issue compromises the decision or frozen record. Major issues can change an inference, moderate issues affect controls and minor issues affect usability.')
note('Preservation','The recoverable local checkpoint qa/pre_final_review.zip contains tracked and non-ignored working files before edits. ZIP integrity was checked. Its SHA-256 is '+digest+'. Ignored raw downloads and environment files were outside the checkpoint. Frozen originals were preserved separately under audit/baseline.')
page('Evidence and reconciliation','Announcement-date model   /   Cutoff 7 July 2025')
note('Data quality','The 1,028-row register records 760 matches, 238 recomputations, 16 vendor replays, 10 unresolved entries and four context rows. These are inherited evidence statuses. The check did not independently retrieve each source. WNS March history spans FY21–25 and Capgemini December FY20–24. WNS source amounts in USD thousands are converted to millions where needed. Gross sales and revenue excluding repairs remain separate.')
note('Accounting and cutoff','The WNS comparative cash difference of USD 9.411m arises across IFRS and US GAAP presentations. Calendar estimates combine 25% of one March year with 75% of the next. USD amounts are divided by USD per EUR. Eighty frozen file entries reconcile through preserved originals and the amendment register. Later disclosures remain under data/post.')
note('Formula verification','The 18-book Excel run covered 103 worksheets and 10,599 formula cells, including ten embedded chart workbooks and two legacy input books. No native cycle, baseline formula error or external Excel workbook link was flagged. Two additional 11-sheet reports were recalculated. Original archive copies were checked separately for package integrity.')
note('Numerical reconciliation','9,568 paired observations passed the bound |Excel - Python| <= 1e-7 + 1e-10 × |Python| in native units. The maximum residual was below 1.28e-11. Counts include repeated observations and production exports. The independent challenger recalculates core valuations. Every row is not an independent financial model.')
note('Range and control exceptions','108 forecast translation flags reflect moving dates, interpolation and fixed driver references. Two ledger formula variants reflect guarded premium calculations. Cash-funded issuance, missing inputs, scenario changes and price and capture roots were tested. Ignore outputs whenever the gate reports REVIEW or FAIL, including intentionally invalid negative discount rates.')
page('Risk and publication review','Scenario behavior   /   Coverage limits')
note('Stress tests','28 deterministic cases and 140 annual records were rebuilt. No synergy produces -€991m NPV. The severe contraction gives -€2,368m, 4.66x minimum interest cover and 1.62x peak leverage. Operating upside produces +€407m. Named scenarios carry no probability weights.')
note('Simulation','Four designs used 100,000 paths each with common random numbers. The central frequency of positive NPV is 12.14%. Mean NPV is -€646m and average loss in the worst 5% is €1,595m. All 100,000 central NPVs matched the original engine within 1e-7. Alternative designs span 5.72% to 19.20% positive NPV. These subjective distributions omit some named shocks.')
note('Publications and dashboard','Regenerated a 29-page research paper, two-page board memo, one-page portfolio and 18-slide presentation. Reviewed rendered contact sheets. Tests replayed ten editable chart datasets and selected tables. Streamlit AppTest exercised controls, scenarios and exports. No independent hosted browser or device matrix was tested.')
note('Remaining limitations','END_INVENTORY.csv records file-level checks. Python syntax and targeted behavioral tests do not prove every branch. Document scans do not verify every sentence or citation. Source custody, separate retained earnings and historical borrowing components, alternative peer definitions and exact grant settlement remain limitations. No assumption was changed to obtain a pass.')
note('Reproduction and interpretation','Use python -m validation.validation_engine --excel from the project root with desktop Excel. See MODEL_VALIDATION_REPORT.md for module counts, RECONCILIATION_REPORT.md for formulas and review questions, and Stress_Testing_Report.pdf for scenario definitions. The end-to-end review is a dated snapshot. Rebuild after any change.')
for start in range(0,9,3):
    page('Correction register   /   '+str(1+start//3),'Finding   /   Evidence   /   Disposition')
    for j,(severity,title,where,cause,effect,advice,fix,test) in enumerate(issues[start:start+3],start+1):
        note(f'{j:02}   {severity.upper()}   /   {title}', '\n'.join(a+'    '+b for a,b in zip(['Location','Root cause','Financial impact','Recommendation','Implemented','Verification'],[where,cause,effect,advice,fix,test])))
md=['# Capgemini–WNS | End-to-end validation report','17 December 2026 · Independent educational project']
c=Canvas(str(R/'FINAL_QA_REPORT.pdf'),pagesize=(612,792))
c.setTitle('Capgemini–WNS | End-to-end validation report')
def txt(x,y,s,n,b=False,color='#14334E'):
    c.setFont('Helvetica-Bold' if b else 'Helvetica',n);c.setFillColor(HexColor(color));c.drawString(x,792-y,s)
for i,(title,sub,blocks) in enumerate(pages,1):
    md.extend(['## '+title,sub])
    txt(40,39,'CAPGEMINI   /   WNS      •      MODEL VALIDATION',10,True)
    txt(459,39,'17 DECEMBER 2026',9,True,'#13716B')
    txt(40,79,title,22,True);txt(40,101,sub,10,False,'#49677B')
    y=137
    for h,t in blocks:
        md+=['### '+h,t.replace('\n','  \n')]
        txt(40,y,h,11.6,True,'#A74438' if 'OPEN.' in t else '#10685E');y+=19
        for part in t.splitlines():
            for l in simpleSplit(part,'Helvetica',10.1,531):
                txt(40,y,l,10.1);y+=13.6
        y+=24
    assert y<778,(i,y)
    txt(40,766,'TECHNICAL QA     /     EDUCATIONAL USE     /     NO ASSURANCE OPINION',8,True,'#49677B')
    txt(547,766,f'{i} / 6',9,True);c.showPage()
c.save()
(R/'FINAL_QA_REPORT.md').write_text('\n\n'.join(md)+'\n',encoding='utf8')
