"""Build the research package from the verified project root."""
import re
from pathlib import Path
import pandas as pd
import numpy as np
from src.retrospective import verify
from src.risk import V as v
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
verify()
O=Path('release')
O.mkdir(exist_ok=True)
def read(path):return pd.read_csv(path,index_col=0)
d=read('outputs/valuation/values.csv')
cases=read('outputs/merger/results.csv')
r=read('outputs/risk/summary.csv')
t=read('outputs/risk/tornado.csv')
h=pd.read_csv('outputs/statements.csv')
peers=pd.read_csv('outputs/relative/statistics.csv')
f=pd.read_csv('outputs/valuation/forecast.csv').query("case=='Base'")
q=pd.read_csv('data/post/facts.csv').set_index('metric').value
scope_note='Personal corporate finance research. The valuation uses information available on 7 July 2025. Subsequent disclosures are reviewed separately. Estimates depend on the stated assumptions.'
def para(name,*ids):
    lines=Path('docs/'+name+'.md').read_text(encoding='utf8').splitlines()
    ans=[]
    for i in ids:
        a=re.sub(r'^\d+\. |^- ','',lines[i]).replace('**','')
        a=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',a)
        a=a.replace('Phase 3','standalone').replace('Phase 5','merger').replace('vs.','versus').replace(' ;','.')
        ans.append(a)
    return ans
def fmt(x):return f'{x:,.2f}'.replace('-','−')
def rows(header,*a):return [header.split('|')]+[l.split('|') if isinstance(l,str) else l for l in a]
def stream(keys,labels):
    return rows('€m unless shown|2026|2027|2028|2029|2030',*[[label]+[f"{v[k+str(i)]:.2%}" if k in ['acc','post','pre','roic'] else fmt(v[k+str(i)]) for i in range(1,6)] for label,k in zip(labels.split('|'),keys.split())])
def hist(company,unit):
    data=h[h.company==company]
    return rows('FY • '+unit+' m|Revenue|EBIT|Margin|Net profit|FCF',*[[a.end[:4]]+[fmt(z/(1000 if company=='WNS' else 1)) for z in [a.REV,a.EBIT]]+[f'{a.EBIT/a.REV:.2%}']+[fmt(z/(1000 if company=='WNS' else 1)) for z in [a.NI,a.FCF]] for a in data.itertuples()])
def tab(header,mapping):
    return rows(header,*[[label,fmt(v[k])] for label,k in mapping])
pages=[]
def page(tag,title,lead,table,source,*paras):
    pages.append((tag,title,lead,table,source,paras))
