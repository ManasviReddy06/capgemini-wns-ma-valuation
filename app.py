"""Run from repository root with python -m streamlit run app.py."""
import re
from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Capgemini × WNS | Deal research", layout="wide")
try:
    from src.platform_model import BASE, FIELDS, V, evaluate, paths, metrics, bundle, r
except (OSError,ValueError,KeyError) as error:
    st.error(f'Research inputs unavailable. Check deployment files and working directory. {error}')
    st.stop()

PAGES=['Executive Overview','Transaction Overview','Historical Financial Analysis','DCF Valuation',
       'Comparable Companies','Merger Model','Synergy Analysis','Financing and Leverage',
       'Interactive Deal Simulator','Monte Carlo Risk Analysis','Post-Acquisition Review','Methodology and Sources']
navy,green,red,slate='#132F4B','#087567','#AA403D','#607D96'
st.markdown("""<style>
.block-container{max-width:1480px;padding-top:3.5rem;padding-bottom:3rem}
[data-testid=stSidebar] [data-testid=stSidebarContent]{background:#f2f5f8;border-right:1px solid #dbe3ea}
[data-testid=stSidebar] [data-testid=stSidebarUserContent]{padding-top:2rem}
[data-testid=stMetric]{border-top:2px solid #204562;padding:12px;background:#f6f8fa}
[data-testid=stMetricValue]{font-size:clamp(1.22rem,1.85vw,1.85rem);font-variant-numeric:tabular-nums}
[data-testid=stMetricLabel] p{font-size:.82rem}
h1,h2,h3{letter-spacing:-.025em} h1{font-size:2rem} h3{font-size:1.14rem}
.eyebrow{font-size:.73rem;font-weight:650;letter-spacing:.11em;color:#526c81}
.mast{background:#132f4b;color:white;padding:16px 18px;border-left:4px solid #189487;font-size:1.22rem;font-weight:600}
.mast small{font-size:.66rem;letter-spacing:.14em;color:#bcd0df}
</style>""",unsafe_allow_html=True)
S=st.session_state
S.setdefault('saved',{})
def restore(p):
    for k in BASE: S[k]=p[k]
    S.fixed_share=p.get('fixed_share',False)
    S.premium=(p['price']/V['close']-1)*100
def sync(k):
    if k=='price': S.premium=(S.price/V['close']-1)*100
    else: S.price=np.clip(V['close']*(1+S.premium/100),40.,125.).item()
if 'price' not in S: restore(BASE)

@st.cache_data(show_spinner=False,max_entries=12)
def risk(p):
    draws=pd.read_parquet('outputs/risk/draws.parquet')
    y=paths(p,draws)
    s=r.stats(y)
    if y is draws:
        replay=pd.concat([r.simulate(draws[r.spec.index].iloc[i:i+5000],offer=p['price'])
                          for i in range(0,len(draws),5000)],ignore_index=True)
        if not np.allclose(replay.npv,draws.npv,atol=1e-7,rtol=0):
            raise ArithmeticError('Frozen path mismatch')
        s['funding_alert']=replay.funding_alert.mean()
    else:
        s['funding_alert']=y.funding_alert.mean()
    if y is draws:
        ref=pd.read_csv('outputs/risk/summary.csv',index_col=0).loc['Central']
        if not np.allclose(pd.Series(s)[ref.index],ref,atol=1e-8,rtol=0):
            raise ArithmeticError('Central risk publication mismatch.')
    return s,np.sort(y.npv.to_numpy())

@st.cache_data(show_spinner=False)
def check_release():
    from src.retrospective import verify
    verify()
    audit=pd.read_csv('outputs/risk/base_check.csv',index_col=0)
    v,_,_=evaluate(dict(BASE,fixed_share=False))
    if not np.allclose([v[k] for k in audit.index],audit.excel,atol=1e-7,rtol=0):
        raise ArithmeticError('Excel baseline mismatch. Check the release files.')
    return True

def field(k):
    label,lo,hi,step=FIELDS[k]
    fmt='%d' if k=='delay' else '%.4f' if k in ['fx','wacc','debt'] else '%.2f'
    st.number_input(label,lo,hi,step=step,key=k,format=fmt,disabled=k=='debt' and not S.fixed_share,
                    on_change=sync if k=='price' else None,args=(k,))

