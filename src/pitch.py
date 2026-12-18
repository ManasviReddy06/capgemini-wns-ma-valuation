"""Editable charts and tables with evidence notes."""
from src.publication import O,v,r,d,h,t,cases,q,pages,bridge,npvs,scope_note,rows,fmt,pd,np,f
from pptx import Presentation
from pptx.util import Inches as U,Pt
from pptx.dml.color import RGBColor as RGB
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE as CT,XL_LEGEND_POSITION as LP,XL_TICK_LABEL_POSITION as TL,XL_DATA_LABEL_POSITION as DL
from pptx.enum.text import PP_ALIGN as PA,MSO_ANCHOR as MA
prs=Presentation()
prs.slide_width=U(13.333)
prs.slide_height=U(7.5)
N='102F4D';G='00786D';S='4E687D';W='FFFFFF';R='A2393B';L='D5E1EB'
def col(x):return RGB.from_string(x)
def font(a,z,c=N,b=False):
    a.name='Calibri';a.size=Pt(z);a.bold=b;a.color.rgb=col(c)
def tx(txt,x,y,w,h,size=16,c=N,b=False,align=PA.LEFT):
    box=slide.shapes.add_textbox(U(x),U(y),U(w),U(h))
    box.text_frame.word_wrap=True
    box.text_frame.auto_size=None
    box.text_frame.margin_left=box.text_frame.margin_right=0
    box.text_frame.margin_top=box.text_frame.margin_bottom=0
    p=box.text_frame.paragraphs[0];p.alignment=align
    run=p.add_run();run.text=txt;font(run.font,size,c,b)
def start(tag,title,source,dark=False):
    global slide
    slide=prs.slides.add_slide(prs.slide_layouts[6])
    i=len(prs.slides)
    fill=slide.background.fill;fill.solid();fill.fore_color.rgb=col(N if dark else W)
    tx(tag.upper(),.68,.39,8.8,.3,12,'88DFD0' if dark else G,True)
    tx('CAPGEMINI    /    WNS',9.8,.39,2.83,.3,12,L if dark else S,True,PA.RIGHT)
    if title:tx(title,.66,.89,12.1,.78,29,W if dark else N,True)
    tx(source,.68,6.91,11.4,.38,10.5,L if dark else S)
    tx(f'{i:02}',12,6.87,.6,.35,13,W if dark else N,True,PA.RIGHT)
    slide.notes_slide.notes_text_frame.text=source+'\n'+scope_note
def aside(top,body,second,detail):
    for y,head,txt in [(2.02,top,body),(4.33,second,detail)]:
        tx(head,8.8,y,3.85,.48,19,G,True)
        tx(txt,8.8,y+.51,3.86,1.67,16)
def table(data,wide=False):
    n=len(data[0]);width=11.92 if wide else 7.62
    tb=slide.shapes.add_table(len(data),n,U(.7),U(2.06),U(width),U(4.16)).table
    factor=.61 if n==2 else .31
    for j in range(n):
        tb.columns[j].width=U(width*(factor if j==0 else (1-factor)/(n-1)))
    for i,row in enumerate(data):
        for j,x in enumerate(row):
            a=tb.cell(i,j);a.margin_left=U(.12);a.margin_right=U(.12)
            a.vertical_anchor=MA.MIDDLE
            a.fill.solid();a.fill.fore_color.rgb=col(N if not i else ('E9F0F5' if i%2 else 'F6F9FB'))
            p=a.text_frame.paragraphs[0];p.alignment=PA.LEFT if j==0 else PA.RIGHT
            run=p.add_run();run.text=str(x)
            font(run.font,15 if n>=4 else 16,W if not i else N,not i or not j)
