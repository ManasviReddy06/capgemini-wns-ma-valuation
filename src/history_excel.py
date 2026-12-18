"""Live schedules and a static row-level evidence index."""
import re
import xlsxwriter as xw
from xlsxwriter.utility import xl_col_to_name
from src.history import groups,labels,O

def workbook(df):
    book=xw.Workbook(O/'Historical_analysis.xlsx')
    def fmt(**kwargs):
        return book.add_format(dict(font_name='Calibri',font_size=10,valign='vcenter',**kwargs))
    title=fmt(bold=True,bg_color='#12334A',font_color='white',indent=1)
    band=fmt(bold=True,bg_color='#166964',font_color='white',indent=1)
    small=fmt(font_color='#405868',bg_color='#EAF1F5',indent=1)
    missing=fmt(font_color='#965C12',bg_color='#FFF2D9',align='center')
    names=[fmt(indent=1,bg_color=c,font_color='#193549') for c in ['#FFFFFF','#F1F6F8']]
    formats={}
    def number(k,calc,stripe):
        pattern='0.00%' if k in 'GROWTH GM OPM NM FCFM CX'.split() else '0.00"x"' if k in ['LIQ','LEV','CONV'] else '0.00' if k in ['BASIC','DIL'] else '#,##0.0' if k=='REV_NET' else '#,##0'
        key=pattern,calc,stripe
        if key not in formats:
            formats[key]=fmt(num_format=pattern+';('+pattern+');"–"',font_color='#0C283A' if calc else '#164FB6',bg_color=['#FFFFFF','#F1F6F8'][stripe],align='right',indent=1)
        return formats[key]
    front=book.add_worksheet('Overview')
    front.set_column(0,0,40)
    front.set_column(1,5,16)
    front.hide_gridlines(2)
    front.set_zoom(90)
    front.merge_range('A1:F1','CAPGEMINI   /   WNS      •      Five-year financial history',title)
    front.set_row(0,34)
    front.merge_range('A2:F2','Annual accounts available before 7 July 2025   |   Fiscal years end in March for WNS and December for Capgemini.',small)
    front.set_row(1,24)
    for e,top in [('WNS',3),('Capgemini',16)]:
        table=df[df.entity==e]
        periods=sorted(table.end.unique())
        unit='USD thousands' if e=='WNS' else 'EUR millions'
        sh=book.add_worksheet(e)
        sh.hide_gridlines(2)
        sh.set_zoom(85)
        sh.freeze_panes(4,1)
        sh.set_column(0,0,69)
        sh.set_column(1,5,16)
        sh.set_column(6,6,16)
        sh.set_default_row(18)
        sh.set_row(0,31)
        sh.merge_range('A1:G1',e+'    /    '+unit+' except per-share amounts, ratios and explicitly marked series',title)
        sh.merge_range('A2:G2','Blue = reported   •   Dark = calculated   •   Dash = zero   •   n/d = unavailable   •   Blank = outside the series. See Evidence for definitions.',small)
        sh.write_row(2,0,['Fiscal year end']+periods+['Metric ID'],band)
        sh.write_row(3,0,['Accounting basis']+[table[table.end==p].standard.iloc[0] for p in periods]+[''],small)
        front.merge_range(top,0,top,5,e+'     /     '+unit,band)
        front.write_row(top+1,0,['Fiscal year end']+periods,small)
        idx={}; r=4
        for section,keys in groups.items():
            sh.merge_range(r,0,r,6,section,title)
            r+=1
            for k in keys.split():
                if k not in table.metric.values or (e=='WNS' and k=='NETOPEX'):continue
                idx[k]=r+1
                name=labels[k]
                if e=='WNS' and k=='OPEX':name='Operating expenses below gross profit'
                if k=='INTEREST' and e=='Capgemini':name='Borrowing interest (net label through 2023), excluding leases'
                sh.write(r,0,name,names[r%2])
                sh.write(r,6,k,small)
                r+=1
        for col,p in enumerate(periods,1):
            c=xl_col_to_name(col)
            for row in table[table.end==p].itertuples():
                k=row.metric
                if k not in idx:continue
                rr=idx[k]-1
                form=number(k,bool(row.rule),rr%2)
                if row.status=='missing':
                    sh.write(rr,col,'n/d',missing)
                elif row.rule:
                    def ref(m):
                        t=m.group()
                        return xl_col_to_name(col-1)+str(idx['REV']) if t=='PRIOR' else c+str(idx[t])
                    expr=re.sub('[A-Z]+',ref,row.rule)
                    inputs=list(dict.fromkeys(re.findall('[A-Z]+[0-9]+',expr)))
                    guard=','.join(inputs)
                    sh.write_formula(rr,col,f'=IF(COUNT({guard})={len(inputs)},{expr},"missing")',form,row.value)
                else:
                    sh.write_number(rr,col,row.value,form)
                    sh.write_comment(rr,col,row.source_id+' | '+row.locator+'\n'+row.source_url)
            for offset,k in enumerate('REV GP EBIT NI CFO FCF OPM NM FCFM LIQ'.split(),2):
                line=top+offset
                front.write(line,0,labels[k],names[line%2])
                val=table[(table.end==p)&(table.metric==k)].value.iloc[0]
                link=f'{e}!{c}{idx[k]}'
                front.write_formula(line,col,f'=IF(ISNUMBER({link}),{link},"missing")',number(k,True,line%2),val)
                front.set_row(line,19)
        sh.set_landscape()
        sh.fit_to_pages(1,2)
        sh.repeat_rows(0,3)
    for i,t in enumerate(['WNS uses IFRS through FY2023 and US GAAP from FY2024 in this series. See the overlap CSV before comparing growth.',
                          'Free cash flow deducts gross capex from operating cash flow. Lease and interest classifications differ across the series.',
                          'Capgemini combines depreciation, amortization and impairment. Its broader earnings proxy is shown separately.',
                          'Evidence records the original extraction. Rebuild from the CSV inputs to refresh the evidence index and calculated results.']):
        front.merge_range(29+i,0,29+i,5,t,small)
        front.set_row(29+i,0.75*32)
    front.fit_to_pages(1,1)
    ev=book.add_worksheet('Evidence')
    ev.freeze_panes(2,3)
    ev.hide_gridlines(2)
    ev.set_zoom(80)
    fields='entity end metric value currency scale unit accounting_definition standard source_id publication_date document_title page_or_section source_url verification_status rule parents'.split()
    ev.merge_range('A1:Q1','Source register    /    Original extraction and formula snapshot',title)
    ev.write_row(1,0,[k.replace('_',' ').title() for k in fields],band)
    ev.set_row(0,28)
    for i,width in enumerate([16,16,16,18,14,13,20,72,16,15,21,53,110,48,25,60,100]):
        ev.set_column(i,i,width)
    for i,record in enumerate(df[fields].values.tolist(),2):
        ev.write_row(i,0,record,names[i%2])
        ev.write_url(i,13,record[13],string='Open '+record[9])
    ev.autofilter(1,0,len(df)+1,len(fields)-1)
    book.close()