npvs=rows('Merger case|NPV • €m|Price limit • $|EPS 2026¹|EPS 2027²',*[[name,fmt(a.npv),fmt(a.maxprice),f'{a.g26:.2%}',f'{a.g27:.2%}'] for name,a in cases.iterrows()])
bridge=rows('Buyer cash flows at 7 July 2025|Present value • €m',*[[n,fmt(v[k]*s)] for n,k,s in [('Standalone equity after interim adjustment','stand',1),('Upfront purchase consideration','paidpv',-1),('Incremental operating benefits','benefits',1),('Fees','fees',-1),('Integration and deferred awards','implementation',-1),('Buyer NPV','npv',1)]])
page('Decision','Executive summary',f'The midpoint supports ${v["maxprice"]:.2f} a share. Paying $76.50 leaves Capgemini shareholders with an estimated €{abs(v["npv"]):.2f}m shortfall.',npvs,'Merger ledger and Economics. ¹ Normalized before benefits. ² Normalized including benefits.',
'The central question is how much of the combined value reaches the buyer. WNS owners would receive cash. Capgemini shareholders would retain the task of delivering cross-sales, protecting existing contracts and converting cost reductions into cash. Even the top of management’s announced benefit range leaves a €220.14m gap under the standalone base case.',
f'There is a credible counterargument. The two closest listed companies imply $80.67 per share on EBITDA and the upside DCF reaches $80.24. Both rely on premium economics. A wider five-company median gives $52.96, close to the ${d.loc["Base","price"]:.2f} standalone DCF. The investment case turns on which level of operating performance WNS can sustain.',
'The independent recommendation at announcement is to seek a lower price or require evidence of additional cash flow. Later results show immediate revenue contribution and a larger combined commercial pipeline. They leave the acquisition’s lifetime economic return unresolved.')
page('Research design','The question and the evidence','Would Capgemini shareholders be wealthier if the company bought WNS at the announced terms or continued without it?',rows('Test|Measure|Evidence boundary','Standalone value|Unlevered cash flows|Before 7 July 2025','Purchase premium|Offer versus close|3 July US session','Buyer economics|Incremental NPV|7 July terms','Earnings|With versus without WNS|Same fiscal year','Retrospective|Observed scope and timing|15 December 2026'),'A07, QUOTE and the frozen model manifest. Dates refer to public availability.',
'Five related questions guide the study. What could WNS earn independently? How much incremental profit would justify the price? How do growth, margins, financing and execution change that result? Can EPS improve while value falls? Which subsequent observations distinguish these possibilities?',
'The unit of analysis is the wealth of existing Capgemini shareholders conditional on closing. A decision to walk away preserves the capital that would have been committed. The alternative is not modeled as a second hypothetical acquisition. The cost of capital represents the required return on comparable risk.',
'The valuation uses the last completed market sessions and the July 7 transaction documents. A separate evidence register holds later publications, even where their financial periods ended before announcement. Eighty file hashes identify the original research snapshot. This prevents the revised purchase allocation from leaking into an apparently prescient forecast.')
page('Transaction','What the premium measures','The $11.12 premium over the last close is a market observation. It answers a different question from the value of the business in the buyer’s hands.',rows('Benchmark|Price or premium|Interpretation','July 3 closing price|$65.38|Unaffected session proxy','Cash offer|$76.50|Per ordinary share','Spot premium|17.01%|Offer divided by close less one','30-day VWAP premium|27%|Issuer comparison','90-day VWAP premium|28%|Issuer comparison',f'Standalone base|${d.loc["Base","price"]:.2f}|Analyst DCF proxy'),'A07, SEC, AGR §3.2(a), QUOTE. VWAP means volume-weighted average price.',
'Capgemini proposed a cash acquisition through a Jersey scheme of arrangement. Shareholders would surrender future operating upside for a contractual payment, subject to closing. The buyer would own the residual upside and bear the downside from disruption. The last quoted close can embed rumors and market-wide moves. Longer windows answer how the proposal compares with earlier trading.',
'The quoted premium is smaller than the gap to the standalone base case because the stock already traded above that estimate. Applying a second percentage control premium to a DCF that already includes all identified operating improvements would risk counting the same benefit twice.',
'The board should evaluate whether the cash flows it can retain cover the purchase payment, employee obligations and execution costs. The price test later in this paper explicitly values each of these items.')
page('Industry','The opportunity in business process services','Automation can increase output per employee while reducing the number of hours a client is prepared to buy. Contract design determines which party keeps the gain.',rows('Operating channel|Potential upside|Evidence needed','Insurance workflows|Faster claims processing|Accuracy and unit price','Analytics|Larger account scope|Signed incremental volume','Delivery network|Fewer duplicate roles|Retention and exit costs','Automation|Lower unit costs|Client repricing terms'),'A07, I10, W25 and FY26 guidance G24. Operating channels are analytical hypotheses.',
'WNS brought domain expertise in outsourced processes. Capgemini could add systems integration, data engineering and access to larger technology budgets. Selling an integrated offering could reduce handoffs between consultants and operations teams. The economic benefit depends on renewal terms and who owns the productivity improvement.',
'ISG reported a 39% year-on-year decline in large global BPO annual contract value in the first quarter of 2025. That indicator concerns awards, with timing affected by large contracts. It cannot be applied mechanically to WNS revenue. WNS repair-net revenue also fell in FY25 after several years of expansion.',
'The base case therefore leaves automation gains inside a modest margin recovery. Only additional client work that depends on the combination enters the separate sales synergy schedule. Incremental delivery effort is deducted through the contribution margin. This distinction limits overlap with standalone growth.')
page('Literature','How prior research changes the test','A buyer can create value in the combined business and still transfer most of it to the seller through the negotiated price.',rows('Research lens|Application in this study','Damodaran on synergy [L1]|Price incremental cash flows and their timing','Moeller and colleagues [L2]|Measure returns to acquiring shareholders','Relative valuation [L3]|Match claims and control for growth differences','Cross-border research [L4]|Separate operating and translation exposures'),'L1–L4 in the references. The cited studies supply methods and context, not transaction probabilities.',
'Damodaran’s synergy framework compares combined value with the two firms valued separately. Applied here, a proposed capability must change sales, costs, investment or risk to enter the valuation. A contract pipeline supplies evidence of opportunity. The forecast needs a path from opportunity to after-tax cash.',
'Moeller, Schlingemann and Stulz document losses to acquiring shareholders in their merger-wave sample. Their announcement returns measure a market revision in expectations, while this paper discounts projected cash flows. Neither their historical averages nor their US sample determine WNS’s success probability.',
'Relative pricing adds a market check. A high multiple may reflect expected growth and profitability that a slower-growing company cannot reproduce. Cross-border acquisition research also motivates explicit attention to currency and institutional setting. The model values dollar operating flows first and converts equity once. It makes no empirical claim about a generic international acquisition premium.')
page('Method','Accounting and currency alignment','The model preserves the original reporting units before converting cash flows into a common valuation currency.',rows('Item|Standalone convention|Combination convention','Year end|WNS March|Capgemini December','Money|Nominal USD millions|Nominal EUR millions','Sales|Net growth plus repairs|Gross consolidation','Leases|Operating rent retained|Depreciation and interest','Awards|Diluted proxy|Contractual gross exposure','FX|No translation|1.1767 USD per EUR'),'W25, CG24, FX and AGR. Calendar, Earnings and Balance worksheets.',
'For each calendar year the forecast combines one quarter of the March year ending within it and three quarters of the following March year. The calculation uses full-year equivalents, including the recovery of annual rates from the initial discounted stub. It assumes activity is spread evenly across quarters. That convention is less defensible for seasonal integration expenses, which follow a separate schedule.',
'WNS reported under IFRS in the first three historical observations and US GAAP in the last two. The model preserves those series and flags the break. The merger proxy reclassifies operating lease expense into a depreciation component and a financing component without changing modeled pretax income. It cannot recreate contract-level IFRS accounting.',
'The July 4 ECB reference rate is held constant. A stronger dollar raises the euro cost of consideration and the translated value of WNS. Translating only one side would exaggerate the impact. Euro benefit streams have their own discount rate.')
page('History','WNS recovered margin as sales softened','FY25 gross revenue fell slightly while operating income recovered. Repair-net sales show a sharper decline.',hist('WNS','USD'),'H_WNS and H_Evidence. March years. USD thousands divided by 1,000. FCF deducts reported investment spending.',
'Revenue excluding repair payments rose from $868.7m in FY21 to $1,265.5m in FY25, a 9.86% compound annual rate. It peaked at $1,284.3m in FY24. The last year therefore shows a 1.46% contraction. Repair payments pass through the business, so gross growth alone can misstate client demand.',
'FY24 included a $30.882m intangible impairment. Adding only that item back would put the FY24 operating margin near 12.98%. Against that diagnostic the rise to 13.34% in FY25 looks smaller than the statutory comparison suggests. The DCF starts at 13% to avoid treating the entire reported rebound as recurring productivity.',
'FY25 cash generation remained below FY21 despite higher revenue. A buyer relying on margin improvements should also monitor collection periods, technology spending and working capital. The sales forecast therefore carries explicit requirements for additional investment.')
page('History','Capgemini entered the deal after a slower year','The buyer’s revenue declined in 2024. The board needed to distinguish purchased growth from improvement in its existing operations.',hist('Capgemini','EUR'),'H_Capgemini and CG24. December years. Net profit includes noncontrolling interests. Historical FCF uses a common cash-flow definition.',
'The buyer generated €2,211m of operating cash flow after the historical investment deduction in 2024. That measure differs from the issuer’s organic free cash flow. The cash deployment proposal competes with capital returns and investment in the existing business. The transaction model charges the yield forgone on deployed cash when computing EPS.',
'The buyer forecast holds 2025 sales flat and uses a 13.4% operating margin before other operating items. From 2026 the analyst assumes 3% annual revenue growth. Distinguishing operating margin from statutory operating profit matters because acquisition accounting and restructuring can materially change the latter.',
'The buyer-only forecast supplies the EPS denominator. A comparison against the previous year would also capture organic growth, financing and changes in the share count. Those effects can be larger than the incremental earnings from WNS.')
page('Standalone DCF','From sales to unlevered cash flow','FY26 starts with management’s repair-net guidance midpoint. The explicit projection then assumes 5% annual growth and a gradual rise in EBIT margin to 14%.',rows('March year|Revenue|EBIT|Capex|ΔWC|FCFF',*[[str(a.end)[:4]+(' stub' if a.fraction<1 else '')]+[fmt(z) for z in [a.revenue,a.ebit,a.capex,a.delta_wc,a.fcff]] for a in f.itertuples()]),'USD m. D_Base and G24. Stub covers 267 days. ΔWC is incremental operating working capital.',
'The midpoint of the $1,352m to $1,404m net guidance range is $1,378m. Adding $49.442m of assumed repair pass-through produces the annual gross starting point. Only cash earned after July 7 receives a present value in the initial period. The elapsed portion enters the equity bridge through a separate cash roll.',
'Free cash flow equals EBIT after normalized operating tax plus depreciation and amortization, less capital spending and additional working capital. The base uses 21% tax, 4% depreciation and 4.2% capex as shares of gross revenue. Each additional dollar of sales absorbs twelve cents of working capital.',
'This formulation charges for reinvestment before distributing cash to investors. Interest is excluded because financing risk is captured in the weighted cost of capital. Subtracting interest in operating free cash flow would charge twice for debt.')
page('Capital costs','The required return on dollar cash flows','The 8.49% base WACC reflects a service-heavy exposure and modest financial leverage. The exact equity premium at announcement remains a source of uncertainty.',rows('Parameter|Value|Basis','Risk-free rate|4.35%|US Treasury 10-year yield','Equity risk premium|4.33%|January implied premium','Unlevered beta|0.971|70% services and 30% technology','Levered beta|1.038|8% debt weight and 21% tax','Cost of equity|8.84%|CAPM','Pretax debt cost|5.60%|Treasury plus 125 bp','Weighted cost of capital|8.49%|92% equity and 8% debt'),'T03, E17, B25 and W25 Note 13. See D_Drivers for unrounded calculations.',
'The industry approach blends unlevered betas of 0.92 for business and consumer services and 1.09 for computer services. The blend represents an analytical view of business exposure. Reintroducing leverage multiplies asset beta by one plus after-tax debt divided by equity.',
'CAPM adds beta times the equity risk premium to the risk-free rate. WACC weights that result with the after-tax borrowing rate. The 8% target debt share approximates a market-capitalization cross-check based on March awards and gross borrowings. The borrowing spread is synthetic and differs from the actual floating loan terms.',
'The July 3 Treasury observation and January premium have different vintages. Raising the premium by one percentage point reduces standalone value to approximately $46.01. A lower subsequent borrowing coupon for Capgemini would not establish a lower required return for WNS operations.')
page('Standalone DCF','Terminal economics drive the valuation','The base perpetuity contributes about 72% of enterprise value. The offer falls between the base and upside cases.',rows('Case|WACC|Enterprise $m|Equity $m|DCF $|Exit $',*[[k,f'{a.wacc:.2%}',fmt(a.ev),fmt(a.equity),fmt(a.price),fmt(a.exit_price)] for k,a in d.iterrows()]),'D_Value and D_Base. DCF and exit columns are USD per diluted proxy share.',
'The base perpetuity grows after-tax operating income by 2.5% and reinvests growth divided by a 15% terminal return on invested capital. Dividing the next sustainable cash flow by WACC less growth gives the value at March 2031. Both the discount rate and the return on reinvestment must exceed growth.',
f'Explicit cash flows contribute $695.85m and the discounted terminal value contributes $1,787.32m. The bridge adds $12.49m after the cash reserve, liquid investments, debt, contingent claims and interim roll. Dividing equity by 46.831409m proxy claims gives ${d.loc["Base","price"]:.2f}. The 10× exit check values the same operating forecast at $58.68.',
'The upside case reaches $80.24 using 8% growth, a 16.5% ending operating margin and more efficient reinvestment. It offers a defensible route above the bid if diligence supports several favorable conditions together. That joint assumption deserves stronger evidence than a single optimistic terminal multiple.')
grid=pd.read_csv('outputs/valuation/sensitivity.csv').query("axis=='discount'").pivot(index='row',columns='column',values='price')
page('Reverse DCF','What the offer requires of WNS','Holding the remaining base assumptions fixed, WNS needs either 14.81% net sales growth or a 20.98% terminal EBIT margin to support the bid on its own.',rows('WACC / g|'+ '|'.join(f'{c:.1%}' for c in grid.columns),*[[f'{i:.2%}']+[fmt(z) for z in line] for i,line in grid.iterrows()]),'D_Sensitivity and D_Calculations. Cells show USD per proxy share. Growth runs across columns.',
'The reverse DCF starts with the offered equity value on the standalone share basis and reverses the bridge to find the required enterprise value. A numerical search changes one driver until the per-share error is zero. The implied growth and margin are alternative solutions. Imposing both at once would ask the business to exceed the price.',
'The growth solution exceeds the four-year historical net sales CAGR. The margin solution requires a larger improvement than even the upside operating case. Neither test excludes a combination of smaller changes in growth, profitability and risk.',
'The valuation surface shows a different path to a higher price. A lower required return increases the value of distant cash flows, especially where the spread over terminal growth narrows. The decision should rest on evidence of durable risk reduction before the board assigns that value to sellers.')
pc=peers[peers.universe=='Core']
px=peers[peers.universe=='Expanded'].set_index('metric')
page('Relative valuation','Peer selection changes the answer','Genpact and EXL have the closest business mix. Their observed EBITDA multiples imply a range from $52.96 to $108.37 per WNS share.',rows('Metric|Core median|Core $|Wider median|Wider $',*[[a.metric,fmt(a.Median)+'×' if a.metric!='FCF yield' else f'{a.Median:.2%}',fmt(a.mid),fmt(px.loc[a.metric,'Median'])+'×' if a.metric!='FCF yield' else f"{px.loc[a.metric,'Median']:.2%}",fmt(px.loc[a.metric,'mid'])] for a in pc.itertuples()]),'R_Trading, R_Screen, R_Prices and R_Statistics. Latest available financials and July 3 US closes.',
'Genpact combines digital operations with data and technology. EXL offers similar services at a scale closer to WNS. Its 14.8% interim growth makes its multiple demanding for a company with declining recent repair-net sales. With two peers the median is simply their midpoint. Neither company traded at that midpoint.',
'The wider set adds ibex, Concentrix and Cognizant, trading some comparability for breadth. Accenture’s consulting exposure and Infosys’s consolidated technology operations make both poor direct proxies. TTEC remains visible for context and is excluded from the statistics.',
'Trading EV equals equity plus borrowings and minority interests less cash and liquid investments. EBITDA excludes no additional stock expense. The trading bridge uses March net cash, while the DCF reserves operating cash and includes an interim roll. The July 2 check moves the core EBITDA result to $79.44. Selection matters more than that one-day change.')
page('Control transactions','Precedent deals offer limited support','The four observations with usable trailing or forward groupings give a wide range. Different EBITDA definitions limit the precision of a control premium estimate.',rows('Target|Announcement|Basis|EV / EBITDA|WNS $','Sykes|Jun 2021|Trailing|10.3×|51.47','OneLink|Jul 2021|Trailing|14.8×|73.76','Health Advocate|Oct 2020|Estimated|13.5×|Excluded','Webhelp|Mar 2023|Forward|9.6×|50.18','Majorel|Apr 2023|Forward|8.3×|43.44'),'R_Deals, JPM, WH and TP. Health Advocate is shown for context and excluded from grouped statistics.',
'Adjusted earnings make a mechanical transfer risky. The Sykes reference excludes share compensation. Restoring $37.542m to the WNS denominator for that cross-check lifts the indication to $59.72 from $51.47. Other adjustment differences may remain. A ratio can be verifiable while the transfer to WNS remains uncertain.',
'The forward pair uses a full FY26 denominator, including the elapsed portion of the year. Using a discounted stub as if it were a full operating year would distort the result. The forecast multiple midpoint is 8.95×. The two trailing observations center at 12.55×.',
'Control transactions may already reflect synergies expected by other buyers. Adding a generic control premium or a second full synergy allowance to these prices could overstate WNS’s value. Treat the deals as a plausibility check on the bid.')
page('Consideration','Which claims does the buyer pay for','The announcement’s rounded $3.3bn securities figure is close to the ordinary share calculation. Gross award exposure increases the maximum claims estimate.',tab('Claims and obligations|USD m',[('Ordinary shares at offer','basicusd'),('Gross employee award exposure','rsu'),('Maximum diluted consideration','fdusd'),('March net financial debt','netdebt'),('Enterprise value on gross basis','evfd'),('Service dependent payments','defer')]),'AGR §3.2(a), SEC Item 1.01, W25 and Deal. Amounts represent exposures under stated assumptions.',
'The agreement identifies 42.893906m ordinary shares, 1.160368m vested but unexercised units and up to 1.973649m unvested units. The ungranted reserve is excluded. The maximum total is 46.027923m claims. The earlier standalone proxy used March share and award information. Using the same denominator for both purposes would conceal the date change.',
'The model assumes the required acknowledgments for acceleration of 20% of unvested awards. The balance follows an illustrative three-year service schedule. The valuation counts the upfront and deferred components once each. The maximum gross number is therefore different from the amount funded on the closing date.',
'Gross March borrowings and the full award estimate exceed the rounded $400m disclosure by about $83m. The scope and timing are unresolved. The analyst also estimates $46m interim cash use for changes in shares. Removing that estimate improves buyer NPV to −€291.22m.')
page('Financing','Cash and debt at the assumed closing','The financing schedule reserves €1bn of buyer cash for the acquisition and borrows the balance of the modeled uses.',tab('Sources and uses|EUR m',[('Immediate consideration','cost'),('Retirement of WNS debt','refi'),('Transaction fees','tfee'),('Total acquisition uses','uses'),('Existing cash','cashuse'),('New borrowing','draw'),('Total acquisition sources','sources')]),'A07 financing section and Deal. Funding terms beyond the announced facility are analyst assumptions.',
'Capgemini had secured a €4bn bridge. Its scope also covered replacement of an €800m June bond. Adding that refinancing to both sides gives €3,931.64m of program uses and sources. The replacement bond would also be required without the deal, so its full face amount cannot be treated as an incremental acquisition cost.',
'The forecast applies a 3.75% coupon to beginning acquisition debt. It charges 2.25% of cash consumed as foregone interest. The modeled mandatory payment is 10% of original principal per year, capped at the outstanding amount. Half the remaining eligible cash can accelerate repayment above a €1,200m liquidity floor.',
'Borrowing can improve EPS if additional earnings exceed funding costs. The unlevered cash flow comparison already prices operating risk. Subtracting acquisition interest from those cash flows as well would penalize the same financing choice twice.')
page('Operating benefits','The profit behind the sales target','At the midpoint, €120m of recurring cross-sales earns €36m of operating profit. Adding €60m of savings produces €96m of annual pretax benefit.',stream('avgrev contrib avgcost syn integration after','Cross-sales|Contribution|Savings|Synergy EBIT|Integration|After tax and WC'),'A07, Benefits and Control. Expenses are shown as positive uses. Last row excludes integration and awards.',
'Management’s €100–140m revenue and €50–70m cost ranges describe annual rates at the end of 2027. The model recognizes average annual rates. Sales reach 30% of the target at end-2026 and savings reach 50%. Both reach 100% by end-2027. This produces €68.4m of 2027 EBIT versus €96m at exit.',
'The 30% contribution assumption allows for delivery costs and maintenance. A 28% buyer tax rate and working capital equal to 12% of additional recognized sales reduce cash conversion. The analyst allocates €120m of integration expense over three years in a 60/30/10 split. That budget is separate from service awards.',
'Operating cash benefits are discounted at 9% in euros. The first five years contribute €182.44m. The flat perpetuity contributes €478.60m. Ending benefits after 2035 instead reduces NPV to −€641.37m, making customer retention a central diligence issue.')
page('Merger model','Accounting earnings and cash diverge','The model clears both normalized EPS expectations while reported earnings per share fall in the first two years.',stream('sales ebit free acc pre post','Group revenue|Group EBIT|Free cash¹|Reported EPS Δ|Pre-benefit Δ|Post-benefit Δ'),'Earnings and Cashflow. ¹ After leases and net interest. Pre and post rows compare normalized EPS with the buyer alone.',
'At the assumed closing the model assigns €1,031.13m to new intangibles. The €257.78m deferred tax liability reflects an assumed lack of tax basis uplift. Net identifiable assets of €1,184.67m leave goodwill of €1,705.06m. These allocations are illustrative. They were fixed before reviewing later statements.',
'Customer relationships, technology and brand are amortized over twelve, five and three years respectively. Year-one incremental expense is €122.32m, with a €30.58m deferred tax reversal. Integration costs and service awards create further differences between statutory profit and management-style earnings.',
'Normalized EPS adjusts for specified items using the buyer’s historical definition as a proxy. The denominator is buyer-only normalized EPS for the same period. No shares are issued to sellers. The 2026 test removes benefits and the 2027 test includes them. EPS never deducts an explicit charge for all equity capital committed.')
page('Capital structure','Debt capacity does not settle the price','The modeled loan is repaid by 2030. The debt sweep depends on group cash generation and the policy for capital returns.',stream('loan interest net lev cover roic','Loan balance|New interest|Net debt|Leverage ×|Coverage ×|Group ROIC'),'Funding, Balance and Checks. Leverage uses net debt over the EBITDA proxy. Coverage uses EBIT over interest.',
'The opening balance sheet eliminates the target’s book equity and pre-existing goodwill, recognizes identified fair values, and adds acquisition debt. Each forecast year rolls forward earnings and distributions, cash, lease balances and the remaining intangible assets. Cash used to retire debt reduces both assets and liabilities.',
'The liquidity floor can constrain voluntary repayment even when the annual profit looks adequate. Annual interest uses the opening principal to avoid assuming that a year-end sweep reduces interest already incurred. This simplification can overstate interest if debt amortizes earlier.',
'Group ROIC divides after-tax operating income by average invested capital. The group return reflects legacy operations as well as WNS. Comparing that euro return directly with the standalone dollar WACC would mix businesses and currencies. The incremental NPV test is the better guide to the acquisition decision.')
page('Buyer value','The bridge to a defensible price','The midpoint produces €661.04m of benefits against €991.35m required to cover the economic cost above standalone value.',bridge,'Economics. Minor addition differences reflect rounding. The underlying ledger uses unrounded amounts.',
'Standalone dollar equity less the estimated interim cash adjustment is translated at the July fixing. Certain purchase payments use the 2.25% cash opportunity rate to the assumed payment dates. Benefits have a separate discount rate because customer adoption and cost savings are uncertain.',
f'The maximum price divides net available value by the present cost of a dollar of offer across ordinary shares and awards. The result is ${v["maxprice"]:.2f}. At the offered price, the same timing and profit mix require 149.97% of midpoint benefits, approximately €143.97m annual pretax EBIT. This exceeds the €112m at the upper end using the assumed 30% contribution.',
'Higher contribution alone is insufficient in the tested case. Raising it to 40% leaves NPV at −€247.16m. Substituting only the bull standalone equity value produces +€742.38m, holding merger operating assumptions fixed. This is a valuation sensitivity, not a new integrated forecast.')
page('Risk analysis','How uncertainty enters the model','The simulation uses 100,000 paths for each of four specifications. The central case links twelve uncertain inputs through common demand, execution and funding conditions.',rows('Driver group|Central distribution or limits','Net growth and final EBIT margin|−2% to 12% and 10.5% to 16.5%','Savings and sales capture|25% to 116.67% and 0% to 116.67%','Contribution and integration|15% to 45% and €70m to €220m','Debt coupon and WACC|2.5% to 6% and 7% to 11%','Terminal growth and benefit discount|1% to 3.5% and 7.5% to 12.5%','USD per EUR and benefit delay|1.00 to 1.35 and zero to two years'),'Research assumptions. Risk drivers, latent correlation matrices and seed 20250707. Central continuous laws are triangular.',
'Five historical years do not establish a reliable joint distribution. The modes reflect the deterministic assumptions. Asymmetric ranges allow for failures to capture benefits. A discrete delay of zero, one or two years receives 60%, 30% and 10% probability. Spending remains front-loaded even when delivery slips.',
'A Gaussian copula maps correlated normal draws to marginal quantiles. Higher demand supports growth and profitability. Good execution improves capture and lowers both cost and delay. Funding pressure raises financing and discount rates. FX is independent. The bounds keep terminal growth below both WACC and return on reinvestment.',
'Each case uses the same random innovations. The independent case removes shared factors. The stress case intensifies joint movement in both directions. Uniform continuous inputs test sensitivity to the triangular peaks. These choices are judgments subject to model risk.')
page('Risk analysis','Positive NPV is uncommon under the chosen priors','The central model generates gains on 12,140 paths. The worst 5% lose €1,594.84m on average.',rows('Specification|P(gain)|Mean €m|P5 €m|P95 €m',*[[k,f'{a.positive:.2%}',fmt(a['mean']),fmt(a.p05),fmt(a.p95)] for k,a in r.iterrows()]),'Risk summary and convergence series. P5 and P95 denote quantiles. Cases are conditional on closing.',
'The central median is −€692.93m. Among value-destroying paths, mean loss is €781.05m. Strong dependence increases the chance of a favorable combination but also deepens severe losses. The average of the worst 5% reaches €1,799.71m under stress. Higher upside frequency does not imply less downside exposure.',
'Both EPS expectations are met on 35,067 paths. Of those, 25,537 still have negative NPV. About 72.8% of paths that clear both accounting tests therefore fail the economic test. Peak year-end leverage exceeds 1.25× on 0.77% of central draws. This is an analyst screen, not a borrowing covenant.',
f'Positive NPV frequency moves from 12.13% at 10,000 paths to {r.loc["Central","positive"]:.2%} at 100,000. The final sampling standard error is 0.103 percentage points. Alternative dependence assumptions move the estimate much further. Additional draws cannot fix an implausible distribution or a missing risk.')
page('Retrospective','Closing evidence and revised accounting','Capgemini closed on 17 October 2025. The cash estimate was close, but the June 2026 provisional allocation implies €710.94m more goodwill than modeled.',rows('€m unless marked|Model|Later basis|Difference',*[[k,fmt(a.midpoint),fmt(a.later_basis),fmt(a.later_minus_model)] for k,a in read('data/post/variances.csv').loc[['Takeover cash','Acquisition costs','Total uplift','Net identifiable assets','Goodwill','Annualized amortization proxy']].iterrows()]),'C, A Note 2 and I Note 10. Annualized amortization uses disclosed useful lives and is a calculation, not reported period expense.',
'The seller received the agreed $76.50 per share. Capgemini’s initial allocation showed €2,804m goodwill and €70m identifiable net assets. The June update recognized €691m of customer relationships and €62m of technology. Provisions, net tax changes and other balances absorbed €365m of this €753m increase.',
'The resulting €388m increase in identifiable net assets reduced goodwill by the same amount. It was a reallocation without impairment. The interim report still called the allocation provisional. No final schedule was located through the review cutoff.',
'Customer relationships run for fourteen years and technology for three. Straight-line amortization implies about €70.02m annually. Lower expense can improve reported EPS but does not create equivalent cash savings. Purchase accounting alone cannot validate the original price.')
page('Retrospective','Operating evidence and unresolved attribution','The combined operation grew, but available statements do not isolate the profit that Capgemini earned solely by bringing the companies together.',rows('Observation|Disclosed result|Scope','Revenue after closing|€272m|WNS in FY25','Net result after closing|€20m|WNS in FY25','H1 normalized EPS|€5.29|Group in 2026','June net debt|€6,454m|Group in 2026','Nine-month sales|€18,155m|Group in 2026','FY26 growth guidance|9.0–9.5%|October outlook at constant FX'),'B, A, F, H, I, P, T and S. Observations through 15 December 2026. October guidance is a forecast.',
'Capgemini replaced the bridge with a €4bn multi-purpose bond issue. The reported effective rates imply about 3.13% weighted by face. September bonds incurred €59m of coupons plus €3m of amortized costs in H1 2026. The debt serves multiple purposes. The exact WNS cost cannot be extracted. Net debt rose €1,148m from December, so the deleveraging path needs scrutiny.',
'Group FY26 growth guidance rose from around 6.5–8.5% in February to 9–9.5% in October. Combined Intelligent Business Operations posted double-digit comparable growth. Its €13.3bn H1 pipeline is a commercial indicator. Neither the pipeline nor the broader revenue guidance measures incremental WNS savings.',
'The group’s first-half normalized EPS decline of 11.9% lacks a same-period buyer-only comparison. Group integration costs also include other acquisitions. Neither annual EPS target can yet be scored. The end-2027 benefit run rates remain future tests.')
page('Investment conclusion','What would justify the negotiated terms','The board should require a stronger case for WNS’s standalone economics or negotiate below the modeled zero-surplus price.',rows('One input varied|NPV span • €m',*[[label,fmt(abs(t.loc[k,'P90']-t.loc[k,'P10']))] for k,label in [('wacc','Standalone WACC'),('growth','Net sales growth'),('margin','Terminal EBIT margin'),('savecap','Savings capture'),('hurdle','Benefit discount rate')]]),'Tornado analysis. Each span compares the 10th and 90th input percentiles holding other drivers fixed.',
'The most valuable diligence would establish sustainable margin and retention at major accounts. Review signed work, renewal dates, implementation obligations and pricing concessions. Ask which planned improvements the target could achieve alone. Credit only incremental benefits to the combination.',
f'The main countercase is that WNS can deliver the higher value implied by EXL-like growth. That would reduce the premium requiring synergy support. The risk is paying today for favorable assumptions across several drivers before the commercial evidence exists. The ${v["maxprice"]:.2f} ceiling gives the buyer no modeled surplus at all.',
'The research cannot identify a realized acquisition return from group disclosures. Other limitations include mixed historical accounting standards, a dated risk premium, uncertain award settlement, constant translation and subjective dependence. The later evidence supports commercial execution. It leaves the cash return on the premium unresolved.')