with st.sidebar:
    st.markdown('<div class="mast"><small>ACQUISITION RESEARCH</small><br>Capgemini / WNS</div>',unsafe_allow_html=True)
    page=st.radio('Research sections',PAGES,label_visibility='collapsed',key='section')
    st.button('Reset to base case',on_click=restore,args=(BASE,),width='stretch')
    if S.saved:
        chosen=st.selectbox('Saved scenarios',list(S.saved))
        st.button('Load scenario',on_click=restore,args=(S.saved[chosen][0],),width='stretch')
    st.caption('07 JUL 2025  /  Announcement vintage')
idx=PAGES.index(page)
st.markdown(f'<div class="eyebrow">M&A RESEARCH &nbsp; / &nbsp; {idx+1:02d} &nbsp; / &nbsp; CAPGEMINI + WNS</div>',unsafe_allow_html=True)
st.title(page)
with st.expander('Scenario inputs   ·   changes apply across the platform',expanded=idx==8):
    a,b,c=st.columns(3)
    with a:
        st.markdown('**Consideration & funding**')
        field('price')
        st.number_input('Acquisition premium · %',100*(40/V['close']-1),100*(125/V['close']-1),
                        key='premium',step=.5,format='%.4f',on_change=sync,args=('premium',))
        st.checkbox('Set debt percentage',key='fixed_share',help='Off uses the announced approximate cash amount. On fixes debt as a fraction of uses.')
        if S.fixed_share:
            field('debt')
        else:
            S.debt=BASE['debt']
            st.caption(f"Fixed €{V['cashuse']:,.0f}m cash · Debt funds remaining uses.")
        field('coupon')
    with b:
        st.markdown('**Standalone valuation**')
        for key in ['growth','margin','wacc','g','fx']: field(key)
    with c:
        st.markdown('**Integration & benefits**')
        for key in ['saverun','salesrun','scale','intcost','delay']: field(key)
p={k:S[k] for k in [*BASE,'fixed_share']}
try:
    check_release()
    v,d,f=evaluate(p)
    with st.spinner('Repricing the acquisition and checking Monte Carlo paths…'):
        s,dist=risk(p)
except (ValueError,ArithmeticError,OSError,KeyError,TypeError) as error:
    st.error(f'{error} Review the inputs or reset the case.')
    st.stop()
live=metrics(v,d,s)
base=not p['fixed_share'] and all(p[k]==b for k,b in BASE.items())
st.caption(f'{"BASE CASE" if base else "CUSTOM CASE"}   /   Offer ${v["price"]:.2f}   ·   Premium {v["premium"]:.2%}   ·   Debt share {v["draw"]/v["uses"]:.2%}   ·   {v["fx"]:.4f} USD/EUR')
if s['funding_alert']>0:
    st.warning(f"{s['funding_alert']:.2%} of paths need financing or liquidity support. Results include these paths without rescue costs.")
if v['capacity']<0 and v['bond']<=v['facility']:
    st.caption(f"Gross program uses exceed the facility before cash funding. Remaining issuance capacity after cash funding is €{v['facility']-v['bond']:,.1f}m.")
if min(v[f'bank{i}'] for i in range(1,6)) < v['floor']:
    st.warning('Projected year-end cash falls below the liquidity floor. Review borrowing and distributions.')
if v['bond']>v['facility']: st.warning('Debt issuance exceeds committed funding. This case needs additional financing.')
def money(x,code='€'):
    return f'{"−" if x<0 else ""}{code}{abs(x):,.1f}m'
def cards(*pairs):
    for col,(title,val) in zip(st.columns(len(pairs)),pairs): col.metric(title,val)
def plot(fig,title,unit,caption='',height=340):
    st.subheader(title)
    fig.update_layout(template='plotly_white',height=height,margin=dict(t=15,l=5,r=12,b=15),
                      font=dict(color=navy,size=12),colorway=[navy,green,slate,red],
                      legend=dict(orientation='h',y=-.21),yaxis_title=unit,hovermode='x unified',
                      separators='.,',paper_bgcolor='white')
    fig.update_yaxes(gridcolor='#e7ecf1',zerolinecolor=slate)
    st.plotly_chart(fig,theme=None,width='stretch',config={'displaylogo':False,'responsive':True})
    if caption: st.caption(caption)
def table(t):
    st.dataframe(t,width='stretch')
def years(**cols):
    return pd.DataFrame({name:[v[key+str(i)] for i in range(1,6)] for name,key in cols.items()},index=list(map(str,range(2026,2031))))
