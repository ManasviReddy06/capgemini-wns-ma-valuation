"""Offline Plotly research exhibit."""
import numpy as np
import plotly.graph_objects as go

def report(folder,d,r,t,c,s):
    teal,red,ink='#007e77','#c64d36','#122c49'
    a=d.npv
    names=dict(zip(t.index,['Revenue growth','EBIT margin','Savings capture','Sales capture','Contribution','Integration cost','Debt coupon','Terminal growth','WACC','Benefit discount rate','USD per EUR','Delay']))
    html="""<!doctype html><meta charset=utf-8><title>WNS | Risk</title>
    <style>body{background:#edf2f6;color:#122c49;font:16px system-ui;margin:4% auto;width:94%;max-width:1060px}
    section{background:white;padding:20px 4%;margin:22px 0;border-radius:12px} h1{font-size:36px} p{line-height:1.5}</style>
    <b>CAPGEMINI &nbsp; / &nbsp; WNS &nbsp; • &nbsp; 07 JUL 2025</b><h1>What could justify $76.50?</h1>"""
    html+=f'<p>{len(a):,} draws per case · Conditional on closing and subjective assumptions · Seed 20250707</p><h2>{s.positive.iloc[0]:.2%} positive NPV &nbsp; / &nbsp; €{a.mean():,.1f}m mean NPV</h2>'
    def panel(title,note,fig,x,y,height=365):
        nonlocal html
        fig.update_layout(template='plotly_white',height=height,font_color=ink,margin=dict(l=10,r=15,t=25,b=45),
            xaxis_title=x,yaxis_title=y,legend=dict(orientation='h',y=1.13),separators='.,')
        html+='<section><h2>'+title+'</h2><p>'+note+'</p>'+fig.to_html(full_html=False,include_plotlyjs='<script' not in html,div_id='chart'+str(html.count('<section>')),config={'displaylogo':False})+'</section>'
    h,b=np.histogram(a,80)
    f=go.Figure(go.Bar(x=(b[1:]+b[:-1])/2,y=h/len(a)*100,marker_color=np.where(b[1:]<=0,red,teal)))
    f.add_vline(x=0)
    panel('01   Distribution',f'Zero marks break-even. The worst 5% lose €{s.tail_loss.iloc[0]:,.1f}m on average.',f,'Buyer NPV (€m)','Draws (%)')
    i=np.unique(np.r_[np.linspace(0,len(a)-1,2001,dtype=int),(a<=0).sum()-1])
    f=go.Figure(go.Scatter(x=np.sort(a)[i],y=(i+1)*100/len(a),line_color=ink))
    f.add_vline(x=0)
    panel('02   Cumulative probability','Read the share of outcomes at or below any NPV. Central sample displayed at selected ranks.',f,'Buyer NPV (€m)','Cumulative %')
    u=t.loc[(t.P90-t.P10).abs().sort_values().index]
    f=go.Figure()
    for col,color in zip(u,[teal,red]):
        f.add_bar(y=[names[k] for k in u.index],x=u[col],orientation='h',name=col,marker_color=color)
    panel('03   One driver at a time','Change from Phase 5 midpoint at each input percentile. Coupon affects EPS and leverage directly.',f,'NPV change (€m)','',500)
    labels=list(names.values())+['NPV']
    z=r[list(t.index)+['npv']].values
    f=go.Figure(go.Heatmap(z=z,x=labels,y=labels[:-1],colorscale=[[0,red],[.5,'white'],[1,teal]],zmin=-1,zmax=1,texttemplate='%{z:.2f}'))
    panel('04   Rank correlations','Realized Spearman associations include shared drivers. A correlation alone cannot establish causality.',f,'','',580)
    f=go.Figure()
    for k in s.index:
        f.add_scatter(x=[s.loc[k,'p05'],s.loc[k,'median'],s.loc[k,'p95']],y=[k]*3,mode='lines+markers',name=k,showlegend=False,marker_size=[7,14,7])
    f.add_vline(x=0)
    panel('05   Model risk','Dots show the fifth percentile, median and ninety-fifth percentile. Stress links demand, execution and borrowing conditions.',f,'Buyer NPV (€m)','')
    f=go.Figure()
    for sign in [1,-1,0]:
        f.add_scatter(x=c.n,y=(c.positive+sign*1.96*c.se)*100,fill='tonexty' if sign==-1 else None,showlegend=False,line_color=ink if not sign else '#98caca')
    panel('06   Convergence','Nested samples with pointwise 95% Monte Carlo intervals. These capture sampling noise only.',f,'Draws','Positive NPV (%)')
    (folder/'risk.html').write_text(html,encoding='utf8')