navy,teal,ink,slate='112F4C','006D67','1B3042','496477'
def color(c):return RGBColor.from_string(c)
def line(doc,txt,size=11.5,col=ink,bold=False,after=9,before=0,style=None):
    p=doc.add_paragraph(style=style)
    pf=p.paragraph_format
    pf.space_after=Pt(after);pf.space_before=Pt(before);pf.line_spacing=1.24 if size==11.5 else 1.12
    rr=p.add_run(txt)
    rr.font.name='Calibri';rr.font.size=Pt(size);rr.bold=bold;rr.font.color.rgb=color(col)
    return p
def title(doc,txt):line(doc,txt,23,navy,True,11,style='Heading 1')
def kicker(doc,txt):line(doc,txt.upper(),10,teal,True,8)
def start(label,stamp):
    doc=Document()
    for border in doc.styles['Title'].element.xpath('.//w:pBdr'):
        border.getparent().remove(border)
    doc.core_properties.author='Corporate Finance Research'
    doc.core_properties.title=label
    sec=doc.sections[0]
    sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
    sec.left_margin=sec.right_margin=Inches(.84)
    sec.top_margin=Inches(.93);sec.bottom_margin=Inches(.86)
    for a,txt in [(sec.header,label.upper()+'     /     CAPGEMINI AND WNS'),(sec.footer,stamp)]:
        p=a.paragraphs[0];run=p.add_run(txt);run.font.size=Pt(9);run.bold=True;run.font.color.rgb=color(slate)
    rr=p.add_run('      /      ');rr.font.size=Pt(9)
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');p._p.append(field)
    return doc