def chart(label,labels,series,typ=CT.COLUMN_CLUSTERED,form='#,##0.0',colors=(N,G,S),show=True):
    tx(label,.7,1.85,7.72,.38,15,S,True)
    data=CategoryChartData()
    data.categories=list(labels)
    for k,a in series.items():data.add_series(k,list(map(float,a)),number_format=form)
    c=slide.shapes.add_chart(typ,U(.6),U(2.42),U(7.78),U(3.95),data).chart
    font(c.font,12,N);c.has_title=False
    c.has_legend=len(series)>1
    if c.has_legend:c.legend.position=LP.BOTTOM;c.legend.include_in_layout=False;font(c.legend.font,13)
    c.category_axis.tick_label_position=TL.LOW
    c.value_axis.tick_labels.number_format=form
    c.value_axis.major_gridlines.format.line.color.rgb=col(L)
    if typ==CT.COLUMN_CLUSTERED:c.plots[0].gap_width=68
    for j,a in enumerate(c.series):
        a.format.fill.solid();a.format.fill.fore_color.rgb=col(colors[j])
        if typ==CT.LINE_MARKERS:
            a.format.line.color.rgb=col(colors[j]);a.format.line.width=Pt(3)
            a.smooth=False
    if show:
        p=c.plots[0];p.has_data_labels=True
        l=p.data_labels;l.number_format=form;l.show_value=True;font(l.font,12,N,True)
        l.position=DL.ABOVE if typ==CT.LINE_MARKERS else DL.OUTSIDE_END
