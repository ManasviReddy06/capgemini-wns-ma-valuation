"""Publication chart from the Python outputs, separate from live Excel chart."""
from PIL import Image,ImageDraw,ImageFont
from src.relative import O,dcf,targets
import pandas as pd
from pathlib import Path

def chart():
    a=pd.read_csv(O/'statistics.csv')
    tx=pd.read_csv(O/'transactions.csv')
    groups=[]
    for group in ['Core','Expanded']:
        rows=[(r.metric,r.low,r.mid,r.high) for r in a[a.universe==group].itertuples()]
        groups.append((group.upper()+('   /   2 direct peers' if group=='Core' else '   /   5 companies'),rows))
    deals=[]
    for cohort in ['Trailing','Forward']:
        s=tx[tx.group==cohort].EBITDA_proxy_per_share
        deals.append((cohort+' EBITDA',s.min(),s.median(),s.max()))
    groups.append(('CONTROL DEALS   /   proxies',deals))
    groups.append(('STANDALONE DCF',[(name,*dcf[k].tolist()) for name,k in [('Perpetual growth','price'),('Exit multiple','exit_price')]]))
    im=Image.new('RGB',(1680,1320),'white')
    d=ImageDraw.Draw(im)
    navy='#11314A';sub='#49657B';gold='#BB511F'
    def label(x,y,t,size=23,color=navy,bold=False,anchor='lm'):
        fname='arialbd.ttf' if bold else 'arial.ttf'
        try:font=ImageFont.truetype(fname,size)
        except OSError:font=ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
        d.text((x,y),t,fill=color,font=font,anchor=anchor)
    d.rectangle((0,0,1680,142),fill=navy)
    label(54,48,'WNS   /   Relative valuation',43,'white',True)
    label(55,104,'USD per share     •     7 July 2025     •     Peer prices at 3 July close',24,'#BED9DE')
    def pos(v):return round(395+8*(v-20))
    for x in range(20,121,20):
        xx=pos(x)
        d.line((xx,220,xx,1190),fill='#DCE6EA',width=2)
        label(xx,200,'$'+str(x),20,sub,False,'mm')
    for x,k in zip([1325,1470,1610],['LOW','CENTER','HIGH']):label(x,200,k,18,sub,True,'rm')
    for v,t,c in [(dcf.loc['Base','price'],'DCF',navy),(targets()[7],'Offer',gold)]:
        label(pos(v),165,f'{t}  ${v:.2f}',20,c,True,'mm')
        for yy in range(219,1191,13):d.line((pos(v),yy,pos(v),yy+7),fill=c,width=3)
    y=246;records=[]
    for (group,rows),color in zip(groups,['#08786D','#2870A3','#94621D','#183D59']):
        label(54,y,group,19,color,True)
        y+=49
        for name,lo,mid,hi in rows:
            records.append([group,name,lo,mid,hi])
            label(65,y,name,24)
            d.rounded_rectangle((pos(lo),y-10,pos(hi),y+10),radius=7,fill=color)
            d.ellipse((pos(mid)-9,y-9,pos(mid)+9,y+9),fill='white',outline=color,width=3)
            for j,(x,v) in enumerate(zip([1325,1470,1610],[lo,mid,hi])):label(x,y,f'{v:.2f}',23,color if j==1 else sub,j==1,'rm')
            y+=51
        y+=13
    d.line((53,1210,1620,1210),fill='#BECDD4',width=2)
    label(54,1245,'Trading shows interquartile prices at peer multiples. Two observations make the core median a midpoint.',21,sub)
    label(54,1281,'Deals show endpoints using unadjusted WNS EBITDA. DCF shows bear, base and bull. See the methodology for definitions.',21,sub)
    pd.DataFrame(records,columns=['group','basis','low','center','high']).to_csv(O/'football_field.csv',index=False)
    im.save(O/'football_field.png')
if __name__=='__main__':chart()