def display(doc,tab):
    n=len(tab[0])
    widths={2:[.55,.45],3:[.335,.285,.38],4:[.39,.20,.22,.19],5:[.26,.19,.19,.18,.18],6:[.25]+[.15]*5}[n]
    table=doc.add_table(rows=0,cols=n);table.autofit=False
    for j,x in enumerate(widths):table.columns[j].width=Inches(6.59*x)
    for i,a in enumerate(tab):
        cells=table.add_row().cells
        for j,txt in enumerate(a):
            c=cells[j];c.width=Inches(6.59*widths[j])
            p=c.paragraphs[0];pf=p.paragraph_format
            pf.space_before=pf.space_after=Pt(4);pf.line_spacing=1.03
            if j and n>=4 or (n==2 and j and len(str(txt))<17):p.alignment=Align.RIGHT
            run=p.add_run(str(txt));run.font.name='Calibri';run.font.size=Pt(10 if n>4 else 10.5)
            run.bold=i==0 or j==0;run.font.color.rgb=color('FFFFFF' if i==0 else navy)
            fill=OxmlElement('w:shd');fill.set(qn('w:fill'),navy if not i else 'EBF1F5' if i%2 else 'F6F8FA')
            c._tc.get_or_add_tcPr().append(fill)
def exhibit(doc,tab,note):
    display(doc,tab);line(doc,note,9,slate,False,13,6)