def series(t,title,unit,note='',bar=False):
    fig=go.Figure()
    for k in t:
        if bar: fig.add_bar(x=t.index,y=t[k],name=k)
        else: fig.add_scatter(x=t.index,y=t[k],mode='lines+markers',name=k)
    plot(fig,title,unit,note)
def overview():
    cards(('Intrinsic / share',f"${d['price']:.2f}"),('Buyer NPV',money(v['npv'])),
          ('Break-even offer',f"${v['maxprice']:.2f}"),('Positive NPV',f"{s['positive']:.2%}"))
def bridge():
    vals=[v['stand'],-v['paidpv'],v['benefits'],-v['implementation'],-v['fees'],0]
    fig=go.Figure(go.Waterfall(x=['Standalone','Upfront','Benefits','Execution','Fees','NPV'],
        y=vals,measure=['absolute']+['relative']*4+['total'],increasing_marker_color=green,
        decreasing_marker_color=red,totals_marker_color=navy,connector_line_color=slate))
    plot(fig,'From standalone value to buyer NPV','PV · €m','Execution includes integration and deferred service awards. Consideration is discounted to announcement.')
def distribution():
    h,b=np.histogram(dist,75)
    fig=go.Figure(go.Bar(x=(b[:-1]+b[1:])/2,y=h/len(dist)*100,marker_color=np.where(b[1:]<=0,red,green)))
    fig.add_vline(x=0,line_color=navy)
    fig.update_xaxes(title='Acquisition NPV · €m')
    plot(fig,'Distribution of buyer outcomes','Paths · %',f'{len(dist):,} paths · Seed {r.SEED} · Conditional on closing and subjective priors.')
