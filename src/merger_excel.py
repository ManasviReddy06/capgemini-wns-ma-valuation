"""Excel workbook rendering the executable ledger with a single live scenario."""
import re
import xlsxwriter
import pandas as pd
from xlsxwriter.utility import xl_col_to_name as col
from src.merger import cases,names,D,O

def export(data):
    v,ref,ledger=data['Midpoint']
    book=xlsxwriter.Workbook(O/'Capgemini_WNS_merger.xlsx')
    def fmt(**kw):return book.add_format(dict(font_name='Calibri',font_size=10,valign='vcenter',**kw))
    top=fmt(bg_color='#102D45',font_color='white',bold=True,indent=1)
    bar=fmt(bg_color='#11665F',font_color='white',bold=True,text_wrap=True,indent=1)
    info=fmt(bg_color='#EAF2F6',font_color='#264760',text_wrap=True,indent=1)
    alert=fmt(bg_color='#FFF0D6',font_color='#904506',text_wrap=True,indent=1)
    choice=fmt(bg_color='#FFF0BE',font_color='#123FC0',bold=True,align='center')
    bad=fmt(bg_color='#FFCDD0',font_color='#8C1535',bold=True)
    good=fmt(bg_color='#D2F3E7',font_color='#045D49',bold=True,align='center')
    num={}
    for unit,pattern in dict(m='#,##0.00',pct='0.00%',sh='0.000000',i='#,##0',n='0',eps='"€"0.00',usd='"$"0.00',x='0.00"x"').items():
        for t,(color,bg) in {'raw':('#184BC2','#EFF5FF'),'edit':('#1245B5','#FFF3D5'),'calc':('#122D43','#FFFFFF'),'ref':('#006D57','#F5FAF9'),'total':('#095850','#D9F0ED')}.items():
            num[unit,t]=fmt(num_format=pattern+';('+pattern+');"–"',font_color=color,bg_color=bg,bold=t=='total',indent=1)
    sheets={}
    def sheet(tab,title,widths,heads):
        s=book.add_worksheet(tab);sheets[tab]=s
        s.hide_gridlines(2);s.set_zoom(85);s.freeze_panes(3,1)
        s.set_landscape();s.fit_to_pages(1,2 if tab=='Inputs' else 1)
        s.set_default_row(21)
        for i,width in enumerate(widths):s.set_column(i,i,width)
        s.merge_range(0,0,0,len(widths)-1,title,top);s.set_row(0,34)
        s.write_row('A3',heads,bar);s.set_row(2,32)
        s.set_footer('&LANNOUNCEMENT VIEW    /    07 JUL 2025&R&P  /  &N')
        if tab not in ('Control','Summary','Sources'):
            s.write_url('A2','internal:Control!A1',string='Change scenario')
            s.write_formula('B2','=Control!B2',info,'Midpoint')
        return s
    years=[str(i) for i in range(2026,2031)]
    dash=sheet('Summary','CAPGEMINI    /    WNS     •     Acquisition economics     |     7 July 2025',[38,17]+[15]*5,['Selected outputs','Unit']+years)
    dash.write_url('A2','internal:Control!B2',string='Scenario control    →')
    dash.write_formula('B2','=Control!B2',info,'Midpoint')
    dash.write('C2','Integrity',info)
    dash.write_formula('D2','=Checks!B24',good,'PASS')
    dash.conditional_format('D2',{'type':'text','criteria':'containing','value':'FAIL','format':bad})
    dash.merge_range('E2:G2','Year-end close assumed  •  EUR m',info)
    s=sheet('Control','01   /   Scenario selection    •    use the amber dropdown in B2',[35,18,13]+[14]*5+[15,31],['Driver','See active in I','Unit']+names+['Active','Basis'])
    s.write('A2','Select scenario',top);s.write('B2','Midpoint',choice)
    s.data_validation('B2',{'validate':'list','source':names})
    s.merge_range('C2:J2','Blue on amber = analyst input     •     Blue on pale blue = evidence or frozen history     •     Green = linked value',info)
    for i,(key,row) in enumerate(cases.iterrows(),4):
        s.write(f'A{i}',row.label,info);s.write(f'C{i}',row.unit,info)
        unit='m' if row.unit=='EURm' else 'pct'
        s.write_row(f'D{i}',[row[n] for n in names],num[unit,'edit'])
        s.write_formula(f'I{i}',f'=INDEX(D{i}:H{i},1,MATCH($B$2,$D$3:$H$3,0))',num[unit,'total'],v[key])
        s.write(f'J{i}',row.source,info);s.set_row(i-1,31)
    s.merge_range('A19:J19','Midpoint, Low and High use announced exit targets. All timing, margins, financing rates and implementation spending are assumptions.',alert)
    s.merge_range('A20:J20','Downside captures less and takes longer. Zero retains implementation costs. Inputs B92 scales selected benefits only. Check integrity after edits.',info)
    s.merge_range('A21:J21','Firm value uses the frozen Phase 3 base regardless of scenario. Change Inputs B90 for independent valuation stress. No actual closing evidence is used.',info)
    for i,tab in enumerate(['Summary','Inputs','Calendar','Deal','Opening','Acquirer','Benefits','Purchase','Funding','Earnings','Cashflow','Balance','Economics','Checks','Sources']):
        s.write_url(22+i%5,(i//5)*3,'internal:'+tab+'!A1',string=tab+'    →')
    simple=['Inputs','Deal','Opening','Economics']
    desc={'Inputs':'02    /    Public evidence and analyst inputs','Calendar':'03    /    WNS   •   March annual amounts above, December calendar amounts below',
    'Deal':'04    /    Consideration, refinancing and uses of cash','Opening':'05    /    Illustrative 31 December 2025 close and purchase accounting',
    'Acquirer':'06    /    Capgemini without acquisition','Benefits':'07    /    Synergy ramp, integration and cash realization',
    'Purchase':'08    /    Fair value amortization, deferred taxes and leases','Funding':'09    /    Debt roll-forward and interest',
    'Earnings':'10    /    Consolidated income statement and attribution','Cashflow':'11    /    Consolidated statement of cash flows',
    'Balance':'12    /    Group financial position and returns','Economics':'13    /    Buyer NPV and break-even price as at announcement',
    'Checks':'14    /    Financial controls    •    residuals should equal zero'}
    for tab,heading in desc.items():
        if tab in simple:
            sheet(tab,heading,[44,19,16,65],['Item','Value','Unit','Evidence or interpretation'])
        else:
            ss=sheet(tab,heading,[42,16]+[15]*5,['EUR m unless marked','FY26' if tab=='Calendar' else '']+(['FY27','FY28','FY29','FY30','FY31'] if tab=='Calendar' else years))
            if tab=='Calendar':ss.write_row('C9',['','','','',''])
    notes={'premium':'Ordinary price / July 3 close less one. VWAP references in Inputs.',
    'fd':'Maximum awards. Ungranted reserve excluded. See SEC and AGR.',
    'evfd':'March net debt proxy. Includes contingent service awards at face.',
    'grossgap':'Different measurement dates. No forced balancing to rounded terms.',
    'capacity':'Commitment less securities, closing awards, WNS debt and June bond.',
    'bond':'The buyer bond is replacement financing, not incremental leverage.',
    'draw':'Long-term takeout assumed at close. Bridge is not counted twice.',
    'later':'Future service payments are excluded from the closing uses.',
    'netbook':'Existing WNS goodwill is eliminated. Existing intangibles retained.',
    'cost':'Assume all closing unit cash represents pre-combination service.',
    'groupcash':'Includes WNS cash received. Only acquirer cash funds the deal.',
    'geq':'WNS historical equity eliminated. Closing fees reduce group equity.',
    'dta':'DTL on book step-ups at assumed unchanged tax basis.',
    'evclose':'Closing consideration plus debt less estimated liquid assets.',
    'stand':'Frozen DCF less assumed pre-announcement equity outflows.',
    'npv':'Standalone equity + synergy PV less all incremental acquisition cash.',
    'capture':'Common realization of selected sales and savings with selected ramp.',
    'maxprice':'Same dollar price on every right. Timing held constant.',
    'finite':'Ten years of benefits, no terminal release of working capital.',
    'required27':'Holds interest and prior-year cash sweep fixed.',
    'gap26':'Difference in rates. 1.00% represents one percentage point.',
    'gap27':'Difference in rates. 1.00% represents one percentage point.'}
    for row in ledger.itertuples():
        s=sheets[row.sheet];i=row.row-1;j=row.column-1
        if row.unit=='band':
            s.merge_range(i,0,i,3,row.label,bar);continue
        s.write(i,0,{'REV':'Revenue','OM':'Operating margin amount','ST':'Short-term debt','IA':'Book intangible assets','GW':'Goodwill','TE':'Equity including minority interests','LIAB':'Total liabilities','LEASE':'Total lease liabilities','LONG':'Long-term debt','DAI':'D&A plus impairment','NI':'Consolidated profit','OWN':'Owner earnings','FIN':'Net financial result','DIV':'Dividends paid','LEASEINT':'Lease interest','INTEREST':'Borrowing interest'}.get(row.label,row.label),info)
        if row.sheet in simple:
            unit={'eps':'EUR / share','sh':'millions','pct':'%','usd':'USD/share','i':'native','m':'EUR m','n':'years'}.get(row.unit,row.unit)
            if (row.sheet=='Deal' and row.row in (6,7,9,11,12,13,14,15,16,17,18)) or (row.sheet=='Opening' and 18<=row.row<=23) or row.key in ['headline','grossref','wcleft','dcfeq','sharecash','early']:unit='USD m'
            if row.sheet=='Inputs' and 50<=row.row<=64:unit='USD 000'
            if row.sheet=='Inputs' and 101<=row.row<=105:unit='USD m'
            if row.key=='fx':unit='USD/EUR'
            if row.key=='timing':unit='years'
            if row.key=='disc':unit='factor'
            if row.key=='factor':unit='EUR m / $1'
            s.write(i,2,unit,info);s.write(i,3,row.note or notes.get(row.key,''),info)
            s.set_row(i,27)
        if row.formula:
            typ='ref' if row.formula.count('!')==1 else 'calc'
            if re.sub('[0-9]+$','',row.key) in ['fdusd','good','draw','gassets','npv','capture','maxprice','needed','syn','netbenefit','ebit','ebitda','gni','neps','acc','post','loan','free','endcash','assets','equity','lev','roic','checksu','checkopen','cost','uses','totalia']:typ='total'
            formula = 'IF(Inputs!B6>0,Inputs!B5/Inputs!B6-1,"INVALID")' if row.key=='premium' else row.formula
            s.write_formula(i,j,'='+formula,num[row.unit,typ],row.value)
        else:
            typ='edit' if row.sheet=='Inputs' and 66<=row.row<=89 or row.key in ['scale','arate'] else 'raw'
            s.write(i,j,row.value,num[row.unit,typ])
    s=sheets['Calendar']
    s.write('A14','EUR calendar periods above (rows 9–13)',bar)
    s.write_row('C14',years,bar)
    s.merge_range('A16:G16','FY26–31 are full annual equivalents. CY26 = 25% of March FY26 plus 75% of March FY27. Apply the same convention thereafter.',info)
    s.merge_range('A17:G17','Inputs B16 fixes both the balance sheet and flow FX rate. No translation reserve or realized FX gain is forecast.',info)
    for tab,msg in {'Funding':'Opening debt × coupon. Year-end mandatory repayments precede a capped excess cash sweep. Legacy borrowing stays outstanding.',
    'Purchase':'Straight-line PPA amortization. WNS lease expense splits into ROU depreciation and financing. No new tax basis is assumed.',
    'Cashflow':'Interest is classified in financing. Replacement ROU additions are noncash. No buyout cash flows repeat after opening.',
    'Earnings':'Other operating costs include integration, award expense and amortization. Normalization follows the Note 11 convention by analogy.',
    'Balance':'Remaining assets roll from opening carrying values and operating investment. Lease and nondebt liability balances are held flat.',
    'Benefits':'End-period run rates are averaged with prior exit rates. Annual realized benefits differ from exit run rates.'}.items():
        i=int(ledger[ledger.sheet==tab].row.max())+2
        sheets[tab].merge_range(f'A{i}:G{i}',msg,info);sheets[tab].set_row(i-1,32)
    s=sheets['Checks']
    controls=[
        ('Sources / uses and awards','ABS(Deal!B33)+ABS(Deal!B11-Deal!B12-Deal!B13)'),
        ('Pre-close balance sheets','ABS(Opening!B16)+ABS(Opening!B22)'),
        ('PPA, opening BS and cash','ABS(Opening!B33)+ABS(Opening!B41)+ABS(Opening!B42)'),
        ('NPV vs maximum price','ABS(Economics!B20)'),
        ('Issuance and liquidity shortfall','MAX(0,Deal!B31-Inputs!B17,-Deal!B26,Inputs!B19-Opening!B13,Inputs!B87-Opening!B36)'),
        ('Goodwill / net assets validity','MAX(0,-Opening!B32,-Opening!B34,-Opening!B19)'),
        ('Scenario ramp and rate validation','IF(AND(MIN(Control!I4:I17)>=0,MAX(Control!I6:I8,Control!I12:I17)<=1,Control!I11>0,Control!I12<=Control!I13,Control!I13<=Control!I14,Control!I15<=Control!I16,Control!I16<=Control!I17),0,1)'),
        ('Missing numerical inputs','IF(AND(COUNT(Inputs!B5:B105)=97,COUNT(Control!D4:H17)=70,COUNT(Calendar!B4:G8)=30),0,1)'),
        ('Errors or invalid driver bounds','IF(AND(MIN(Inputs!B74:B76)>0,Inputs!B16>0,Inputs!B5>0,Inputs!B6>0,Inputs!B93>=0,Inputs!B45>0,Inputs!B46>=Inputs!B45,MIN(Inputs!B68:B70,Inputs!B83:B86,Inputs!B92,Inputs!B15,Inputs!B19)>=0,MAX(Inputs!B68:B70,Inputs!B83:B86,Inputs!B15)<=1,MIN(Balance!C7:G7)>=0),0,1)'),
        ('Annual equations • largest residual','MAX(MAX(C4:G12),-MIN(C4:G12))')]
    for i,(lab,expr) in enumerate(controls,13):
        s.write(f'A{i}',lab,info);s.write_formula(f'B{i}','='+expr,num['sh','calc'],0)
    s.write('A24','Combined integrity gate',bar)
    s.write_formula('B24','=IFERROR(IF(AND(COUNT(B13:B22)=10,MAX(B13:B22)<0.000001),"PASS","FAIL"),"FAIL")',good,'PASS')
    s.conditional_format('B24',{'type':'text','criteria':'containing','value':'FAIL','format':bad})
    s.merge_range('A26:G26','A FAIL requires review before interpretation. Zero balance checks establish arithmetic consistency only.',alert)
    summary=[('Group revenue','sales','m'),('EBITDA incl. PPA add-back','ebitda','m'),('Reported EBIT','ebit','m'),('Reported diluted EPS','deps','eps'),
        ('Standalone normalized EPS','aneps','eps'),('Group normalized EPS','neps','eps'),('Reported EPS change','acc','pct'),
        ('Normalized • before synergies','pre','pct'),('Normalized • after synergies','post','pct'),
        ('Group cash','endcash','m'),('Acquisition borrowing','loan','m'),('Net debt / EBITDA','lev','x'),
        ('Interest coverage','cover','x'),('ROIC','roic','pct')]
    for r,(lab,key,unit) in enumerate(summary,4):
        dash.write('A'+str(r),lab,info)
        dash.write('B'+str(r),{'m':'EUR m','eps':'EUR/share','pct':'%','x':'times'}[unit],info)
        for j in range(1,6):
            k=key+str(j)
            dash.write_formula(r-1,j+1,'='+ref[k],num[unit,'total' if r in [10,11,12] else 'ref'],v[k])
    dash.merge_range('A19:G19','Acquisition test    /    announced EPS comparisons are before synergies in 2026 and after synergies in 2027',bar)
    for i,(lab,k,unit,desc) in enumerate([
        ('Normalized 2026 less expectation','gap26','pct','Pre-synergy change less 4%'),
        ('Normalized 2027 less expectation','gap27','pct','Post-synergy change less 7%'),
        ('Gross rights value','fdusd','m','USD m  •  maximum award basis'),
        ('New goodwill','good','m','EUR m  •  illustrative allocation'),
        ('Net present value','npv','m','EUR m  •  flat benefits after 2030'),
        ('Benefit sunset in 2035','finite','m','EUR m  •  no perpetual value'),
        ('Required realization','capture','pct','Above 100% exceeds selected run-rate targets'),
        ('Maximum justified price','maxprice','usd','USD per share  •  zero NPV'),
        ('Offer price','price','usd','USD cash per ordinary share')],20):
        dash.write('A'+str(i),lab,info)
        dash.write_formula('B'+str(i),'='+ref[k],num[unit,'total'],v[k])
        dash.merge_range(f'C{i}:G{i}',desc,info)
    dash.conditional_format('B24:B25',{'type':'cell','criteria':'<','value':0,'format':bad})
    dash.conditional_format('B26',{'type':'cell','criteria':'>','value':1,'format':bad})
    chart=book.add_chart({'type':'column'})
    for r,color in [(10,'#B66445'),(12,'#127870')]:
        chart.add_series({'name':['Summary',r-1,0],'categories':['Summary',2,2,2,6],'values':['Summary',r-1,2,r-1,6],'fill':{'color':color},'border':{'none':True}})
    chart.set_y_axis({'num_format':'0%'});chart.set_x_axis({'label_position':'low'})
    chart.set_legend({'position':'bottom'});chart.set_size({'width':740,'height':258})
    chart.set_title({'name':'EPS change against Capgemini standalone','name_font':{'size':12}})
    dash.insert_chart('A30',chart)
    s=sheet('Sources','15    /    Evidence register     •     cutoff 7 July 2025',[14,18,42,62,22],['ID','Date or vintage','Document','Section','Evidence'])
    for i,row in enumerate(pd.read_csv(D/'merger_evidence.csv').values,3):
        s.write_row('A'+str(i+1),row[:4],info);s.set_row(i,43)
        if row[4].startswith('http'):s.write_url('E'+str(i+1),row[4],string='Open evidence')
        else:s.write('E'+str(i+1),'Project CSV',info)
    book.close()