def link(doc,txt,url):
    p=line(doc,'',10,after=4)
    a=OxmlElement('w:hyperlink');a.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
    run=p.add_run(txt);run.font.size=Pt(10.5);run.font.color.rgb=color(teal);run.underline=True
    a.append(run._r);p._p.append(a)
def paper():
    doc=start('Independent financial research','VALUATION   07 JUL 2025       /       EVIDENCE   15 DEC 2026')
    kicker(doc,'Corporate finance     /     Acquisitions')
    line(doc,'Beyond the Acquisition Price',31,'000000',True,10,24,'Title')
    line(doc,'A Quantitative and Strategic Evaluation of Capgemini’s Acquisition of WNS',19,navy,True,23)
    title(doc,'Abstract')
    line(doc,f'Could Capgemini justify $76.50 per share for WNS? This study combines a standalone discounted cash flow model, market benchmarks, acquisition accounting and correlated simulation. It estimates what Capgemini shareholders gain after paying sellers, funding implementation and meeting employee obligations. The base case values WNS at ${d.loc["Base","price"]:.2f} per share and implies a buyer price limit of ${v["maxprice"]:.2f} including modeled benefits.')
    line(doc,f'The acquisition can meet management’s normalized earnings expectations while producing negative net present value. The central simulation assigns a {r.loc["Central","positive"]:.2%} frequency to positive NPV under subjective assumptions. Premium peer valuations offer a credible opposing view. A separate review of subsequent disclosures finds evidence of commercial progress but insufficient data to establish incremental lifetime cash flows.')
    kicker(doc,'Reading guide')
    display(doc,rows('Pages|Analysis','2 to 9|Decision, research design, industry and financial history','10 to 17|Valuation, market comparisons and financing','18 to 23|Merger economics and simulation','24 to 29|Subsequent evidence, conclusion, references and appendix'))
    line(doc,scope_note,9.5,slate,before=14)
    for i,(tag,name,lead,tab,src,paragraphs) in enumerate(pages,1):
        doc.add_page_break();kicker(doc,f'{i:02}    /    {tag}')
        title(doc,name);line(doc,lead,14,teal,True,14)
        line(doc,paragraphs[0]);exhibit(doc,tab,src)
        for a in paragraphs[1:]:line(doc,a)
    doc.add_page_break();kicker(doc,'References    /    announcement vintage')
    title(doc,'Literature and valuation evidence')
    line(doc,'Select a citation to open its source. Workbook source registers identify individual statements, units, market observations and comparable company filings.',10.5)
    for code,name,url in [('L1','A. Damodaran (2005). The Value of Synergy. NYU Stern.','https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/synergy.pdf'),
      ('L2','S. Moeller, F. Schlingemann and R. Stulz (2004). Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave. NBER 10200.','https://www.nber.org/papers/w10200'),
      ('L3','A. Damodaran. Value versus price. NYU Stern, relative valuation, slide 33.','https://pages.stern.nyu.edu/~adamodar/pdfiles/country/valueversuspriceShort.pdf'),
      ('L4','Cross-Border Mergers and Acquisitions (2022). NBER 30597.','https://www.nber.org/papers/w30597')]:link(doc,code+'   '+name,url)
    kicker(doc,'Deal and capital markets')
    for a in pd.read_csv('data/original/merger_evidence.csv').iloc[:6].itertuples():link(doc,f'{a.id}   {a.description} · {a.date}',a.url)
    names=dict(T03='US Treasury, 10-year par yield',E17='Damodaran, Data Update 2, US equity risk premium',B25='NYU Stern industry beta archive',G24='WNS FY25 results and FY26 guidance',I10='ISG Index, global BPO annual contract value',W25='WNS Form 10-K, year ended March 2025')
    for a in pd.read_csv('data/original/valuation_sources.csv').itertuples():
        if a.id in names:link(doc,f'{a.id}   {names[a.id]} · {a.date}',a.url)
    kicker(doc,'Comparables and control transactions')
    for a in pd.read_csv('data/original/relative/sources.csv').itertuples():
        if a.source in ['G1','EXLS1','JPM','WH','TP']:link(doc,f'{a.source}   {a.document} · {a.published}',a.url)
    doc.add_page_break();kicker(doc,'References    /    later publications')
    title(doc,'Retrospective evidence')
    line(doc,'These documents entered only the subsequent review. Source IDs match the expectations matrix. The fiscal period and the publication date are tracked separately.',11)
    for a in pd.read_csv('data/post/sources.csv').sort_values('published').itertuples():
        link(doc,f'{a.id}   {a.published}   {a.document} · {a.locator}',a.url)
    doc.add_page_break();kicker(doc,'Appendices    /    replication')
    title(doc,'How to reproduce the decision')
    line(doc,'Appendix A    Model map',14,teal,True)
    exhibit(doc,rows('Worksheet|Purpose','Decision and Control|Select merger case and inspect price changes','H_WNS and H_Capgemini|Read history in native units','D_Drivers and D_Base|Set standalone assumptions and project cash','D_Sensitivity|Inspect price grids and inverse solutions','R_Summary|Compare peer and deal indications','Calendar and Economics|Trace the calendar conversion and buyer NPV','Checks|Review accounting residuals and data guards'),'The merger case selector changes deal assumptions. The DCF base remains the operating input. Quoted market data stay fixed.')
    line(doc,'Appendix B    Reproduction and falsification',14,teal,True)
    line(doc,'The research repository includes the frozen numerical baseline, data dictionaries, source links and Python engines. Run tests from a clean working copy using the pinned dependencies. The release workbook can be repriced without rewriting the archived model. An altered sensitivity case belongs in a separate copy.')
    line(doc,'Set the offer to the unrounded maximum price. Buyer NPV should become zero. Increase growth in the standalone base column and check that enterprise value, translated forecasts and buyer NPV respond. Switch to Zero in Control to observe buyer economics without operating benefits.')
    line(doc,'For subsequent testing, request incremental contribution by contract, a bridge for realized savings net of displacement, cash implementation outlays and a consistent buyer-only earnings baseline. A future update should report forecast errors separately from any decision to revise the model.')
    doc.save(O/'Research.docx')
