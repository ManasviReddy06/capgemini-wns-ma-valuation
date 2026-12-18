"""Phase 5 formula ledger. Keys resolve to Python scalars and native Excel cells."""
from pathlib import Path
import re
import pandas as pd
from xlsxwriter.utility import xl_col_to_name
D=Path('data/original')
O=Path('outputs/merger')
O.mkdir(exist_ok=True)
cases=pd.read_csv(D/'merger_cases.csv',index_col=0)
names=list(cases.columns[2:-1])
stat=pd.read_csv('outputs/statements.csv').set_index(['company','end'])
c=stat.loc['Capgemini','2024-12-31']
w=stat.loc['WNS','2025-03-31']
forecast=pd.read_csv('outputs/valuation/forecast.csv').query("case=='Base'")
dcf=pd.read_csv('outputs/valuation/values.csv').set_index('case').loc['Base']

def model(case='Midpoint',change=None):
    change=change or {}
    v={};addr={};cells=[];positions={};counts={}
    def inputcell(key,value,tab,row,column):
        addr[key]=tab+'!'+xl_col_to_name(column-1)+str(row)
        v[key]=float(change.get(key,value))
    for r,(k,a) in enumerate(cases.iterrows(),4):
        inputcell(k,a[case],'Control',r,9)
    def add(key,label,formula,unit='m',src='',period=None):
        k=key if period is None else key+str(period)
        if k in v:raise KeyError(k)
        if (tab,key) not in positions:
            counts[tab]=counts.get(tab,3)+1
            positions[tab,key]=counts[tab]
        row=positions[tab,key]
        column=2 if period is None else period+2
        excel=''
        if isinstance(formula,str):
            if k in change: raise ValueError(f'Calculated field override: {k}')
            expr=formula if period is None else formula.replace('@',str(period)).replace('~',str(period-1))
            excel=re.sub(r'[a-z][a-z0-9_]*',lambda m:addr[m[0]] if m[0] in addr else m[0].upper(),expr).replace('**','^')
            val=float(eval(expr,{'__builtins__':{},'min':min,'max':max,'abs':abs},v))
        else:
            val=float(change.get(k,formula))
        inputcell(k,val,tab,row,column)
        cells.append((tab,row,column,k,label,unit,v[k],excel,src))
    def section(label):
        counts[tab]=counts.get(tab,3)+1
        cells.append((tab,counts[tab],1,'',label,'band',None,'',''))
    tab='Inputs'
    section('01    Public terms   /   USD per share, shares in millions unless noted')
    for args in [
        ('price','Cash per ordinary share',76.50,'usd','A07 / SEC • USD'),
        ('close','July 3 NYSE close',65.38,'usd','QUOTE • USD'),
        ('prem30','30-day VWAP premium',.27,'pct','A07 • rounded'),
        ('prem90','90-day VWAP premium',.28,'pct','A07 • rounded'),
        ('headline','Announced securities value',3300,'m','A07 • USD m rounded'),
        ('grossref','Gross obligations incl. RSUs',400,'m','A07 • USD m approximate'),
        ('common','June ordinary shares',42.893906,'sh','AGR • 42,893,906 / 1m. Zero treasury'),
        ('vest','Vested unexercised units',1.160368,'sh','AGR • 1,160,368 / 1m'),
        ('unvest','Unvested at max performance',1.973649,'sh','AGR • 1,973,649 / 1m'),
        ('reserve','Ungranted reserve excluded',.05,'sh','AGR • 50,000 / 1m'),
        ('accel','Conditional accelerated fraction',.20,'pct','SEC • assumes written acknowledgements'),
        ('fx','USD per EUR',1.1767,'sh','FX • July 4, held constant for translation'),
        ('facility','Committed bridge',4000,'m','A07 • EUR m capacity'),
        ('legacy','June buyer bond refinancing',800,'m','A07 • EUR m, common to both cases'),
        ('cashuse','Planned cash deployed',1000,'m','A07 • around EUR 1bn'),
        ('goal26','2026 pre-synergy expectation',.04,'pct','A07 • comparison only'),
        ('goal27','2027 post-synergy expectation',.07,'pct','A07 • comparison only')]:add(*args)
    section('02    Capgemini   /   December 2024, EUR m')
    for metric in 'REV EBIT OM CASH ASSETS TE LIAB GW IA ST LONG LEASE DAI CAPEX FIN OWN NI DIV INTEREST LEASEINT'.split():
        add('cg'+metric.lower(),metric,c[metric],'m','P2 / CG24 • native sign')
    for key,label,val,source in [('funds','Cash management assets',268,'22'),('rou','ROU annual charge proxy',297,'15'),
        ('basic','Ordinary shares (m)',170.201409,'11'),('dil','Diluted shares (m)',176.375256,'11'),
        ('pream','Legacy acquired amortization',125,'8'),('cgsbc','Share compensation',231,'8')]:
        add(key,label,val,'sh' if key in ['basic','dil'] else 'm','CG24 • note '+source)
    section('03    WNS   /   March 2025, USD thousands')
    for metric in 'REV CASH ASSETS GW IA LIAB EQUITY ST LONG LEASE'.split():
        add('wn'+metric.lower(),metric,w[metric],'i','P2 / W25 • USD thousands')
    for k,label,val in [('inv','Current investments',156913),('rent','Operating lease cost',45326),('wrou','ROU carrying reduction',29602),('wam','Acquired amortization proxy',28472),('wsbc','Stock compensation',37542)]:
        add(k,label,val,'i','W25 • USD thousands')
    section('04    Analyst assumptions   /   editable inputs')
    for key,label,num,unit,reason in [
        ('tfee','Advisory and closing costs',35,'m','EUR m expensed at close, no tax relief'),
        ('cashyield','Foregone cash yield',.0225,'pct','On deployed cash only'),
        ('tax','Buyer and incremental tax rate',.28,'pct','Rounded FY24 buyer rate'),
        ('wtax','Target operating tax',.21,'pct','P3 normalized tax'),
        ('ppatax','Tax on intangible step-up',.25,'pct','No tax basis uplift'),
        ('cr','Customer relationships / sales',.65,'pct','Incremental over retained book values'),
        ('tech','Technology / sales',.15,'pct','Incremental over retained book values'),
        ('brand','Trade name / sales',.05,'pct','Incremental over retained book values'),
        ('clife','Customer years',12,'n','Straight line'),
        ('tlife','Technology years',5,'n','Straight line'),
        ('blife','Brand years',3,'n','Straight line'),
        ('cg25','2025 sales growth',0,'pct','Midpoint of A07 outlook, flat FX'),
        ('op25','2025 operating margin',.134,'pct','A07 outlook midpoint, before other items'),
        ('growth','Buyer growth from 2026',.03,'pct','Modest recovery'),
        ('opex','Buyer other operating expense / sales',.025,'pct','Near 2024 reported 2.62%'),
        ('capwc','Buyer incremental WC',.10,'pct','Of sales change'),
        ('caprate','Buyer gross capex ratio',.015,'pct','Near FY24 1.43%'),
        ('pay','Annual standalone capital returns',.65,'pct','Of owner profit incl. cash buybacks'),
        ('sywc','Incremental WC on cross-sales',.12,'pct','P3 base ratio'),
        ('repay','Mandatory annual principal',.10,'pct','Of original transaction debt'),
        ('sweep','Share of residual cash swept',.50,'pct','After distributions and mandatory service'),
        ('floor','Minimum group cash',1200,'m','EUR m liquidity safeguard'),
        ('legacyrate','Pre-close WNS borrowing cost',.056,'pct','P3 pre-tax rate'),
        ('sharecash','Estimated interim buybacks USD m',46,'m','Approx. 0.703m net decline at July 3 quote'),
        ('dcfeq','Standalone July equity USD m',dcf.equity,'m','P3 • enterprise DCF plus July adjustments'),
        ('oldfd','P3 gross rights count (m)',dcf.shares,'sh','P3 • comparison only'),
        ('scale','Synergy multiplier',1,'pct','Manual sensitivity, 100% = selected path'),
        ('arate','Cash payment PV rate',.0225,'pct','EUR cash opportunity cost'),
        ('wcleft','WNS FY26 annual increase in WC',forecast.iloc[0].delta_wc/forecast.iloc[0].fraction,'m','P3 • USD m full-year')]:
        add(key,label,num,unit,reason)
    section('05    Supporting balance sheet details   /   reporting currency in millions')
    for k,label,num,note in [('capca','Buyer current assets',c.CA,'P2 EUR m'),('capppe','Buyer PP&E',755,'CG24 PDF 382 EUR m'),
        ('caprou','Buyer ROU assets',862,'CG24 PDF 382 EUR m'),('capcl','Buyer current liabilities',c.CL,'P2 EUR m'),
        ('caplc','Buyer current leases',c.LC,'P2 EUR m'),('tgca','Target current assets',w.CA/1000,'P2 USD thousands / 1000'),
        ('tgppe','Target PP&E',80.811,'W25 USD 80,811 thousand / 1000'),('tgrou','Target ROU assets',186.835,'W25 USD 186,835 thousand / 1000'),
        ('tgcl','Target current liabilities',w.CL/1000,'P2 USD thousands / 1000'),('tglc','Target current leases',w.LC/1000,'P2 USD thousands / 1000')]:
        add(k,label,num,'m',note)
    tab='Calendar'
    for j,r in enumerate(forecast.itertuples()):
        for k,lab,num in [('sales','Revenue',r.annual_revenue),('op','EBIT',r.ebit/r.fraction),('dep','D&A',r.da/r.fraction),('cx','Capex',r.capex/r.fraction),('wc','WC investment',r.delta_wc/r.fraction)]:
            add('fy'+k,'USD m • '+lab,num if k!='wc' or j else 'wcleft',period=j)
    for j in range(1,6):
        for k,lab in [('sales','Revenue'),('op','EBIT'),('dep','D&A'),('cx','Capex'),('wc','WC investment')]:
            add('cy'+k,'EUR m • '+lab,'(fy'+k+'~*0.25+fy'+k+'@*0.75)/fx',period=j)
    from math import isfinite
    if not all(map(isfinite,v.values())):
        raise ValueError('Nonfinite deal input')
    if any(v[k]<=0 for k in ('fx','close','clife','tlife','blife','basic','dil','hurdle','wnrev')):
        raise ValueError('Nonpositive denominator')
    if any(v[k]<0 for k in ('price','scale','intcost','salescap','savecap','coupon','salesrun','saverun','cashuse')):
        raise ValueError('Negative transaction input')
    if any(not 0<=v[k]<=1 for k in ('accel','repay','sweep','cm','pay','tax','wtax','ppatax')):
        raise ValueError('Rate outside supported range')
    # Zero consideration is the lower bracket for reverse valuation.
    # The interactive offer controls separately require a positive price.
    if v['arate'] < 0 or v['tax'] >= 1 or v['dil'] < v['basic']:
        raise ValueError('Invalid discount rate, tax denominator or diluted shares')
    for prefix in ('ramp', 'cost'):
        if not 0 <= v[prefix+'1'] <= v[prefix+'2'] <= v[prefix+'3'] <= 1:
            raise ValueError('Realization ramps must be nondecreasing fractions in [0, 1]')
    tab='Deal'
    section('01    Terms    /    all USD millions until translated')
    for k,lab,e,u in [
        ('premium','Premium to July 3','price/close-1','pct'),
        ('basicusd','Ordinary share payment','common*price','m'),
        ('gap','Difference to rounded $3.3bn','basicusd-headline','m'),
        ('fd','Gross fully diluted shares (m)','common+vest+unvest','sh'),
        ('fdusd','Gross fully diluted value','fd*price','m'),
        ('oldgap','P3 excess share proxy (m)','oldfd-fd','sh'),
        ('rsu','Gross award exposure','(vest+unvest)*price','m'),
        ('upfront','Vested plus accelerated cash','(vest+unvest*accel)*price','m'),
        ('defer','Remaining service awards','rsu-upfront','m'),
        ('wdebt','Refinanced target debt','(wnst+wnlong)/1000','m'),
        ('netdebt','March net financial debt','wdebt-(wncash+inv)/1000','m'),
        ('evcash','March EV • ordinary only','basicusd+netdebt','m'),
        ('evfd','March EV • gross rights basis','fdusd+netdebt','m'),
        ('grossgap','Debt + RSUs less rounded $400m','wdebt+rsu-grossref','m'),
        ('cost','Closing consideration EUR m','(basicusd+upfront)/fx','m'),
        ('later','Service awards EUR m','defer/fx','m')]:add(k,lab,e,u)
    section('02    Illustrative sources and uses   /   EUR millions')
    for k,lab,e in [
        ('useq','Share purchases','basicusd/fx'),('useaw','Closing awards','upfront/fx'),('refi','Refinance WNS borrowings','wdebt/fx'),
        ('uses','Acquisition uses including fees','useq+useaw+refi+tfee'),
        ('draw','Acquisition debt issued','uses-cashuse'),('sources','Cash plus new acquisition debt','cashuse+draw'),
        ('fulluse','Program uses incl. legacy bond','uses+legacy'),('fullsrc','Program cash plus debt','cashuse+draw+legacy'),
        ('capacity','Bridge headroom before fees','facility-(fulluse-tfee)'),
        ('bond','Total issuance incl. legacy bond','draw+legacy'),
        ('commit','Bridge scope at announced amounts','(headline+grossref)/fx+legacy'),
        ('checksu','Sources less uses','fullsrc-fulluse')]:add(k,lab,e)
    tab='Opening'
    section('01    Capgemini FY25 standalone roll to December    /    EUR m')
    for k,lab,e in [
        ('crev','Capgemini FY25 sales','cgrev*(1+cg25)'),('cebit','FY25 operating profit','crev*(op25-opex)'),
        ('minor','Minority earnings','cgni-cgown'),('cni','Consolidated earnings','(cebit+cgfin)*(1-tax)'),
        ('ret','Dividends and buybacks','(cni-minor)*pay'),('cw','Buyer WC build','(crev-cgrev)*capwc'),
        ('cx','Buyer capex','crev*caprate'),('cd','Borrowings after like-for-like refi','cgst+cglong-legacy+legacy'),
        ('ccash','Buyer cash before purchase','cgcash+cni+cgdai-cw-cx-rou-ret'),
        ('casset','Buyer assets before purchase','cgassets+ccash-cgcash+cw+cx-cgdai+rou'),
        ('ceq','Buyer equity incl. NCI','cgte+cni-ret'),
        ('ccheck','Standalone BS residual','casset-cgliab-ceq')]:add(k,lab,e)
    section('02    April to December WNS roll   /   USD m')
    for k,lab,e in [
        ('wni','Nine-month net income','(fyop0-wdebt*legacyrate)*0.75*(1-wtax)'),
        ('wcash','December target cash','wncash/1000+wni+0.75*(fydep0-fycx0-fywc0)-sharecash'),
        ('wa','Target total assets','wnassets/1000+wcash-wncash/1000+0.75*(fywc0+fycx0-fydep0)'),
        ('we','Target equity','wnequity/1000+wni-sharecash'),('wcheck','Target BS residual','wa-wnliab/1000-we'),
        ('evclose','Closing EV • PPA scope USD m','cost*fx+wdebt-wcash-inv/1000')]:add(k,lab,e)
    section('03    Purchase price allocation   /   EUR m')
    for k,lab,e in [
        ('netbook','Net book assets excluding old GW','(we-wngw/1000)/fx'),
        ('customer','Customer relationship uplift','fysales0/fx*cr'),('software','Technology uplift','fysales0/fx*tech'),
        ('namefv','Brand uplift','fysales0/fx*brand'),('uplift','Total incremental intangibles','customer+software+namefv'),
        ('dta','Opening deferred tax liability','uplift*ppatax'),('netfair','Identifiable net assets','netbook+uplift-dta'),
        ('good','New goodwill','cost-netfair'),('checkppa','Purchase allocation residual','netfair+good-cost'),
        ('oldia','WNS remaining book intangibles','(wnia/1000-0.75*wam/1000)/fx'),
        ('totalia','Target intangibles at fair value','oldia+uplift'),
        ('groupcash','Opening group cash','ccash+wcash/fx+draw-cost-refi-tfee'),
        ('groupdebt','Opening group financial debt','cd+draw'),
        ('gassets','Opening group assets','casset+wa/fx-wngw/1000/fx+uplift+good-cashuse'),
        ('gliab','Opening group liabilities','cgliab+wnliab/1000/fx-refi+dta+draw'),
        ('geq','Opening group equity incl. NCI','ceq-tfee'),
        ('checkopen','Opening group BS residual','gassets-gliab-geq'),
        ('checkclose','Closing cash residual','groupcash-ccash-wcash/fx+cashuse')]:add(k,lab,e)
    section('04    Opening operating balances   /   combined EUR m')
    for k,lab,e in [
        ('circulating','Noncash current assets excluding funds','capca-cgcash-funds+cw+(tgca-(wncash+inv)/1000+0.75*fywc0)/fx'),
        ('property','PP&E and capital spending pool','capppe+cx-cgdai+rou+pream+(tgppe+0.75*(fycx0-fydep0+wam/1000))/fx'),
        ('rights','Right-of-use assets','caprou+tgrou/fx'),
        ('resassets','Other noncurrent assets','cgassets-capca-capppe-caprou-cggw-cgia+(wnassets/1000-tgca-tgppe-tgrou-(wngw+wnia)/1000)/fx'),
        ('shortops','Operating current liabilities','capcl-cgst-caplc+(tgcl-wnst/1000-tglc)/fx'),
        ('longops','Other noncurrent liabilities','cgliab-capcl-cglong-cglease+caplc+(wnliab/1000-tgcl-(wnlong+wnlease)/1000+tglc)/fx')]:
        add(k,lab,e)
    for j in range(1,6):
        def block(title,rows):
            nonlocal tab
            tab=title
            for line in rows:
                k,lab,e,*u=line
                add(k,lab,e,u[0] if u else 'm',period=j)
        block('Acquirer',[
            ('asales','Standalone revenue',('crev' if j==1 else 'asales~')+'*(1+growth)'),
            ('aom','Operating margin amount','asales@*op25'),
            ('aother','Other operating costs','asales@*opex'),
            ('aebit','Statutory operating profit','aom@-aother@'),
            ('aint','Gross interest incl. leases','-cginterest-cgleaseint'),
            ('afin','Other financial income net','cgfin+aint@'),
            ('aebt','Pretax income','aebit@+afin@-aint@'),
            ('ani','Parent profit','aebt@*(1-tax)-minor'),
            ('anorm','Normalized parent earnings','ani@+aother@*(1-tax)'),
            ('aeps','Basic EPS','ani@/basic','eps'),('adeps','Diluted EPS','ani@/dil','eps'),
            ('aneps','Normalized EPS','anorm@/basic','eps'),
            ('acx','Gross capex','asales@*caprate'),
            ('awc','Operating WC investment','(asales@-'+('crev' if j==1 else 'asales~')+')*capwc'),
            ('distrib','Parent dividends and buybacks','ani@*pay')])
        block('Benefits',[
            ('rr','Revenue exit ramp',('ramp'+str(j)) if j<=3 else '1','pct'),
            ('sr','Savings exit ramp',('cost'+str(j)) if j<=3 else '1','pct'),
            ('runrev','Exit sales run-rate','salesrun*salescap*rr@*scale'),
            ('runsave','Exit cost run-rate','saverun*savecap*sr@*scale'),
            ('avgrev','Recognized sales','(runrev@+'+('0' if j==1 else 'runrev~')+')/2'),
            ('avgcost','Recognized savings','(runsave@+'+('0' if j==1 else 'runsave~')+')/2'),
            ('contrib','Sales operating profit','avgrev@*cm'),
            ('syn','Pretax synergy EBIT','avgcost@+contrib@'),
            ('buildwc','Synergy working capital','(avgrev@-'+('0' if j==1 else 'avgrev~')+')*sywc'),
            ('integration','Integration costs',['intcost*0.6','intcost*0.3','intcost*0.1','0','0'][j-1]),
            ('staff','Post-combination award expense','later/3' if j<=3 else '0'),
            ('after','After-tax operating benefits','syn@*(1-tax)-buildwc@'),
            ('outlay','After-tax implementation costs','integration@*(1-tax)+staff@'),
            ('netbenefit','Net incremental free cash','after@-outlay@'),
            ('year','Years from announcement',f'(DATE({2025+j},12,31)-DATE(2025,7,7))/365'.replace('DATE('+str(2025+j)+',12,31)-DATE(2025,7,7)',str((pd.Timestamp(2025+j,12,31)-pd.Timestamp(2025,7,7)).days)),'sh'),
            ('benefitpv','PV of recurring ramp','after@/(1+hurdle)**year@'),
            ('costpv','PV of implementation costs','outlay@/(1+arate)**year@')])
        block('Purchase',[
            ('customeram','Customer amortization',f'min(1,max(0,clife-{j-1}))*customer/clife'),
            ('techam','Technology amortization',f'min(1,max(0,tlife-{j-1}))*software/tlife'),
            ('brandam','Brand amortization',f'min(1,max(0,blife-{j-1}))*namefv/blife'),
            ('am','Incremental amortization','customeram@+techam@+brandam@'),
            ('ppabook','Unamortized PPA assets',('uplift' if j==1 else 'ppabook~')+'-am@'),
            ('reversal','Deferred tax benefit','am@*ppatax'),
            ('dtl','Ending incremental DTL',('dta' if j==1 else 'dtl~')+'-reversal@'),
            ('targetam','Legacy target IA charge','min(wam/1000/fx,'+('oldia' if j==1 else 'targetia~')+')'),
            ('targetia','Legacy target intangibles',('oldia' if j==1 else 'targetia~')+'-targetam@'),
            ('buyeram','Legacy Capgemini IA charge','min(pream,'+('cgia' if j==1 else 'buyeria~')+')'),
            ('buyeria','Legacy buyer intangibles',('cgia-pream' if j==1 else 'buyeria~')+'-buyeram@'),
            ('leaseint','WNS implied lease interest','(rent-wrou)/1000/fx'),
            ('tdepr','WNS ROU depreciation','wrou/1000/fx'),
            ('tebit','WNS IFRS-like EBIT','cyop@+leaseint@'),
            ('sbc','Recurring WNS award proxy','wsbc/1000/fx*cysales@/(wnrev/1000/fx)')])
        block('Funding',[
            ('begin','Opening acquisition loans','draw' if j==1 else 'loan~'),
            ('interest','New loan interest','begin@*coupon'),
            ('lost','Lost interest income','cashuse*cashyield'),
            ('required','Required year-end repayment','min(begin@,draw*repay)')])
        block('Earnings',[
            ('sales','Combined statutory revenue','asales@+cysales@+avgrev@'),

            ('adjusted','Operating margin amount','aom@+tebit@+sbc@+targetam@+syn@'),
            ('other','Other operating expense','aother@+sbc@+targetam@+am@+integration@+staff@'),
            ('ebit','Reported EBIT','adjusted@-other@'),
            ('da','D&A incl. ROU and PPA proxy','cgdai+cydep@+tdepr@+am@'),
            ('ebitda','EBITDA proxy','ebit@+da@'),
            ('ope','Core cost ex D&A and special items','sales@-ebit@-da@-integration@-staff@'),
            ('grossint','Gross interest expense','aint@+leaseint@+interest@'),
            ('fin','Other financial income net','afin@-lost@'),
            ('ebt','Profit before tax','ebit@-grossint@+fin@'),
            ('currenttax','Current taxes','aebt@*tax+cyop@*wtax+(syn@-integration@-interest@-lost@)*tax'),
            ('taxexp','Income tax expense','currenttax@-reversal@'),
            ('gni','Consolidated net income','ebt@-taxexp@'),
            ('own','Attributable profit','gni@-minor'),
            ('normadd','After-tax normalization','(aother@+integration@)*(1-tax)+(sbc@+targetam@)*(1-wtax)+am@-reversal@+staff@'),
            ('norm','Normalized attributable earnings','own@+normadd@'),
            ('eps','Reported basic EPS','own@/basic','eps'),
            ('deps','Reported diluted EPS','own@/dil','eps'),
            ('neps','Normalized basic EPS','norm@/basic','eps'),
            ('npre','Normalized EPS before benefits','(norm@-syn@*(1-tax))/basic','eps'),
            ('acc','Reported accretion / dilution','eps@/aeps@-1','pct'),
            ('pre','Pre-benefit normalized change','npre@/aneps@-1','pct'),
            ('post','Normalized accretion / dilution','neps@/aneps@-1','pct'),
            ('cover','Interest cover • EBIT / interest','ebit@/grossint@','x')])
        block('Cashflow',[
            ('startcash','Opening group cash','groupcash' if j==1 else 'endcash~'),
            ('profit','Consolidated profit','gni@'),
            ('noncash','D&A and impairments','da@'),
            ('dtdelta','DTL decrease','-reversal@'),
            ('wcflow','Operating WC use','awc@+cywc@+buildwc@'),
            ('finnet','Interest expense less income','grossint@-fin@'),
            ('cfo','Operating cash before financing','profit@+noncash@+dtdelta@-wcflow@+finnet@'),
            ('capex','Gross cash reinvestment','acx@+cycx@'),
            ('cfi','Investing cash flow','-capex@'),
            ('leasepay','Lease principal','rou+tdepr@'),
            ('free','After leases and net interest','cfo@+cfi@-finnet@-leasepay@'),
            ('residual','After capital returns and mandatory','free@-distrib@-required@')])
        block('Funding',[
            ('optional','Excess cash repayment','min(begin@-required@,max(0,residual@)*sweep,max(0,startcash@+residual@-floor))'),
            ('repaid','Total acquisition principal','required@+optional@'),
            ('loan','Closing acquisition loan','begin@-repaid@'),
            ('groupborrow','Total financial debt','cd+loan@')])
        block('Cashflow',[
            ('cff','Financing including interest','-finnet@-leasepay@-distrib@-repaid@'),
            ('delta','Change in cash','cfo@+cfi@+cff@'),
            ('endcash','Closing cash','startcash@+delta@')])
        block('Balance',[
            ('bank','Cash','endcash@'),
            ('liquid','Current treasury investments','funds+inv/1000/fx'),
            ('goodwill','Goodwill','cggw+good'),
            ('intangible','Net identifiable intangibles','buyeria@+targetia@+ppabook@'),
            ('baseasset','Other opening assets incl. ROU',('gassets-groupcash-liquid@-goodwill@-(cgia-pream+oldia+uplift)' if j==1 else 'remaining~')),
            ('remaining','Other assets incl. working capital','baseasset@+capex@+wcflow@-(da@-leasepay@-am@-targetam@-buyeram@)'),
            ('assets','Total assets','bank@+liquid@+goodwill@+intangible@+remaining@'),
            ('loans','Gross financial debt','groupborrow@'),
            ('leases','Lease liabilities','cglease+wnlease/1000/fx'),
            ('taxliab','Purchase deferred tax','dtl@'),
            ('otherliab','Other liabilities','gliab-groupdebt-leases@-dta'),
            ('liabs','Total liabilities','loans@+leases@+taxliab@+otherliab@'),
            ('equity','Group equity incl. NCI',('geq' if j==1 else 'equity~')+'+gni@-distrib@'),
            ('net','Net financial debt','loans@-bank@-liquid@'),
            ('lev','Net debt / EBITDA proxy','net@/ebitda@','x'),
            ('ic','Operating invested capital','equity@+net@+leases@'),
            ('nopat','Group NOPAT after PPA','ebit@-taxexp@-(grossint@-fin@-leaseint@)*tax-leaseint@*wtax'),
            ('roic','ROIC on average invested capital','nopat@/(('+('geq+groupdebt-groupcash-liquid@+leases@' if j==1 else 'ic~')+')+ic@)*2','pct'),
            ('operatingca','Operating current assets',('circulating' if j==1 else 'operatingca~')+'+wcflow@'),
            ('allca','Total current assets','operatingca@+bank@+liquid@'),
            ('ppe','PP&E and capital spending pool',('property' if j==1 else 'ppe~')+'+capex@-da@+leasepay@+am@+buyeram@+targetam@'),
            ('rightassets','ROU assets','rights'),
            ('noncurrent','Other noncurrent assets','resassets'),
            ('opcl','Operating current liabilities','shortops'),
            ('opll','Other noncurrent liabilities','longops'),
            ('netwc','Operating working capital','operatingca@-opcl@')])
        block('Checks',[
            ('bcheck','Assets less liabilities and equity','assets@-liabs@-equity@'),
            ('cfcheck','Cash movement residual','bank@-startcash@-free@+distrib@+repaid@'),
            ('debtcheck','Debt movement residual','begin@-required@-optional@-loan@'),
            ('pcheck','DTL residual','dtl@-ppabook@*ppatax'),
            ('nicheck','Net income rebuild','own@-ani@-cyop@*(1-wtax)-(syn@-integration@-interest@-lost@)*(1-tax)+staff@+am@-reversal@'),
            ('normcheck','Normalized income rebuild','norm@-anorm@-(cyop@+sbc@+targetam@)*(1-wtax)-(syn@-interest@-lost@)*(1-tax)'),
            ('mincash','Liquidity shortfall','max(0,floor-bank@)'),
            ('debtfloor','Debt below zero','max(0,-loan@)'),
            ('parts','Independent asset and liability detail','abs(assets@-allca@-ppe@-rightassets@-noncurrent@-goodwill@-intangible@)+abs(otherliab@-opcl@-opll@)')])
    tab='Economics'
    section('01    July 7 present value   /   fixed FX, EUR millions')
    def total(key):return '+'.join(key+str(i) for i in range(1,6))
    for k,lab,e,unit in [
        ('timing','Time to assumed close','(year1-1)','sh'),
        ('disc','PV factor on closing payments','1/(1+arate)**timing','sh'),
        ('stand','Standalone equity after cash roll','(dcfeq-sharecash)/fx','m'),
        ('paidpv','PV of upfront consideration','cost*disc','m'),
        ('fees','PV of fees','tfee*disc','m'),
        ('explicit','PV of 2026–30 benefits',total('benefitpv'),'m'),
        ('tail','PV after 2030 • flat perpetuity','syn5*(1-tax)/hurdle/(1+hurdle)**year5','m'),
        ('benefits','Total PV of operating synergies','explicit+tail','m'),
        ('implementation','PV of integration and awards',total('costpv'),'m'),
        ('npv','Buyer NPV','stand+benefits-paidpv-fees-implementation','m'),
        ('finite','NPV if benefits end after 2035','npv-tail/(1+hurdle)**5','m'),
        ('factor','PV cost per USD of offer','((common+vest+unvest*accel)*disc+unvest*(1-accel)/3*(1/(1+arate)**year1+1/(1+arate)**year2+1/(1+arate)**year3))/fx','sh'),
        ('intpv','PV integration only','+'.join(f'integration{i}*(1-tax)/(1+arate)**year{i}' for i in range(1,6)),'m'),
        ('maxprice','Maximum offer per share USD','(stand+benefits-fees-intpv)/factor','usd'),
        ('requiredpv','Required operating benefit PV','price*factor+fees+intpv-stand','m'),
        ('pricingcheck','Price and award PV residual','npv-(maxprice-price)*factor','m')]:add(k,lab,e,unit)
    section('02    Required common capture   /   100% of selected gross targets')
    for j in range(1,6):
        prev='0' if j==1 else 'rr'+str(j-1)
        pcost='0' if j==1 else 'sr'+str(j-1)
        add('fullrev'+str(j),'Full sales '+str(2025+j),f'salesrun*({prev}+rr{j})/2')
        add('fullpv'+str(j),'Full benefit PV '+str(2025+j),f'((fullrev{j}*cm+saverun*({pcost}+sr{j})/2)*(1-tax)-(fullrev{j}-'+('0' if j==1 else 'fullrev'+str(j-1))+f')*sywc)/(1+hurdle)**year{j}')
    add('full','PV at 100% common realization',total('fullpv')+'+(salesrun*cm+saverun)*(1-tax)/hurdle/(1+hurdle)**year5')
    if v['full'] <= 0:
        raise ValueError('Capture requires a positive reference benefit PV. Use scale=0 for no delivery.')
    add('capture','Minimum common realization','max(0,requiredpv/full)','pct')
    add('needed','Required steady EBIT run-rate','capture*(salesrun*cm+saverun)')
    add('g26','2026 pre-synergy EPS change','pre1','pct')
    add('g27','2027 post-synergy EPS change','post2','pct')
    add('gap26','2026 gap vs announced','pre1-goal26','pct')
    add('gap27','2027 gap vs announced','post2-goal27','pct')
    add('required27','2027 pretax benefit to hit target','(goal27-pre2)*anorm2/(1-tax)')
    add('early','PV of acquired closing equity USD m','paidpv*fx')
    if set(change)-set(v): raise ValueError('Unknown driver')
    return v,addr,pd.DataFrame(cells,columns=['sheet','row','column','key','label','unit','value','formula','note'])

def build():
    from src.merger_excel import export
    data={name:model(name) for name in names}
    ledger=data[names[0]][2]
    for name,(v,_,_) in data.items():
        ledger[name]=ledger.key.map(v)
    ledger.drop(columns='value').to_csv(O/'ledger.csv',index=False)
    summary=pd.DataFrame({n:{k:t[0][k] for k in ['fdusd','cost','uses','draw','good','g26','post1','pre2','g27','acc1','acc2','npv','finite','benefits','capture','needed','maxprice','lev1','roic1']} for n,t in data.items()}).T
    summary.to_csv(O/'results.csv')
    print(summary.T.round(4))
    export(data)
if __name__=='__main__':build()

