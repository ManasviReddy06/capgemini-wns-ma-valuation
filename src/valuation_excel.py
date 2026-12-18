"""Formula workbook. Native Excel recalculation via verify_valuation.ps1."""
import re
import xlsxwriter
from src.valuation import *

def export(summary,grid,roots):
    b=xlsxwriter.Workbook(O/'WNS_valuation.xlsx')
    def fmt(**params):
        return b.add_format(dict(font_name='Calibri',font_size=10,valign='vcenter',**params))
    title=fmt(bg_color='#12344A',font_color='white',bold=True,indent=1)
    teal=fmt(bg_color='#137670',font_color='white',bold=True)
    note=fmt(bg_color='#EDF4F6',font_color='#20435B',indent=1)
    nums={}
    for key,n in [('n','#,##0.00'),('r','0.00%'),('p','"$"0.00'),('x','0.00"x"'),('d','0.00000'),('i','#,##0')]:
        for flag in ['','b','h']:
            nums[key+flag]=fmt(num_format=n+';('+n+');"–"',font_color={'b':'#1954BA','':'#152F43','h':'#006458'}[flag],bg_color={'b':'#EEF5FC','':'white','h':'#DBF2ED'}[flag],bold=flag=='h')
    sheets={}
    def sheet(name,heading,widths):
        s=b.add_worksheet(name)
        sheets[name]=s
        s.hide_gridlines(2)
        s.freeze_panes(2,1)
        s.set_zoom(85)
        s.set_default_row(19)
        for j,width in enumerate(widths):s.set_column(j,j,width)
        s.merge_range(0,0,0,len(widths)-1,heading,title)
        s.set_row(0,31)
        s.set_landscape()
        s.fit_to_pages(1,1)
        return s
    def put(s,addr,expr,k='n'):
        s.write_formula(addr,'='+expr,nums[k])
    overview=sheet('Value','WNS    /    Standalone value at 7 July 2025     •     nominal USD millions unless per share',[38,17,17,17,17,17,17])
    ss=[sheet(name,name+'    /    March year ends    •    USD millions    •    FY26 stub excludes elapsed cash flow',[42]+[16]*6) for name in cases.index]
    s=sheet('Inputs','01    /    Source ledger    •    blue cells are inputs    •    dates and links on Sources',[27,18,21,14,76])
    s.write_row('A2',['Input','Value','Native unit','Source','Definition'],teal)
    for i,r in enumerate(inputs.itertuples(),3):
        s.write('A'+str(i),r.key,note)
        s.write('B'+str(i),r.value,nums[('r' if r.unit=='rate' else 'i' if r.unit in ['shares','USD thousands'] else 'n')+'b'])
        s.write_row('C'+str(i),[r.unit,r.source,r.description])
    s.write_row('A28',['FY ended March','Revenue','Net of repairs','EBIT','Caption   /   historical source in USD millions'],teal)
    for i,(day,r) in enumerate(h.iterrows(),29):
        s.write(f'A{i}',day,note)
        s.write_row(f'B{i}',[r.REV,r.REV_NET,r.EBIT],nums['nb'])
        s.write(f'E{i}','Phase 2  •  '+('IFRS' if i<32 else 'US GAAP')+'  |  REV, REV_NET, EBIT')
    for i,key in enumerate('CASH ST LONG TAX PBT DA CAPEX'.split(),35):
        s.write(f'A{i}',key,note)
        s.write(f'B{i}',last[key],nums['nb'])
        s.write_row(f'C{i}',['USD millions','W25','Phase 2   /   WNS-2025-'+key])
    for i,(lab,exp) in enumerate([('Reported tax rate','B38/B39'),('FY25 D&A / sales','B40/B33'),('FY25 capex / sales','-B41/B33'),('FY24 pre-impairment EBIT %','(D32+B26/1000)/B32'),('FY25 EBIT margin','D33/B33'),('4y net revenue CAGR','(C33/C29)^(1/4)-1')],43):
        s.write(f'A{i}',lab,note);put(s,f'B{i}',exp,'r')
    s.write('A50','Input integrity',teal)
    s.write_formula('B50','=IF(AND(COUNT(B3:B26,B29:D33,B35:B41)=46,B7>=0,B7<=1,B8>=0,B8<1,B9>=0,B10>=0,B13>B14,B15>=0,B18>0,B20>=B19,B4>=0,B53>0,B54>0),"OK","INVALID")',teal)
    s.merge_range('A52:E52','Share count and leverage diagnostics     /     March 2025, except where stated',teal)
    for i,(lab,v,desc) in enumerate([('RSUs',1024002,'W25 • service award roll-forward, outstanding units'),('Intrinsic USD 000',62966,'W25 • matching aggregate intrinsic value in USD thousands')],53):
        s.write(f'A{i}',lab,note)
        s.write(f'B{i}',v,nums['ib'])
        s.write(f'E{i}',desc)
    for i,(lab,expr,style,desc) in enumerate([
        ('Implied USD / share','IF(B53>0,B54*1000/B53,"INVALID")','p','Service awards have no exercise price. This is a March proxy.'),
        ('Debt weight proxy','IF(AND(B53>0,B54>0),(B36+B37)/(B36+B37+(B13-B14)/1000000*B55),"INVALID")','r','March gross debt / (debt + approximate market equity)'),
        ('Rights discrepancy','B15-B25','i','Equity rights table less narrower narrative award count'),
        ('FY25 diluted WA (m)','B17/1000000','d','Annual EPS count, distinct from point-in-time rights'),
        ('Primary FD less guide','Base!B35-B18','d','Difference in millions versus FY26 adjusted EPS guidance'),
        ('Blended sector EV / EBITDA','B23*(1-B7)+B24*B7','x','Broad US sectors, positive EBITDA firms only'),
        ('Base discount to peers','1-Drivers!C13/B60','r','Analyst haircut to sector blend, not a measured WNS discount')],55):
        s.write(f'A{i}',lab,note)
        put(s,f'B{i}',expr,style)
        s.write(f'E{i}',desc)
    a=sheet('Drivers','02    /    Analyst assumptions    •    negative guidance position means below the low end',[38,17,17,17,64])
    a.write_row('A2',['Driver','Bear','Base','Bull','Interpretation'],teal)
    labels=['FY26 guidance position','FY27–31 net sales growth','FY26 EBIT margin','FY31 EBIT margin','Capex / gross sales','D&A / gross sales','Incremental WC / sales change','Normalized tax','Perpetual growth','Terminal incremental ROIC','Exit EV / EBITDA']
    meanings=['Low + position × (high − low)','Constant annual growth excluding repairs','Includes recurring equity compensation','Linear transition over five intervals','Gross investment','Excludes operating lease ROU reduction','Positive investment consumes cash','Also applied to debt tax shield','Nominal USD growth','Terminal reinvestment = growth / ROIC','FY31 trailing EBITDA']
    for i,(lab,meaning) in enumerate(zip(labels,meanings),3):
        a.write(f'A{i}',lab,note)
        a.write_row(f'B{i}',cases.iloc[:,i-3].tolist(),nums['xb' if i==13 else 'rb'])
        a.write(f'E{i}',meaning)
    for i,(lab,expr,k) in enumerate([
        ('Industry operating beta','Inputs!B5*(1-Inputs!B7)+Inputs!B6*Inputs!B7','d'),
        ('Debt / equity','Inputs!B8/(1-Inputs!B8)','r'),
        ('Relevered beta','@15*(1+(1-@10)*@16)','d'),
        ('CAPM equity return','Inputs!B3+@17*Inputs!B4','r'),
        ('Pre-tax borrowing cost','Inputs!B3+Inputs!B9','r'),
        ('After-tax borrowing cost','@19*(1-@10)','r'),
        ('WACC','@18*(1-Inputs!B8)+@20*Inputs!B8','rh')],15):
        a.write(f'A{i}',lab,note)
        for c in 'BCD':put(a,f'{c}{i}',expr.replace('@',c),k)
    a.write('A22','Validity gate',teal)
    for c in 'BCD':
        a.write_formula(c+'22',f'=IF(AND(Inputs!B50="OK",COUNT({c}3:{c}13)=11,{c}4>-1,MIN({c}5:{c}6)>0,MIN({c}7:{c}11)>=0,MAX({c}5:{c}10)<1,{c}11<MIN({c}21,{c}12),{c}13>0),"OK","INVALID")',teal)
    a.merge_range('A24:E24','INVALID blocks the valuation. Require WACC and incremental ROIC above g, positive multiples and complete numeric inputs.',note)
    for s,z in zip(ss,'BCD'):
        s.write_row('A2',['Annual driver or period flow','FY26 stub','FY27','FY28','FY29','FY30','FY31'],teal)
        for i,label in enumerate(['Time from July 7 (years)','Fraction included','Full-year sales ex repairs','Repair pass-through (annual)','Full-year revenue','Period revenue','EBIT margin','Operating profit','Operating tax','NOPAT','D&A','Cash capex','Change in operating WC','Unlevered free cash flow','Discount factor','PV of FCFF'],3):s.write(f'A{i}',label,note)
        for j,c in enumerate('BCDEFG'):
            prev=chr(ord(c)-1)
            form=[f'(DATE({2026+j},3,31)-DATE(2025,7,7))/365','B3' if not j else '1',
            'Inputs!B19+~3*(Inputs!B20-Inputs!B19)' if not j else prev+'5*(1+~4)',
            'Inputs!B33-Inputs!C33','@5+@6','@7*@4',f'~5+(~6-~5)*{j}/5','@8*@9','@10*~10','@10-@11','@8*~8','@8*~7',
            '(@7-'+(prev+'7' if j else 'Inputs!B33')+')*~9*@4','@12+@13-@14-@15','(1+~21)^(-@3)','@16*@17']
            for i,expr in enumerate(form,3):put(s,c+str(i),expr.replace('@',c).replace('~','Drivers!'+z),{3:'d',4:'r',9:'r',16:'nh',17:'d',18:'nh'}.get(i,'n'))
        s.merge_range('A20:G20','Enterprise value to equity    /    USD millions, shares in millions',teal)
        for i,(label,expr,k) in enumerate([
            ('PV of explicit FCFF','SUM(B18:G18)','n'),('FY32 steady FCFF','G12*(1+~11)*(1-~11/~12)','n'),
            ('Perpetuity terminal EV','IF(Drivers!@22="OK",B22/(~21-~11),NA())','n'),('Discounted terminal EV','B23*G17','n'),('Enterprise value','B21+B24','nh'),
            ('Cash less operating reserve','Inputs!B35-Inputs!B10*Inputs!B33','n'),('Current investments','Inputs!B11/1000','n'),('Less financial debt','-Inputs!B36-Inputs!B37','n'),
            ('Less contingent liability','-Inputs!B12/1000','n'),('Estimated elapsed cash retention','(B16/B4+B28*~20)*(1-B4)','n'),
            ('Net equity adjustments','SUM(B26:B30)','n'),('Equity value','B25+B31','nh'),
            ('Issued less treasury','(Inputs!B13-Inputs!B14)/1000000','d'),('Gross equity rights','Inputs!B15/1000000','d'),('Fully diluted proxy','B33+B34','d'),
            ('Perpetuity value / share','B32/B35','ph'),('Terminal share of EV','B24/B25','r'),('Implied EV / EBITDA','B23/(G10+G13)','x'),
            ('Exit multiple terminal EV','(G10+G13)*~13','n'),('Exit enterprise value','B21+B39*G17','n'),('Exit value / share','IF(Drivers!@22="OK",(B40+B31)/B35,NA())','ph'),
            ('At guidance shares','B32/Inputs!B18','p'),('At May cover plus gross rights','B32*1000000/(Inputs!B16+Inputs!B15)','p'),
            ('Offer-implied EV','Inputs!B21*B35-B31','n'),('Offer less standalone equity','B44-B25','n')],21):
            s.write('A'+str(i),label,note)
            put(s,'B'+str(i),expr.replace('~','Drivers!'+z).replace('@',z),k)
        s.merge_range('C23:G23','Terminal investment is based on incremental ROIC.',note)
        s.merge_range('C30:G30','Elapsed FCFF less after-tax interest, before July 7.',note)
        s.merge_range('C35:G35','See share-count caveat in the valuation methodology.',note)
    t=sheet('Sensitivity','03    /    Base case sensitivity    •    USD per diluted share',[28]+[16]*5)
    m=sheet('Calculations','04    /    Sensitivity and reverse DCF    •    annual sales and present values',[20]+[14]*20)
    m.write_row('A2',['Run','WACC','Terminal g','Final EBIT %','Net growth','FY27 sales','FY28 sales','FY29 sales','FY30 sales','FY31 sales','Stub PV','PV 27','PV 28','PV 29','PV 30','PV 31','PV terminal','USD/share','Low','High','Offer error'],teal)
    m.fit_to_pages(2,4)
    def run(r,tag,expressions):
        m.write('A'+str(r),tag,note)
        for l,exp in zip('BCDE',expressions):put(m,l+str(r),exp,'r')
        def calc(l,expr,k='n'):put(m,l+str(r),expr.replace('@',str(r)),k)
        calc('K','Base!B16/(1+B@)^Base!B3')
        for j,(l,p,y) in enumerate(zip('FGHIJ','LMNOP','CDEFG'),1):
            old='Base!B7' if j==1 else chr(ord(l)-1)+'@'
            calc(l,f'({old}-Base!B6)*(1+E@)+Base!B6')
            mar=f'(Drivers!C5+(D@-Drivers!C5)*{j}/5)'
            calc(p,f'({l}@*({mar}*(1-Drivers!C10)+Drivers!C8-Drivers!C7)-({l}@-{old})*Drivers!C9)/(1+B@)^Base!{y}3')
        calc('Q','IF(AND(C@>=0,B@>C@,Drivers!C12>C@),J@*D@*(1-Drivers!C10)*(1+C@)*(1-C@/Drivers!C12)/(B@-C@)/(1+B@)^Base!G3,NA())')
        calc('R','IF(Drivers!C22="OK",(SUM(K@:Q@)+Base!B31)/Base!B35,NA())','p')
    for pos,(first,left,right,step1,step2,heading) in enumerate([(4,'Drivers!C21','Drivers!C11',.01,.005,'WACC  /  terminal growth'),(14,'Drivers!C6','Drivers!C4',.02,.02,'FY31 EBIT %  /  net growth')]):
        t.merge_range(f'A{first-1}:F{first-1}',heading+'     •     row driver  /  column driver',teal)
        t.write(f'A{first}','USD / share',note)
        for j,c in enumerate('BCDEF'):
            put(t,c+str(first),f'{right}+({j-2})*{step2}','rh')
            put(t,'A'+str(first+j+1),f'{left}+({j-2})*{step1}','rh')
        for i in range(5):
            for j,c in enumerate('BCDEF'):
                r=3+pos*25+i*5+j
                pair=[f'Sensitivity!A{first+i+1}',f'Sensitivity!{c}{first}']
                run(r,'Operating' if pos else 'Discount',(['Drivers!C21','Drivers!C11']+pair) if pos else (pair+['Drivers!C6','Drivers!C4']))
                put(t,c+str(first+i+1),'Calculations!R'+str(r),'ph' if i==j==2 else 'p')
        t.conditional_format(f'B{first+1}:F{first+5}',{'type':'3_color_scale','min_color':'#FBE0BF','mid_color':'#EFF5F6','max_color':'#71CEBC'})
    t.merge_range('A21:F21','Invalid discount spreads or reinvestment assumptions return #N/A.',note)
    t.merge_range('A23:F23','Reverse DCF    /    One variable changes at a time    •    40 bisections',teal)
    t.write_row('A24',['Variable','Required','Repriced','Offer','Error','Status'],note)
    for j,start in enumerate([53,93]):
        for r in range(start,start+40):
            pre=str(r-1)
            for k,lo in [('S',True),('T',False)]:
                if r==start:
                    exp=('-0.1' if not j else '0.01') if lo else ('0.4' if not j else '0.5')
                else:exp=f'IF(U{pre}{"<" if lo else ">="}0,{"D" if j else "E"}{pre},{k}{pre})'
                put(m,k+str(r),exp,'r')
            mid=f'AVERAGE(S{r}:T{r})'
            run(r,'Margin root' if j else 'Growth root',['Drivers!C21','Drivers!C11',mid if j else 'Drivers!C6','Drivers!C4' if j else mid])
            put(m,'U'+str(r),f'R{r}-Inputs!B21','d')
        i=str(25+j)
        t.write('A'+i,'Final EBIT margin' if j else 'Net sales growth',note)
        put(t,'B'+i,'Calculations!'+('D' if j else 'E')+str(r),'rh')
        put(t,'C'+i,'Calculations!R'+str(r),'p')
        put(t,'D'+i,'Inputs!B21','p')
        put(t,'E'+i,'C'+i+'-D'+i,'d')
        t.write_formula('F'+i,f'=IF(ABS(E{i})<0.000001,"OK","NO ROOT")',teal)
    s=overview
    s.write_row('A2',['Valuation','Bear','Base','Bull'],teal)
    for i,(name,cell,k) in enumerate([('Cost of capital',None,'r'),('Enterprise value',25,'n'),('Equity value',32,'n'),('Perpetual growth / share',36,'ph'),('Exit multiple / share',41,'ph'),('Terminal contribution',37,'r'),('Offer less intrinsic equity',45,'n')],3):
        s.write('A'+str(i),name,note)
        for c,case in zip('BCD',cases.index):put(s,c+str(i),f'{case}!B{cell}' if cell else f'Drivers!{c}21',k)
    for i,(lab,exp,k) in enumerate([('Offer','Inputs!B21','p'),('Net growth','Sensitivity!B25','r'),('Final EBIT %','Sensitivity!B26','r')],4):
        s.write('F'+str(i),lab,note);put(s,'G'+str(i),exp,k)
    s.merge_range('E2:G2','Reverse DCF    /    independent hurdles',teal)
    s.merge_range('A11:G11','The case ranges below show assumptions, not confidence intervals. The offer is a separate benchmark.',note)
    s.write_row('A31',['Base bridge • USD m','Start','Increase','Decrease','Total','Movement','Closing'],teal)
    for i,(lab,expr) in enumerate([('FCFF','Base!B21'),('Terminal','Base!B24'),('EV','Base!B25'),('Cash','Base!B26'),('Investments','Base!B27'),('Debt','Base!B28'),('Claims','Base!B29'),('Retention','Base!B30'),('Equity','Base!B32')],32):
        s.write(f'A{i}',lab,note)
        total=i in (34,40)
        put(s,f'F{i}',expr)
        put(s,f'G{i}',expr if total or i==32 else f'G{i-1}+F{i}')
        put(s,f'B{i}','0' if total or i==32 else f'MIN(G{i},G{i-1})')
        put(s,f'C{i}','0' if total else f'MAX(0,F{i})')
        put(s,f'D{i}','0' if total else f'MAX(0,-F{i})')
        put(s,f'E{i}',expr if total else '0')
    s.write_row('A42',['Per-share ranges','Low','Width','High'],teal)
    for i,(lab,rng) in enumerate([('Perpetuity • cases','B6:D6'),('Exit • cases','B7:D7'),('WACC × g','Sensitivity!B5:F9'),('Margin × growth','Sensitivity!B15:F19')],43):
        s.write('A'+str(i),lab,note)
        put(s,f'B{i}',f'MIN({rng})','p')
        put(s,f'D{i}',f'MAX({rng})','p')
        put(s,f'C{i}',f'D{i}-B{i}','p')
    for typ,first,end,anchor,width,cap,colors in [('column',32,40,'A12',500,'Base valuation waterfall  |  USD m',[None,'#168477','#C66B44','#173952']),('bar',43,46,'D12',455,'Football field  |  USD per share',[None,'#147F78'])]:
        chart=b.add_chart({'type':typ,'subtype':'stacked'})
        for j,color in enumerate(colors,1):
            chart.add_series({'categories':['Value',first-1,0,end-1,0],'values':['Value',first-1,j,end-1,j],'fill':{'color':color} if color else {'none':True},'border':{'none':True}})
        chart.set_title({'name':cap,'name_font':{'size':12}})
        chart.set_legend({'none':True})
        chart.set_size({'width':width,'height':330})
        chart.set_x_axis({'num_font':{'size':8}})
        chart.set_y_axis({'num_font':{'size':8}})
        s.insert_chart(anchor,chart)
    s.merge_range('A48:G48','Sensitivity grids show base-case changes. Check Drivers row 22 before reading results. No acquisition synergies included.',note)
    s=sheet('Sources','05    /    Evidence    •    January data archives have month precision',[14,18,26,62,24])
    s.write_row('A2',['Source','Published','Type','Locator','URL'],teal)
    for i,row in enumerate(pd.read_csv(D/'valuation_sources.csv').fillna('').values,3):
        s.write_row('A'+str(i),row[:4])
        if row[4]:s.write_url('E'+str(i),row[4],string='Open evidence')
    s.merge_range('A14:E14','History is a frozen extract of Phase 2 facts.csv. See docs/valuation.md for definitions, assumptions and rebuild steps.',note)
    b.close()

