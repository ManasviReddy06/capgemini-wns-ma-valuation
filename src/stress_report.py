"""Vector exhibits from the stored stress run. Requires ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import csv
O=Path('reports/stress')
def read(name):
    with (O/(name+'.csv')).open() as f:return list(csv.reader(f))
D={r[0]:list(map(float,r[1:])) for r in read('scenarios')[1:]}
risk=read('risk')[1:]
navy='#102D49';green='#107264';red='#AE413D';gray='#496178';light='#EDF3F7'
c=Canvas('reports/Stress_Testing_Report.pdf',pagesize=(612,792))
c.setTitle('Capgemini–WNS | Investment committee stress review')
def box(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.rect(x,792-y-h,w,h,stroke=0,fill=1)
def txt(x,y,t,size=10,color=navy,b=False,right=False):
    c.setFillColor(HexColor(color));c.setFont('Helvetica-Bold' if b else 'Helvetica',size)
    (c.drawRightString if right else c.drawString)(x,792-y,str(t))
def page(n,k,title,sub):
    if n>1:c.showPage()
    box(0,0,612,6,green)
    txt(36,36,'CAPGEMINI   /   WNS      •      INVESTMENT COMMITTEE',9,navy,True)
    txt(576,36,k.upper(),9,green,True,True)
    txt(36,78,title,21,navy,True)
    txt(36,101,sub,10,gray)
    box(36,748,540,1,'#CCD9E2')
    txt(36,767,'INDEPENDENT CASE STUDY     /     07 JUL 2025 INFORMATION SET     /     HYPOTHETICAL STRESSES',8,gray)
    txt(576,767,f'{n:02}',9,navy,True,True)
def para(y,title,body):
    txt(36,y,title,12,green,True)
    for j,line in enumerate(simpleSplit(body,'Helvetica',10.4,532)):
        txt(36,y+20+14*j,line,10.4)
def table(y,labels,rows,xs,h=21,size=9):
    for i,row in enumerate([labels]+rows):
        box(36,y+i*h,540,h,navy if not i else light if i%2 else '#FFFFFF')
        for j,(x,s) in enumerate(zip(xs,row)):
            txt(x,y+(i+.67)*h,s,size,'#FFFFFF' if not i else red if str(s).startswith('-') else navy,not i,j>0)
page(1,'Decision','The asking price needs stronger operations','At $76.50, the base case funds the deal but falls short of the required return.')
for i,(k,s) in enumerate([('BASE BUYER NPV','-€330m'),('BREAK-EVEN PRICE','$67.95'),('P(POSITIVE NPV)','12.14%')]):
    x=36+i*182;box(x,130,174,75,light);txt(x+10,151,k,9,gray,True);txt(x+10,188,s,23,red if not i else navy,True)
para(241,'Committee view  /  Seek a lower price or contingent payment','I would decline the unconditional price under these assumptions. The $67.95 ceiling leaves no margin of safety. Tie incremental consideration to retained client revenue and independently measured after-tax savings. Re-underwrite if client contracts demonstrate durable pricing power.')
table(325,['Underwriting case','EV $m','Equity $m','NPV €m','Ceiling $'],[[n,*[f'{D[n][j]:,.0f}' for j in (0,1,2)],f'{D[n][12]:.2f}'] for n in ['Base','High delivery','Operating upside','Recession','Compound downside','Severe contraction']],[43,306,393,480,566],23)
para(525,'What would change the decision?','At €140m recurring sales and €70m savings, with a 30% sales contribution margin, NPV remains negative by €220m. Combine those amounts with 8% annual net sales growth and a 16.5% FY31 EBIT margin and value turns positive by €407m. Ending benefits after 2035 reduces that gain to €44m.')
para(633,'Repayment capacity and valuation answer different questions','The base loan is repaid by 2030. Normalized EPS rises 4.74% before benefits in 2026 and 7.69% after benefits in 2027. Yet modeled 2026 reported EPS falls 5.94%. None of these measures deducts the full economic cost of the premium.')
page(2,'Stress ledger','Client and pricing losses compound quickly','Standalone EV in USD millions. Buyer NPV and remaining loan in EUR millions. All changes are hypothetical.')
rows=[]
for n,v in D.items():
    rows.append([n,f'{v[0]:,.0f}',f'{v[2]:,.0f}',f'{v[4]:.1%}',f'{v[7]:.0f}',f'{v[8]:.2f}',f'{v[9]:.2f}',f'{v[10]:.1%}'])
table(123,['Case','EV','NPV','EPS 27','Loan 30','Cover','Peak','ROIC 26'],rows,[42,214,272,331,393,450,499,568],18,8.5)
para(674,'How to read the ledger','EPS is normalized and includes 2027 benefits. Cover is minimum EBIT / interest. Peak is maximum group net debt / EBITDA. Both use 2026–30 year ends. ROIC is a group return, not an incremental deal return. See Annual for all five years.')
page(3,'Reverse stress','The price requires almost 150% of midpoint','Each threshold changes a single driver. Joint improvements can substitute for one another.')
roots=read('roots')[1:]
notes=['€144m recurring EBIT vs €96m base','Zero buyer NPV per ordinary share','Linear ramp from FY26 at 13%','FY27–31, excluding repair payments','2026 normalized pre-benefit EPS flat','Minimum EBIT / interest of 6x','Loan extinguished by end-2030','Maximum USD standalone discount rate','Implied subsidy, no feasible spend']
table(126,['Test','Threshold','Economic boundary'],[[row[0],f'{float(row[1]):,.2f}' if i in (1,8) else f'{float(row[1]):.2%}',notes[i]] for i,row in enumerate(roots)],[43,268,566],25,9.3)
para(415,'The integration budget cannot close the gap','Removing the €120m budget saves €82.68m after tax and discounting. NPV remains about -€248m. The algebraic break-even of -€359m assumes a subsidy with the same timing and tax treatment. It is outside the feasible domain.')
para(520,'Borrowing limit depends on the objective','At 10.55% the 2026 EPS benefit disappears. A 6x coverage floor binds at 10.61% and full repayment by 2030 fails above 12.16%. The strictest joint screen is 10.55%. These are analytical screens, not covenants or market quotations. No coupon alone rescues operating NPV.')
para(635,'Financing discipline','Interest equals opening acquisition debt times coupon. Mandatory repayment is 10% of original borrowing, capped at outstanding debt. The model sweeps half the remaining surplus subject to a €1.2bn cash floor. A residual loan signals refinancing exposure, not necessarily default.')
page(4,'Tornado','Discount rates dominate the valuation range','Change in acquisition NPV versus base, EUR millions. Each bar spans one input’s low and high endpoints.')
labels=['Net growth','FY31 margin','Savings capture','Sales capture','Contribution','Integration','Coupon','Terminal growth','WACC','Synergy hurdle','USD per EUR','Delay']
ranges=['-2 to 12%','10.5 to 16.5%','25 to 117%','0 to 117%','15 to 45%','€70–220m','2.5 to 6%','1 to 3.5%','7 to 11%','7.5 to 12.5%','1.00 to 1.35','0 to 2 yrs']
bars=sorted([(float(b),float(e),i) for i,(_,b,e) in enumerate(read('tornado')[1:])],key=lambda t:abs(t[0]-t[1]),reverse=True)
for j,(a,b,i) in enumerate(bars):
    y=148+j*35;txt(36,y,labels[i],9,navy,True);txt(36,y+11,ranges[i],8,gray)
    for value in [a,b]:
        if abs(value)<.01:continue
        pos=355+value*.235
        box(min(355,pos),y-9,abs(value)*.235,15,red if value<0 else green)
        txt(pos+(-4 if value<0 else 4),y+2,f'{value:+.0f}',9,navy,False,value<0)
    if a==b:txt(363,y,'0',9,gray)
box(355,125,1,421,navy)
para(590,'The breadth of the range matters','The bars measure exposure to the selected bounds. They do not estimate causal importance or likelihood. A 200 bp WACC shock alone cuts NPV by €528m. A 300 bp coupon shock lowers minimum coverage from 9.35x to 7.51x while operating NPV stays unchanged.')
para(685,'Why separate the two rates?','WACC discounts enterprise cash flow. Charging financing interest again would count financing twice. The funding squeeze combines coupon, WACC, synergy hurdle and FX shocks.')
page(5,'Probability distribution','Losses dominate the central simulation','100,000 conditional draws   /   Acquisition NPV in EUR millions   /   Vertical axis shows share per €100m bin')
vals=[float(t[0]) for t in read('npv')[1:]]
lo=int(min(vals)//100);hi=int(max(vals)//100)+1
bins=[0]*(hi-lo)
for v in vals:bins[int(v//100)-lo]+=1
dx=493/len(bins)
for k in range(0,11,2):
    y=352-k*20;box(72,y,493,.6,'#CBD9E0');txt(65,y+3,str(k)+'%',8,gray,False,True)
for i,f in enumerate(bins):
    h=f/len(vals)*2000;box(72+i*dx,352-h,dx-.6,h,red if i+lo<0 else green)
    if (i+lo)%10==0:txt(72+i*dx-8,369,str((i+lo)*100),8,gray)
box(72-lo*dx,134,1,218,navy)
table(397,['Design','P(gain)','Mean','P05','P95','Tail loss'],[[r[0],f'{float(r[2]):.2%}',*[f'{float(r[j]):,.0f}' for j in [5,7,8,10]]] for r in risk],[43,221,301,383,464,565],22)
para(544,'Conditional downside','Mean loss when negative is €781m. Average loss in the worst 5% is €1,595m. Stronger common shocks increase both the chance of a gain and the size of tail losses. A wider right tail alone cannot justify approval. The uniform design puts more weight near extreme input values.')
para(649,'Where the simulation is optimistic','The central ranges exclude a 5% annual contraction, zero cost capture, a discrete client exit and severe buyer distress. Deterministic stresses cover those gaps separately. No probability has been assigned to the named stress cases.')
page(6,'Sensitivity','Growth and margin must work together','Acquisition NPV in EUR millions. Green cells create value. All other assumptions remain at midpoint.')
for filename,y,title in [('Operating',135,'Annual net growth down the rows   /   FY31 EBIT margin across columns'),('Economics',435,'Common realization down the rows   /   USD offer across columns')]:
    q=read(filename);dx=463/(len(q[0])-1);txt(36,y,title,11,navy,True)
    for j,row in enumerate(q):
        for i,value in enumerate(row):
            if not value:continue
            v=float(value);x=36 if not i else 111+(i-1)*dx
            bg=navy if not i or not j else '#C3E7D9' if v>=0 else '#F2C5BE' if v< -800 else '#FAE6E1'
            box(x,y+15+j*25,73 if not i else dx-1,24,bg)
            label=(f'{v:.0%}' if not i or filename=='Operating' else f'${v:.0f}') if not i or not j else f'{v:,.0f}'
            txt(x+5,y+31+j*25,label,9,'#FFFFFF' if bg==navy else navy)
txt(36,715,'Realization above 100% requires recurring operating benefits beyond the assumed midpoint.',9,gray)
page(7,'Scenario design','How the downside reaches cash flow','The source case remains frozen. All scenarios are analyst exercises, including the AI and client-loss magnitudes.')
for j,(h,t) in enumerate([
('Timing and currency','Keep the FY26 WNS anchor and existing equity bridge. Apply growth to revenue less repairs from FY27 through FY31 and keep annual repair payments flat. Zero and -5% refer to this net base. Translate USD at 1.1767 per EUR, or 1.05903 in the weak-euro shock. Blend March years into December periods using 25% then 75%.'),
('Operating and technology shocks','Subtract 300 bp from every FY27–31 margin in the squeeze. AI repricing sets annual growth to -2%, cuts margins 200 bp and halves cross-selling. Client exit removes 15% of net sales once and permanently, with a 100 bp margin penalty. These are stylized losses without issuer-specific probabilities.'),
('Recession','Use -2% WNS growth, a 150 bp margin decline, -1% buyer growth and a 11.9% buyer operating margin. Assume 50% sales and 75% savings delivery, 5.25% coupon, WACC +100 bp, 10% benefit hurdle and 1.5% terminal growth. Buyer stress starts in 2026.'),
('Execution and combined stresses','Execution failure doubles integration spend to €240m, delays benefits two years, eliminates cross-selling and keeps 25% of savings. Compound downside combines that case with recession, a 15% sales loss, weak euro and 6.75% coupon. Integration spending stays front-loaded even when benefits slip.'),
('Severe contraction','Combine execution failure, a 15% sales loss, -5% net growth, a 300 bp margin penalty, -3% buyer growth and 10.4% buyer margin. Add zero terminal growth, WACC +200 bp, 11% benefit hurdle and 6.75% coupon. FX stays at base. The €345m remaining loan warrants a refinancing plan.'),
('Other challenges','Heavy reinvestment assumes 6% capex, 20% working capital on incremental sales and 10% terminal ROIC. Separate cases raise target tax to 26%, cut sales contribution to 15%, raise benefit hurdle to 12.5%, remove the sweep or halve cash deployed. Funding squeeze uses weak euro and the severe rate assumptions.')]):
    para(138+j*101,h,t)
page(8,'Model governance','The probability is conditional on assumptions','Four designs share a random stream for comparison. The 400,000 outcomes are not independent forecasts.')
for i,(h,t) in enumerate([
('Value bridge','Standalone FCFF = taxed EBIT + depreciation - capex - incremental working capital. Terminal FCFF reinvests g / ROIC of next NOPAT. Discount at USD WACC above g. Convert equity after scheduled cash adjustments to EUR, add taxed benefit PV net of reinvestment and subtract payment PV, integration and fees once.'),
('Management versus analyst inputs','The July 7 announcement supplies the $76.50 offer and €50–70m cost and €100–140m sales ranges. The comparison uses 4% and 7% normalized EPS benchmarks. Midpoints, a 30% sales contribution, €120m spend, 9% benefit discount and perpetual benefit survival are modeling choices. No later results enter.'),
('Distribution design','Seed 20250707. Subjective triangular marginals weight central assumptions. Delay probabilities are 60%, 30% and 10% for zero, one and two years. Demand, execution and rates drive a Gaussian copula. Independent removes dependence. Stress aligns factor shocks. Uniform changes continuous marginals. FX is independent.'),
('Convergence and checks','Central positive NPV moved from 12.128% at 50,000 to 12.140% at 100,000. Mean moved by €0.73m. Probability sampling error is about 0.10 percentage point. All designs met 0.5 point and €6m stability tests. Distribution gaps below 0.012 and latent correlation errors below 0.02. Seed replay and deterministic checks passed.'),
('Practical limits','A permanent benefit tail accounts for €479m of €661m base PV. Ending benefits after 2035 gives -€641m NPV. No hedging, endogenous default, rescue financing, forced asset sales or client-by-client renewal model. Conditional on completion. The 6x coverage and 1.5x leverage screens are analyst choices.'),
('Audit trail','Sources in project SOURCES.md and reports/Financial_Source_Register.xlsx, including WNS FY25, Capgemini FY24, the July 7 release and July 4 FX. Scenario_Analysis.xlsx contains annual schedules and stress inputs. Python calculations in src/stress.py reuse merger and risk equations. The model requires independent review.')]):
    para(138+i*101,h,t)
c.save()
