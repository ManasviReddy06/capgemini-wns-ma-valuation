"""Render the dated independent findings and valuation questions."""
from pathlib import Path
import re
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
R=Path('reports')
ink='#102D48'
teal='#106960'
muted='#486176'
def box(x,y,w,h,fill):
    c.setFillColor(HexColor(fill))
    c.rect(x,792-y-h,w,h,stroke=0,fill=1)
def text(x,y,s,size=11,color=ink,bold=False):
    c.setFillColor(HexColor(color))
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.drawString(x,792-y,s.replace('−','-'))
def open_page(n,count,title,section,sub):
    box(0,0,612,6,teal)
    text(38,34,'CAPGEMINI    /    WNS        •        '+section,9,ink,True)
    text(481,34,'17 DEC 2026',9,muted,True)
    text(38,69,title,21,ink,True)
    text(38,90,sub,9,muted)
    box(38,104,536,1,'#B6C8D6')
    box(38,744,536,1,'#B6C8D6')
    text(38,764,'CORPORATE FINANCE     /     PERSONAL RESEARCH     /     NO AUDIT ASSURANCE',8,muted)
    text(528,764,f'{n:02} / {count:02}',9,ink,True)

def document(name,title):
    pdf=Canvas(str(R/name),pagesize=(612,792))
    pdf.setTitle(title)
    pdf.setAuthor('Independent finance case study')
    return pdf

if __name__=='__main__':
    paper=(R/'FINAL_VALIDATION_REPORT.md').read_text('utf8')
    c=document('Independent_Review_Report.pdf','Beyond the Acquisition Price | Independent review')
    pages=paper.split('\n## ')[1:]
    for n,body in enumerate(pages,1):
        heading,*parts=body.strip().split('\n\n')
        open_page(n,len(pages),heading,'INDEPENDENT REVIEW','Beyond the Acquisition Price    /    A Quantitative and Strategic Evaluation of Capgemini’s Acquisition of WNS')
        y=128
        for part in parts:
            title,desc=part[2:].split('**',1)
            target=re.search(r'\((https?[^)]+)\)',title)
            if target:
                title=title.replace(target.group(0),'')
                c.linkURL(target[1],(37,792-y-5,574,792-y+12),relative=0)
                text(535,y,'OPEN',8,teal,True)
            if title in ['2030','2035','2040','2050','Perpetual']:
                box(38,y-13,536,19,'#E5F0F3')
                text(44,y,title,10,teal,True)
                for j,item in enumerate(desc.strip().split('|')):text(170+j*140,y,item.strip(),10,ink,True)
                y+=22
                continue
            text(38,y,title,11.2,teal,True)
            y+=15
            for line in simpleSplit(desc.strip(),'Helvetica',10.3,531):
                text(38,y,line,10.3)
                y+=13.2
            y+=10
        assert y<765,(n,y)
        c.showPage()
    c.save()
    c=document('Valuation_QA.pdf','Capgemini–WNS | 50 finance review questions')
    blocks=Path('docs/valuation_questions.txt').read_text('utf8').strip()[2:].split('\n# ')
    assert len(blocks)==10
    for n,block in enumerate(blocks,1):
        heading,*questions=block.splitlines()
        assert len(questions)==5
        open_page(n,10,heading,'VALUATION Q&A','50 questions on the financial model, transaction assumptions and investment decision.')
        for j,row in enumerate(questions):
            q,a=row.split('|')
            assert q.endswith('?') and len(a.split())>=35
            y=130+j*123
            box(38,y-13,28,21,teal)
            text(45,y+1,f'{(n-1)*5+j+1:02}',10,'#FFFFFF',True)
            for line in simpleSplit(q,'Helvetica-Bold',11.5,494):
                text(77,y,line,11.5,ink,True)
                y+=15
            y+=4
            for line in simpleSplit(a,'Helvetica',10.6,490):
                text(77,y,line,10.6)
                y+=14
            assert y<=242+j*123,(n,j,y)
        c.showPage()
    c.save()