def content():
    if idx==0:
        overview()
        a,b=st.columns([1.3,1])
        with a: bridge()
        with b: distribution()
        st.subheader('Investment interpretation')
        st.write(f"The offer is ${abs(v['price']-v['maxprice']):.2f} {'above' if v['price']>v['maxprice'] else 'below'} the estimated break-even price. "
                 f"Normalized EPS changes by {v['g27']:+.2%} in 2027 including benefits. The scenario implies {'value creation' if v['npv']>0 else 'no positive economic surplus'} for the buyer.")
        cards(('Benefits PV',money(v['benefits'])),('2026 net debt / EBITDA',f"{v['lev1']:.2f}×"),
              ('2026 group ROIC',f"{v['roic1']:.2%}"),('WNS USD WACC',f"{d['wacc']:.2%}"))
        st.caption('Group ROIC and target WACC differ in perimeter and currency. Their difference is not an acquisition return spread.')
    elif idx==1:
        cards(('Gross equity',money(v['fdusd'],'$')),('Gross EV',money(v['evfd'],'$')),
              ('July 3 close',f"${v['close']:.2f}"),('Offer premium',f"{v['premium']:.2%}"))
        a,b=st.columns(2)
        with a:
            st.subheader('Purchase consideration')
            table(pd.DataFrame({'USD m':{k:v[x] for k,x in [('Ordinary shares','basicusd'),('Gross awards','rsu'),('Maximum claims','fdusd'),('March net debt','netdebt'),('Enterprise value','evfd')]}}))
            st.caption(f"{v['fd']:.3f}m gross claims. Includes conditional awards. The original rounded disclosure differs in scope.")
        with b:
            st.subheader('Funding at close')
            table(pd.DataFrame({'EUR m':{k:v[x] for k,x in [('Upfront','cost'),('Retired debt','refi'),('Fees','tfee'),('Total uses','uses'),('Existing cash','cashuse'),('New debt','draw'),('Total sources','sources')]}}))
        st.caption('Deferred service awards are expensed later. The legacy refinancing is separate from acquisition uses.')
    elif idx==2:
        company=st.selectbox('Issuer',['WNS','Capgemini'])
        t=r.m.stat.loc[company].copy()
        w=company=='WNS'
        code='USD m' if w else 'EUR m'
        h=t[['REV','EBIT','EBITDA','NI','CFO','FCF','ASSETS','CASH']]/(1000 if w else 1)
        if w: h['REV_NET']=t.REV_NET
        h.index=h.index.str[:4]
        series(h[['REV','REV_NET'] if w else ['REV']],'Annual revenue',code,'March year-end · IFRS through FY23, US GAAP from FY24 · REV_NET excludes repair payments.' if w else 'December year-end · IFRS.',True)
        series(h[['EBIT','NI']].div(h.REV,axis=0)*100,'Reported operating and net margins','% of gross revenue')
        table(h)
        st.caption('CFO is operating cash flow. FCF deducts investment spending. Blanks indicate unavailable measures. Historical figures are frozen.')
    elif idx==3:
        cards(('DCF per share',f"${d['price']:.2f}"),('Exit method',f"${d['exit_price']:.2f}"),
              ('Enterprise value',money(d['ev'],'$')),('Equity value',money(d['equity'],'$')))
        series(f.set_index(f.end.astype(str))[['fcff','pv']].rename(columns={'fcff':'Unlevered FCF','pv':'Discounted FCF'}),'Standalone cash flows','USD m',f"First period is a stub. Terminal value represents {d['terminal_weight']:.1%} of EV.",True)
        table(f[['end','revenue','margin','ebit','nopat','capex','delta_wc','fcff','df','pv']])
        st.caption('March fiscal years · Margin and discount factors are decimals. Phase 3 uses its original diluted share proxy.')
    elif idx==4:
        peers=pd.read_csv('outputs/relative/trading.csv')
        multiple=st.selectbox('Trading multiple',['EV/EBITDA','EV/Sales','EV/EBIT','P/E','FCF yield'])
        t=pd.read_csv('outputs/relative/football_field.csv')
        t=t[t.basis==multiple]
        fig=go.Figure(go.Bar(x=peers.ticker,y=peers[multiple]*(100 if multiple=='FCF yield' else 1),marker_color=np.where(peers.tier=='Core',green,navy)))
        plot(fig,'Listed peer benchmarks','%' if multiple=='FCF yield' else 'Multiple · ×','Green identifies core peers. Other firms are shown for context.')
        st.subheader('Implied WNS price · USD per share')
        table(t.assign(**{'Offer less center':v['price']-t.center}))
        table(peers[['company','tier','end','margin',multiple,'decision']])
        with st.expander('Precedent transactions · USD m and multiples'): table(pd.read_csv('outputs/relative/transactions.csv'))
    elif idx==5:
        cards(('2026 pre-benefit EPS',f"{v['g26']:+.2%}"),('2027 incl. benefits',f"{v['g27']:+.2%}"),('Goodwill',money(v['good'])),('Opening DTL',money(v['dta'])))
        series(years(Reported='acc',Normalized='post',**{'Before benefits':'pre'})*100,'EPS accretion and dilution','Change · %','Normalized earnings exclude selected integration and purchase accounting charges.')
        st.subheader('Combined financials · €m')
        table(years(Revenue='sales',EBITDA='ebitda',EBIT='ebit',Profit='gni',Assets='assets',Liabilities='liabs',Equity='equity',CFO='cfo',CFI='cfi',CFF='cff',Cash='bank').T)
        series(years(**{'Group ROIC':'roic'}) .assign(**{'WNS WACC':d['wacc']})*100,'Capital returns and valuation benchmark','%','Group EUR returns and target USD capital costs have different scopes. Use NPV for deal economics.')
    elif idx==6:
        cards(('Operating benefits PV',money(v['benefits'])),('Required PV',money(v['requiredpv'])),
              ('Required exit EBIT',money(v['needed'])),('Common capture',f"{v['capture']:.1%}"))
        series(years(Savings='avgcost',Contribution='contrib',Integration='integration'),'Benefits and implementation spend','€m','Integration shown as positive expenditure. Sales contribute at the modeled incremental margin.',True)
        table(years(**{'Sales':'avgrev','EBIT benefit':'syn','After tax & WC':'after','Cash costs':'outlay','Net cash':'netbenefit'}))
        st.caption(f"Break-even capture uses the original €{V['saverun']:g}m savings and €{V['salesrun']:g}m sales mix at the selected delay. Selected realization affects actual benefits.")
    elif idx==7:
        cards(('New borrowing',money(v['draw'])),('Cash used',money(v['cashuse'])),('2026 coverage',f"{v['cover1']:.2f}×"),('Peak leverage',f"{max(v['lev'+str(j)] for j in range(1,6)):.2f}×"))
        cards(('Issuance headroom',money(v['facility']-v['bond'])),('2030 loan balance',money(v['loan5'])),('Minimum interest cover',f"{min(v[f'cover{i}'] for i in range(1,6)):.2f}×"))
        series(years(Opening='begin',Closing='loan',Interest='interest'),'Acquisition debt service','€m','Mandatory repayments precede the discretionary cash sweep.',True)
        series(years(**{'Net debt / EBITDA':'lev'}),'Year-end leverage','×')
        table(years(Mandatory='required',Sweep='optional',Cash='bank',Debt='loans',Net='net',**{'Coverage ×':'cover'}))
    elif idx==8:
        overview()
        st.subheader('Scenario comparison')
        comparison=pd.DataFrame({'Live':live,**{k:x[1] for k,x in S.saved.items()}})
        table(comparison)
        fig=go.Figure(go.Bar(x=comparison.columns,y=comparison.loc['NPV €m'],marker_color=np.where(comparison.loc['NPV €m']>=0,green,red)))
        plot(fig,'Buyer value by case','NPV · €m')
        bridge()
    elif idx==9:
        cards(('Positive NPV',f"{s['positive']:.2%}"),('Expected NPV',money(s['mean'])),('5th percentile',money(s['p05'])),('95th percentile',money(s['p95'])))
        distribution()
        cards(('Both EPS targets',f"{s['both']:.2%}"),('Peak above 1.25×',f"{s['over125']:.2%}"),('Worst 5% loss',money(s['tail_loss'])),('Median NPV',money(s['median'])))
        st.caption('Analyst leverage screen. Benefits and spend scale proportionally. Rate assumptions shift draws, with a 1 percentage point minimum WACC spread and a two-year delay cap.')
        st.subheader('Published Phase 6 sensitivities · frozen base only')
        table(pd.read_csv('outputs/risk/summary.csv',index_col=0)[['positive','mean','p05','p95','both','tail_loss']])
        st.caption('Monetary values in €m. Probabilities are fractions. Dependence and distribution choices are subjective.')
    elif idx==10:
        post=pd.read_csv('data/post/facts.csv')
        st.subheader('Evidence after 7 July 2025')
        if post.empty:
            st.info('No subsequent observations have been registered. Realized performance cannot yet be assessed.')
        else: table(post)
        st.subheader('Announcement benchmarks')
        table(pd.DataFrame({'Management expectation':[V['goal26'],V['goal27']],'Frozen midpoint':[V['g26'],V['g27']]},index=['2026 before synergies','2027 including synergies']).map(lambda x:f'{x:.2%}'))
        st.caption('Normalized EPS expectations and scenario estimates only. The evidence register never feeds the original model.')
    else:
        st.subheader('Source register')
        t=pd.read_csv('data/original/merger_evidence.csv')
        st.dataframe(t,column_config={'url':st.column_config.LinkColumn('Original',display_text='Open')},hide_index=True,width='stretch')
        st.download_button('Historical source register',Path('outputs/source_register.csv').read_bytes(),'historical_sources.csv','text/csv')
        for name in ['platform','valuation','relative','merger','risk']:
            file=Path('docs',name+'.md')
            if file.exists():
                with st.expander(name.title()+' methodology'): st.markdown(file.read_text(encoding='utf-8-sig'))