def memo():
    doc=start('Investment committee memorandum','INDEPENDENT ADVICE    /    07 JUL 2025    /    ANNOUNCEMENT BASIS')
    kicker(doc,'To the Board of Capgemini SE     /     From independent analyst')
    line(doc,'WNS acquisition decision',24,'000000',True,9,style='Title')
    line(doc,'Seek a lower price. At $76.50 the proposed consideration leaves an estimated €330m shortfall for Capgemini shareholders.',14,teal,True)
    line(doc,'The combination offers a plausible route into larger outsourcing contracts. WNS brings domain processes that our technology and delivery teams could improve. The board should insist on evidence that those improvements produce enough cash for the buyer after the seller has been paid.')
    exhibit(doc,bridge,'Present values at 7 July 2025. Assumed closing on 31 December. Implementation includes service-dependent awards. Amounts are rounded.')
    line(doc,'Price discipline',14,navy,True)
    line(doc,f'The midpoint price ceiling is ${v["maxprice"]:.2f}. At that price the modeled buyer earns zero surplus, so a negotiated price should leave room below it. The $76.50 offer is 17.01% above the July 3 close and $23.21 above standalone intrinsic value. The $3.3bn headline excludes target net debt. Maximum gross award exposure and later service payments require separate treatment.')
    line(doc,'The strongest objection is market evidence. Genpact and EXL imply $80.67 at their midpoint EBITDA multiple. Their individual indications span $52.96 to $108.37. Given the recent decline in WNS repair-net revenue, EXL’s growth economics need independent support. The five-company median gives $52.96.')
    doc.add_page_break();kicker(doc,'Board action    /    diligence priorities')
    title(doc,'Conditions for supporting the price')
    line(doc,'Request a contract-level bridge to €143.97m of recurring pretax benefit or independently verified improvements in standalone cash generation.',14,teal,True)
    exhibit(doc,npvs,'¹ Normalized 2026 before benefits. ² Normalized 2027 including benefits. Low and high apply management’s benefit ranges to analyst economics.')
    line(doc,'Commercial test',13,navy,True)
    line(doc,'At 30% contribution, €120m of annual incremental sales adds €36m to profit. Combined with €60m of savings, this produces €96m at maturity. Even €140m of sales and €70m of savings leave the buyer short. Require named accounts, renewal economics and accountable cost owners. Deduct any existing standalone growth from claimed cross-sales.')
    line(doc,'Funding and downside',13,navy,True)
    line(doc,f'Reserve €1bn of cash and test €2,132m of incremental borrowing at 3.75%. Confirm award obligations and the cost of replacing the bridge. In the central simulation only {r.loc["Central","positive"]:.2%} of paths create value under subjective distributions. A favorable EPS comparison can coexist with overpayment. Obtain independent review of margins and required returns before relying on that probability.')
    line(doc,'If the announced commitments constrain repricing, obtain legal advice on the available options. If completion proceeds, track realized incremental cash, customer retention and integration spend separately from group sales and normalized EPS.')
    line(doc,'Evidence through 7 July only. Joint announcement, agreement §3.2(a), WNS FY25 Form 10-K, Capgemini FY24 accounts and the independent model. Estimates are conditional on the stated assumptions.',9,slate)
    doc.save(O/'Board_memo.docx')