def vals(k):return [v[k+str(i)] for i in range(1,6)]
years=['2026','2027','2028','2029','2030']
start('Independent corporate finance research','','Personal research project. Valuation date 7 July 2025. Subsequent evidence is assessed separately.',True)
tx('Beyond the Acquisition Price',.7,1.69,12,1,43,W,True)
tx('Capgemini’s acquisition of WNS',.72,2.79,12,.72,29,'9BE0D4')
tx('The $76.50 offer requires more cash than the midpoint forecast delivers.',.73,4.05,11.8,1.26,25,W)
tx('VALUATION   7 JUL 2025         /         SUBSEQUENT EVIDENCE   15 DEC 2026',.73,5.99,11,.35,13,L,True)
start('01    Investment decision','The offer exceeds the modeled price limit by $8.55','Source  •  D_Value, Economics and the July 7 joint announcement. USD per share, rounded.')
chart('Per-share values  /  USD',['DCF','July 3 close','Price limit','Offer'],{'Price':[d.loc['Base','price'],v['close'],v['maxprice'],v['price']]},form='0.00')
aside('Decision','Seek a lower price or evidence of additional recurring cash flow before supporting the terms.','Zero surplus', f'At ${v["maxprice"]:.2f}, the buyer just breaks even. A negotiated price below that level provides a margin of safety.')
start('02    Transaction','The closing payment covers only part of award exposure','Source  •  Agreement §3.2(a), WNS Form 8-K and Deal. March net debt is negative. Gross claims include maximum performance.')
table(pages[14][3])
aside('17.01% premium','The last close was $65.38. The announced premiums to the 30-day and 90-day VWAPs were 27% and 28%.','Claim perimeter','Defer service-related payments in the buyer cash flows. Counting every award again at closing would inflate cost.')
start('03    Strategic rationale','The case depends on who keeps productivity gains','Source  •  July 7 joint announcement and WNS FY25 Form 10-K. Commercial tests are analyst proposals.')
table(rows('Opportunity|What the board should verify','Insurance operations|Renewal pricing and retention','Integrated client sales|New scope beyond current work','Automation|Net savings after repricing','Delivery consolidation|Exit costs and staff continuity'))
aside('Commercial logic','WNS brings domain expertise. Capgemini can add enterprise technology and access larger client budgets.','Valuation discipline','Count only additional business and savings the two companies could not independently deliver.')
start('04    Historical performance','WNS sales softened after three years of expansion','Source  •  H_WNS. March year ends. IFRS through FY23 and US GAAP thereafter.')
a=h[h.company=='WNS']
chart('Revenue less repair payments  /  USD m',a.end.str[:4],{'Net revenue':a.REV_NET},form='#,##0.0')
aside('1.46% decline','FY25 repair-net revenue fell to $1,265.5m. Historical growth alone is a weak basis for a premium forecast.','13.34% EBIT margin','Reported EBIT recovered. The previous period included a $30.88m impairment that depressed the comparison.')
start('05    Standalone value',f'The base DCF implies ${d.loc["Base","price"]:.2f} per diluted proxy share','Source  •  D_Drivers, D_Base and D_Value. Nominal USD cash flows and March fiscal years.')
chart('Standalone value  /  USD per share',d.index,{'Perpetuity':d.price,'Exit multiple':d.exit_price},form='0.00')
aside('Base economics','The forecast assumes 5% net sales growth after FY26 and a 14% ending EBIT margin. USD WACC is 8.49%.','Terminal risk','A 2.5% perpetual growth rate accounts for about 72% of enterprise value through the discounted terminal value.')
start('06    Reverse valuation','The standalone bid requires a sharp step up in earnings','Source  •  D_Sensitivity and D_Calculations. Each solution reprices the offer by changing one input.')
rev=pd.read_csv('outputs/valuation/reverse.csv').iloc[0]
chart('Standalone operating requirements  /  %',['Net sales growth','Ending EBIT margin'],{'Base':[.05,.14],'Required separately':[rev.growth,rev.margin]},form='0.00%')
aside('Separate solutions','Holding the other base assumptions fixed, either higher growth or a higher margin would support the bid.','Diligence priority','Test renewal economics and client retention before assuming that faster growth can coexist with higher margins.')
start('07    Market evidence','Two direct peers give a materially higher indication','Source  •  R_Summary and R_Deals. Control deals use different EBITDA definitions and are illustrative.')
ff=pd.read_csv('outputs/relative/football_field.csv')
chart('EV / EBITDA valuation indications  /  USD per share',['Core','Expanded','Trailing deals','Forward deals'],{'Midpoint':ff.iloc[[1,6,10,11]].center},form='0.00')
aside('Selection matters','Genpact and EXL imply $52.96 and $108.37 individually. Their midpoint conceals a wide difference in growth.','Five-company check','Adding ibex, Concentrix and Cognizant brings the median close to the standalone DCF.')
start('08    Financing','The midpoint requires €2.13bn of incremental debt','Source  •  Deal and Funding. The separate €800m legacy refinancing is excluded from acquisition uses.')
table(pages[15][3])
aside('Financing terms','The model assumes a 3.75% coupon, a 10% annual principal payment and a 50% cash sweep after mandatory service.','Cash constraints','A €1.2bn group cash floor limits extra repayment. Available liquidity and cash yield both affect EPS.')
start('09    Synergies','The midpoint translates €120m of sales into €36m of EBIT','Source  •  Benefits and A07. Average annual recognition. Integration spend and tax are separate.')
chart('Recognized annual pretax benefit  /  €m',years,{'Sales contribution':vals('contrib'),'Savings':vals('avgcost')},show=False)
aside('Timing','The €96m annual midpoint is an exit rate. Recognized 2027 EBIT benefit reaches €68.4m as delivery ramps.','Break-even hurdle','The model needs €143.97m of steady annual EBIT at the same timing and mix, about 150% of midpoint.')
start('10    Earnings','Normalized accretion can coexist with reported dilution','Source  •  Earnings. Annual changes versus the same-period buyer-only EPS. Management’s 2026 test excludes benefits.')
chart('EPS changes versus buyer alone  /  %',years,{'Reported':vals('acc'),'Normalized with benefits':vals('post')},CT.LINE_MARKERS,'0%',show=False)
aside('2026 before benefits','Normalized EPS rises 4.74% against the 4% expectation. Amortization and integration weigh on reported results.','2027 with benefits','Normalized EPS rises 7.69% versus 7% expected. These comparisons are model outputs at announcement.')
start('11    Buyer economics','Operating benefits fall €330m short of the required value','Source  •  Economics. Present values in euros at announcement. Totals use unrounded inputs.')
table(bridge)
aside('Benefit durability','The flat terminal stream contributes €478.60m of €661.04m. Ending benefits after 2035 cuts NPV to −€641.37m.','Upside condition','Using only the upside standalone equity estimate lifts NPV to +€742.38m. This isolates valuation risk.')
start('12    Case comparison','Even the high synergy case leaves a €220m deficit','Source  •  Phase 5 scenarios. ¹ Before synergy benefits. ² Including benefits. EPS changes use the normalized proxy.')
table(npvs,True)
tx('All five cases retain the standalone base DCF. The downside also changes timing, capture, costs and borrowing terms.',.72,1.55,12,.42,15,G,True)
start('13    Quantitative risk',f'Only {r.loc["Central","positive"]:.2%} of central draws generate positive buyer NPV','Source  •  Risk summary. Seed 20250707. Each specification uses 100,000 paths. The probabilities depend on analyst assumptions.')
chart('Positive NPV frequency  /  %',r.index,{'Probability':r.positive},form='0.00%')
aside('Conditional losses','The central case has mean NPV of −€645.55m. The worst 5% lose €1,594.84m on average.','Model risk','Stronger dependence widens both tails. A higher gain frequency can coexist with larger severe losses.')
start('14    Sensitivities','Operating assumptions matter more than integration spend','Source  •  Risk tornado. Each bar measures the difference between the 10th and 90th input percentiles at midpoint.')
sub=t.loc[['wacc','growth','margin','savecap','intcost']]
chart('Range of buyer NPV  /  €m',['WACC','Growth','Margin','Savings','Integration'],{'Span':abs(sub.P90-sub.P10)},form='0')
aside('Discount rate','The WACC sensitivity reflects the large terminal contribution to standalone value. An acquisition coupon is a different rate.','Priority for review','Verify sustainable contract margins, reinvestment and retention before capitalizing a permanent cash benefit.')
start('15    Subsequent evidence','Revised provisional goodwill exceeds the model by €711m','Source  •  FY25 accounts Note 2 and June 2026 interim accounts Note 10. The June allocation remained provisional.')
chart('WNS goodwill  /  €m',['Model','FY25 initial','June revision'],{'Goodwill':[v['good'],q.GW0,q.GW1]},form='#,##0')
aside('Purchase accounting','New customer and technology assets increased identifiable value. Net liabilities offset part of that increase.','Interpretation','The €388m reduction from the initial figure reflects reallocation. No goodwill impairment was reported in the interim accounts.')
start('16    Subsequent evidence','Commercial progress leaves the return on capital open','Source  •  FY25 consolidated accounts, H1 2026 results and Q3 2026 revenues. Evidence reviewed through December 15, 2026.')
table(rows('Indicator|Observation','WNS revenue since close in FY25|€272m','WNS FY25 profit contribution|€20m','H1 group net debt|€6,454m','Nine-month group sales|€18,155m','Realized WNS synergy amounts|Undisclosed'))
aside('Comparable growth','Combined operations grew at double-digit rates. The group also acquired other businesses during the period.','Open tests','Group EPS lacks a same-period no-deal benchmark. End-2027 benefit targets remain unmeasured.')
start('17    Independent recommendation','Require evidence before paying for the upside','Sources  •  Original valuation dated July 7, 2025. Later evidence was assessed separately. See Research, pp. 27–28.',True)
tx(f'${v["maxprice"]:.2f}',.7,2.1,5,1.16,58,'93E0D2',True)
tx('Midpoint break-even price per WNS share',.74,3.49,5.05,1.33,23,W,True)
tx('At announcement, seek a lower price or verify additional sustainable cash flows. The negotiated offer assigns much of the upside to WNS shareholders.',6.03,2.15,6.5,1.95,21,W)
tx('After closing, track attributable sales, client retention, savings net of disruption and cash paid for integration. Reconcile EPS against a consistent buyer-only baseline.',6.03,4.27,6.5,1.95,19,L)
assert len(prs.slides)==18
prs.save(O/'Pitchbook.pptx')