try:
    content()
except (OSError,ValueError,KeyError,ArithmeticError) as error:
    st.error(f'View unavailable. Check the underlying research files. {error}')
    st.stop()
st.divider()
st.subheader('Scenario library')
a,b,c=st.columns([2,1,1],vertical_alignment='bottom')
name=a.text_input('Scenario name',max_chars=40,placeholder='e.g. Slower delivery',key='case_name').strip()
if b.button('Save scenario',width='stretch'):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}',name) or name.lower()=='live':
        st.warning('Start with a letter or digit. Use a unique name other than Live.')
    elif name in S.saved or len(S.saved)>=20:
        st.warning('Choose a new name or remove a saved scenario. Session limit is 20.')
    else:
        S.saved[name]=(p.copy(),live.copy())
        st.rerun()
if S.saved and st.sidebar.button('Remove selected',width='stretch'):
    del S.saved[chosen]
    st.rerun()
comparison=pd.DataFrame({'Live':live,**{k:x[1] for k,x in S.saved.items()}})
c.download_button('Export CSV pack',bundle(p,v,d,f,s,comparison,S.saved),'wns_research.zip','application/zip',width='stretch')
st.caption('Cases are private to this browser session. Compare in Interactive Deal Simulator. Export before refreshing. All forecasts are conditional on the selected assumptions.')