def portfolio():
    doc=start('Portfolio case study','CORPORATE FINANCE     /     PYTHON AND EXCEL     /     2026')
    kicker(doc,'Independent research    /    Mergers and acquisitions')
    line(doc,'What was WNS worth to Capgemini',24,'000000',True,12,style='Title')
    line(doc,'The offer was $76.50 per share. My central question was how much Capgemini could pay while still earning its required return.',15,teal,True)
    content=[
        ('The research problem','I chose this acquisition to explore a tension between accounting and valuation. A buyer can increase earnings per share while paying away the gains from combining two companies. I wanted to know which assumptions would make the premium defensible.'),
        ('The approach','The project links five years of accounts to a discounted cash flow model, peer comparisons and a merger forecast. A Python simulation tests 100,000 paths per specification. A Streamlit application lets readers change the price, financing and operating assumptions. A separate evidence register protects the original valuation from hindsight.'),
        ('The finding',f'The midpoint supports ${v["maxprice"]:.2f} per share and implies buyer NPV of −€{abs(v["npv"]):.2f}m at the offer. The central simulation produces positive NPV on {r.loc["Central","positive"]:.2%} of paths under subjective assumptions. The two closest peers give a stronger valuation, which makes sustainable growth the key diligence question.'),
        ('What changed after closing','WNS contributed revenue immediately. The revised provisional purchase allocation showed materially higher goodwill than the model expected. Combined commercial progress still leaves incremental cash returns unproven.')]
    for k,txt in content:
        line(doc,k,14,navy,True,4,4);line(doc,txt)
    line(doc,'Tools    Python, NumPy, SciPy, pandas, Plotly, Streamlit, Excel and pytest',10,teal,True)
    line(doc,scope_note,9.5,slate)
    doc.save(O/'Portfolio.docx')
    (O/'Portfolio.md').write_text('# What was WNS worth to Capgemini?\n\n'+
        '\n\n'.join('## '+k+'\n\n'+a for k,a in content)+'\n\n**Research disclosure**  '+scope_note+'\n',encoding='utf8')
if __name__=='__main__':paper();memo();portfolio()
