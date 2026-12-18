"""Excel build for the standalone trading and transaction work."""
from src.relative import *
import xlsxwriter
from xlsxwriter.utility import xl_col_to_name as col

def export(p,summary,tx,ts):
    b=xlsxwriter.Workbook(O/'Relative_valuation.xlsx')
    def style(**kw):return b.add_format(dict(font_name='Calibri',font_size=10,valign='vcenter',**kw))
    title=style(bold=True,bg_color='#102F46',font_color='white',indent=1)
    hdr=style(bold=True,bg_color='#116862',font_color='white',text_wrap=True)
    label=style(bg_color='#EAF2F5',font_color='#17374E',text_wrap=True)
    text=style(text_wrap=True,font_color='#1B394B')
    warn=style(text_wrap=True,font_color='#904613',bg_color='#FFF1D9')
    fm={}
    for k,pat in [('m','#,##0.00'),('i','#,##0'),('x','0.00"x"'),('p','"$"0.00'),('r','0.00%'),('s','0.000000')]:
        for f in ['','b','h']:
            fm[k+f]=style(font_color={'':'#133348','b':'#175BC2','h':'#075F58'}[f],bg_color={'':'white','b':'#EFF6FF','h':'#DAF2EB'}[f],bold=f=='h',num_format=pat+';('+pat+');"–"')
    def sheet(n,t,widths,heads):
        s=b.add_worksheet(n);s.hide_gridlines(2);s.freeze_panes(2,1);s.set_zoom(80)
        s.set_landscape();s.fit_to_pages(1,1);s.set_default_row(22)
        for j,w in enumerate(widths):s.set_column(j,j,w)
        s.merge_range(0,0,0,len(widths)-1,t,title);s.set_row(0,32)
        s.write_row('A2',heads,hdr);s.set_row(1,34)
        return s
    def formula(s,cell,exp,k='m'):s.write_formula(cell,'='+exp,fm[k])
    def table(n,t,df,widths,ht=36):
        s=sheet(n,t,widths,[c.replace('_',' ').title() for c in df.columns])
        for i,row in enumerate(df.values.tolist(),2):
            s.set_row(i,ht)
            for j,v in enumerate(row):
                if pd.isna(v):continue
                if isinstance(v,str):
                    if v.startswith('https:'):s.write_url(i,j,v,string='Open source')
                    else:s.write(i,j,v,label if not j else text)
                else:s.write(i,j,v,fm['mb' if df.columns[j] in ('close_usd','previous_close','ev_sales','ev_ebitda') else 'ib'])
        return s
    o=sheet('Summary','WNS   /   Relative valuation at 7 July 2025     •     USD per share',[34,14,14,14,14,14,14,14,14],['Method','Low','Midpoint','High','Width','Offer','Vs DCF','Vs offer',''])
    mat=sheet('Trading','01    /    July 3 close    •    USD millions, shares in millions    •    interim growth compares equal periods',[12,15]+[13]*17,['Ticker','LTM end','Price','Shares','Equity','Net claims','EV','Revenue','EBIT','EBITDA','Net profit','FCF','Interim YoY','EBIT %']+metrics)
    st=sheet('Statistics','02    /    Unweighted statistics    •    inclusive quartiles    •    implied USD per WNS share',[16,18,9]+[13]*9,['Sample','Metric','N']+quant+['Low $','Median $','High $'])
    d=table('Deals','03    /    Verified control transactions    •    EV in USD millions    •    implied values use proxy earnings',deals,[16,22,19,12,12,13,14,15,52,15,15],59)
    d.write_row('J2',['Sales $/sh','EBITDA proxy $/sh'],hdr)
    z=sheet('WNS','04    /    WNS applications    •    USD millions except price and share count',[37,18,76],['Item','Value','Source or definition'])
    t=targets()
    labs=['FY25 revenue','FY25 EBITDA','FY25 EBIT','FY25 net income','FY25 free cash flow','Trading EV to equity adjustment','Diluted proxy (m)','Cash offer per share','Phase 3 DCF adjustment','FY26 base annual revenue','FY26 base annual EBITDA','FY25 share compensation']
    loc=['W25 • reported, including repairs','EBIT plus D&A','W25 • operating income','W25 • statutory','Operating cash flow less gross capital expenditure','March cash and investments less financial debt','Phase 3 modeled rights • not an observed closing count','A07 • used for comparison only','Phase 3 • modeled July net adjustments','Phase 3 base case full-year amount','FY26 annual sales × (EBIT margin + D&A rate)','W25 • cash flow reconciliation, share-based compensation expense']
    for r,(lab,v,source) in enumerate(zip(labs,t,loc),3):
        z.write('A'+str(r),lab,label);z.write('C'+str(r),source,text)
        z.write('B'+str(r),v,fm['sb' if r==9 else 'mb'])
    for i,(lab,v,desc) in enumerate([('D&A',wns.DA/1000,'W25 cash flow statement'),('Operating cash',wns.CFO/1000,'W25 operating activities'),('Capex',wns.CAPEX/1000,'W25 purchases with cash flow sign'),('Cash',wns.CASH/1000,'W25 balance sheet'),('Current investments',vx.investments/1000,'W25 balance sheet'),('Current debt',wns.ST/1000,'W25 spot borrowings plus current maturities'),('Noncurrent debt',wns.LONG/1000,'W25 balance sheet'),('FY26 operating margin',fy26.margin,'Phase 3 base case'),('FY26 D&A rate',fy26.da/fy26.revenue,'Phase 3 base case')],16):
        z.write(f'A{i}',lab,label);z.write(f'B{i}',v,fm['rb' if i>=23 else 'mb']);z.write(f'C{i}',desc,text)
    for r,e in [(4,'B5+B16'),(7,'B17+B18'),(8,'B19+B20-B21-B22'),(13,'B12*(B23+B24)')]:formula(z,'B'+str(r),e)
    z.write_row('A26',['Phase 3 frozen values','Growth DCF','Exit multiple DCF'],hdr)
    for r,(case,row) in enumerate(dcf.iterrows(),27):
        z.write(f'A{r}',case,label);z.write_row(f'B{r}',[row.price,row.exit_price],fm['pb'])
    for r,(lab,e) in enumerate([('Offer EV / EBITDA','(B10*B9-B8)/B4'),('DCF EV / EBITDA','(B28*B9-B11)/B4'),('Sykes SBC-matched price','(Deals!F3*(B4+B14)+B8)/B9'),('Net bridge impact per share','(B8-B11)/B9')],31):
        z.write(f'A{r}',lab,label);formula(z,f'B{r}',e,'x' if r<33 else 'p')
    table('Screen','05    /    Inclusion policy and exposure    •    percentages are rounded',screen,[11,18,15,44,33,53,28],72)
    table('Flows','06    /    Native USD units    •    FY less prior interim plus current interim',flows,[11,16,11,14]+[14]*8+[13],24)
    table('Balance','07    /    Latest available balances    •    multiply each block by its native scale',bal,[13,15]+[16]*9,26)
    table('Prices','08    /    Unadjusted close    •    New York session date    •    Yahoo Finance chart history',prices,[14,18,16,17,16,21,65],42)
    table('Sources','09    /    Publication dates and evidence    •    links to original filings and indexes',sources,[14,16,38,58,19,19],45)
    for i,r in enumerate(p.itertuples(),3):
        mat.write(f'A{i}',r.ticker,label);mat.write(f'B{i}',r.end,text)
        j=3+(i-3)*3
        def f(c,e,k='m'):formula(mat,c+str(i),e.replace('@',str(i)),k)
        f('C',f'Prices!C{3+list(prices.ticker).index(r.ticker)}','p')
        f('D','Balance!C@*Balance!D@/1000000','s')
        f('E','C@*D@')
        f('F','(SUM(Balance!H@:J@)-SUM(Balance!F@:G@))*Balance!E@/1000000')
        f('G','E@+F@')
        for c,a,l in [('H','E','E'),('I','F','F'),('J','G','I'),('K','J','J'),('L','K','L')]:
            e='+'.join(('(-1)*' if v==j+1 else '')+f'SUM(Flows!{a}{v}:{l}{v})*Flows!D{v}' for v in range(j,j+3))
            f(c,('I@+' if c=='J' else '')+'('+e+')/1000000')
        f('M',f'Flows!E{j+2}/Flows!E{j+1}-1','r');f('N','I@/H@','r')
        for c,div in zip('OPQR','HJIK'):f(c,'IF('+div+'@>0,'+('E' if c=='R' else 'G')+'@/'+div+'@,"NM")','x')
        f('S','L@/E@','r')
    mat.merge_range('A10:S10','Core = Genpact and EXL. Expanded adds ibex, Concentrix and Cognizant. TTEC has negative earnings and is excluded from all statistics.',warn)
    mat.merge_range('A11:S11','Shares use disclosed period-end balances. CFO less gross capex is a reported cash proxy. See Screen and the methodology for timing and definitions.',label)
    def statsrow(sh,r,rng,k,count):
        formula(sh,f'C{r}',f'COUNT({rng})','i')
        for c,exp in zip('DEFGHI',['MIN(@)','QUARTILE(@,1)','MEDIAN(@)','AVERAGE(@)','QUARTILE(@,3)','MAX(@)']):
            formula(sh,c+str(r),f'IF(C{r}={count},'+exp.replace('@',rng)+',NA())',k)
    for i,row in summary.iterrows():
        r=i+3; j=i%5
        st.write_row(f'A{r}',[row.universe,row.metric],label)
        letter='OPQRS'[j]
        statsrow(st,r,f'Trading!{letter}3:{letter}{row.n+2}','r' if j==4 else 'x',row.n)
        for c,v in zip('JKL','HFE' if j==4 else 'EFH'):
            e=f'WNS!B7/{v}{r}' if j==4 else f'{v}{r}*WNS!B{3+j}'+('+WNS!B8' if j<3 else '')
            formula(st,c+str(r),'('+e+')/WNS!B9','ph' if c=='K' else 'p')
    st.merge_range('A14:L14','FCF yield inverts. The upper quartile of yield produces the lower price. Core N = 2, so the central estimate is the arithmetic midpoint.',warn)
    for i,row in deals.iterrows():
        r=i+3;forward=row.group=='Forward'
        for l,v,ref in [('J','E',12 if forward else 3),('K','F',13 if forward else 4)]:
            formula(d,l+str(r),f'IF(ISNUMBER({v}{r}),({v}{r}*WNS!B{ref}+WNS!B8)/WNS!B9,"")','p')
    d.write_row('A11',['Basis','Metric','N']+quant,hdr)
    for i,row in ts.iterrows():
        r=i+12;start=[3,6,8][i//2];c='EF'[i%2]
        d.write_row('A'+str(r),[row.basis,row.multiple],label)
        statsrow(d,r,f'{c}{start}:{c}{start+1}','x',row.n)
    d.merge_range('A19:K19','Price illustrations use unadjusted WNS EBITDA. Deal adjustments and lease bases differ. Health Advocate is a separate estimate. Legacy observations are outside the five-year window.',warn)
    d.merge_range('A20:K20','Webhelp uses $4,800m EV / $3,000m sales or $500m adjusted EBITDA. WNS row 33 shows a separate stock compensation adjustment for Sykes.',label)
    d.write('A22','Webhelp FY23E',label);d.write('B22','Revenue USD m',label);d.write('C22',3000,fm['ib'])
    d.write('D22','Adj. EBITDA',label);d.write('E22',500,fm['ib'])
    formula(d,'E6','D6/C22','x');formula(d,'F6','D6/E22','x')
    rows=[('Core • EV / EBITDA',4),('Core • EV / EBIT',5),('Core • EV / revenue',3),('Core • P/E',6),('Core • FCF yield',7),('Expanded • EV / EBITDA',9),('Expanded • EV / EBIT',10),('Expanded • EV / revenue',8),('Expanded • P/E',11),('Expanded • FCF yield',12),('Trailing deals • proxy',None),('Forward deals • proxy',None),('DCF • perpetual growth',None),('DCF • exit multiple',None)]
    for r,(lab,sr) in enumerate(rows,3):
        o.write(f'A{r}',lab,label)
        if sr:exps=[f'Statistics!{l}{sr}' for l in 'JKL']
        elif r<15:
            area='Deals!K3:K4' if r==13 else 'Deals!K6:K7'
            exps=[f'{fun}({area})' for fun in ['MIN','MEDIAN','MAX']]
        else:exps=[f'WNS!{"B" if r==15 else "C"}{i}' for i in [27,28,29]]
        for l,e in zip('BCD',exps):formula(o,l+str(r),e,'ph' if l=='C' else 'p')
        for l,e in [('E',f'D{r}-B{r}'),('F','WNS!B10'),('G',f'C{r}-WNS!B28'),('H',f'C{r}-F{r}')]:formula(o,l+str(r),e,'p')
    o.merge_range('A18:I18','Trading bands show Q1 to Q3. Deal proxies show endpoints. DCF uses bear to bull. Differences in dollars use the center less the benchmark.',label)
    o.merge_range('A19:I19','Core contains two companies. Deal earnings definitions vary. See the accompanying methodology before using the ranges.',warn)
    chart=b.add_chart({'type':'bar','subtype':'stacked'})
    for c,fill in [(1,{'none':True}),(4,{'color':'#108079'})]:
        chart.add_series({'categories':['Summary',2,0,15,0],'values':['Summary',2,c,15,c],'fill':fill,'border':{'none':True},'gap':55})
    chart.set_title({'name':'WNS    /    Valuation ranges in USD per share'})
    chart.set_legend({'none':True})
    chart.set_x_axis({'min':0,'num_format':'$0'})
    chart.set_size({'width':890,'height':410})
    o.insert_chart('A21',chart)
    b.close()
