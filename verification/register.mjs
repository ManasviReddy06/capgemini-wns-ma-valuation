import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const records=JSON.parse(await fs.readFile('qa/verification.json','utf8'));
const wb=Workbook.create(),navy='#102C49',blue='#215171',green='#126A59';
const groups={History:['Historical'],Equity:['Equity'],Valuation:['Valuation','Definitions'],Transaction:['Transaction','Bridges'],Peers:['Peers'],Market:['Market'],Precedents:['Precedents'],Subsequent:['Subsequent']};
const sheet=wb.worksheets.add('Review');
function band(sh,area,title,color=navy,size=13){
 const r=sh.getRange(area);r.merge();r.values=[[title]];
 r.format={fill:color,font:{bold:true,color:'#FFFFFF',size},rowHeight:30,verticalAlignment:'center'};
}
function head(r){r.format={fill:blue,font:{color:'#FFFFFF',bold:true,size:10},rowHeight:28,verticalAlignment:'center',wrapText:true}}
function widths(sh,list){list.forEach((n,i)=>sh.getRangeByIndexes(0,i,1,1).format.columnWidth=n)}
sheet.showGridLines=false;
widths(sheet,[23,14,16,17,17,15,15,18]);
band(sheet,'A1:H1','CAPGEMINI  /  WNS      Financial source review',navy,17);
band(sheet,'A2:H2','17 DEC 2026     |     Decision cutoff 07 JUL 2025     •     Later publications isolated in Subsequent',green,11);
sheet.getRange('A4:H4').values=[['Evidence','Records','Matched','Recomputed','Vendor replay','Context','Unresolved','Mismatch']];
head(sheet.getRange('A4:H4'));
const keys='company financial_metric period reported_value project_value difference verification_status currency unit source_unit source_to_project_factor independent_calculation classification fiscal_year page_or_section accounting_definition discrepancy_explanation source_document publication_date direct_source_url layer'.split(' ');
const headers=['Company','Metric','Period end / date','Source value','Project value','Difference','Review result','Currency','Model unit','Source unit','Factor','Independent value','Classification','Fiscal year','Page or section','Definition','Explanation','Source document','Published¹','Direct source URL','Layer'];
let i=5;
for(const [name,types] of Object.entries(groups)){
 const sh=wb.worksheets.add(name);sh.showGridLines=false;
 const data=records.filter(x=>types.includes(x.layer)),n=data.length+3;
 const hue=name==='Subsequent'?'#804931':green;
 band(sh,'A1:U1',name.toUpperCase()+'     /     '+data.length+' observations     •     Capgemini and WNS',navy);
 band(sh,'A2:U2',name==='Subsequent'?'POST-CUTOFF EVIDENCE     |     Excluded from announcement-date calculations':'Difference = project − source × factor. Calculated rows use the independent value. Review result records the original audit.',hue,10);
 sh.getRange('A3:U3').values=[headers];head(sh.getRange('A3:U3'));
 const body=sh.getRange('A4:U'+n);body.values=data.map(r=>keys.map(k=>r[k]??null));
 body.format={font:{size:10,color:navy},rowHeight:58,verticalAlignment:'center',wrapText:true};
 widths(sh,[18,22,18,19,19,17,19,11,20,20,14,21,25,12,44,50,46,42,18,60,19]);
 sh.getRange('F4:F'+n).formulas=data.map((r,j)=>{let x=j+4;return ['=IF(AND(ISNUMBER(E'+x+'),OR(ISNUMBER(D'+x+'),ISNUMBER(L'+x+'))),ROUND(E'+x+'-IF(ISNUMBER(L'+x+'),L'+x+',D'+x+'*K'+x+'),10),"")']});
 for(let area of ['D4:F','K4:L'])sh.getRange(area+n).setNumberFormat('#,##0.00######;[Red](#,##0.00######);0.00');
 sh.getRange('D4:D'+n).format.font.color='#105899';
 sh.getRange('G4:G'+n).format.fill='#E4F2EE';
 sh.getRange('O4:Q'+n).format.fill='#F0F4F8';
 sh.getRange('T4:T'+n).format.font.color='#105899';
 data.forEach((r,j)=>{if(r.verification_status==='Unresolved')sh.getRange('G'+(4+j)).format.fill='#FFE0BD'});
 sh.freezePanes.freezeRows(3);
 const t=sh.tables.add('A3:U'+n,true,'Evidence'+name);t.style='TableStyleLight1';
 sheet.getRange('A'+i).values=[[name]];
 sheet.getRange('B'+i+':H'+i).formulas=[['=COUNTA('+name+'!A4:A'+n+')',...'CDEFGH'.split('').map(c=>'=COUNTIF('+name+'!G4:G'+n+','+c+'4)')]];
 i++;
}
sheet.getRange('A5:H13').format.rowHeight=23;
sheet.getRange('A13').values=[['Total']];
sheet.getRange('B13:H13').formulas=[Array.from('BCDEFGH',c=>'=SUM('+c+'5:'+c+'12)')];
head(sheet.getRange('A13:H13'));
band(sheet,'A15:H15','How to read the register',blue,12);
const notes=['Matched compares a source observation with a model input after conversion. Recomputed uses independent arithmetic.','Vendor replay checks the archived price series. Context provides a definition or comparison with no project input.','Unresolved marks five years each of Capgemini D&A and EBITDA. Impairments are included in the reported combined charge.','¹ Market dates refer to observations. NYU archive dates have month precision. The FX gazette was published July 7.','Columns O to U hold locators, accounting definitions, discrepancies, publications and direct URLs. Filter each table by metric.','This register records a fixed review. Rerun the verification code after changing any input.'];
notes.forEach((v,j)=>{let r=sheet.getRange('A'+(16+j)+':H'+(16+j));r.merge();r.values=[[v]];r.format={rowHeight:33,wrapText:true,verticalAlignment:'center',fill:j%2?'#FFFFFF':'#EDF3F7',font:{color:navy,size:10}}});
await (await SpreadsheetFile.exportXlsx(wb)).save('reports/Financial_Source_Register.xlsx');
await fs.writeFile('qa/source_review.png',new Uint8Array(await (await wb.render({sheetName:'Review',range:'A1:H21',scale:1,format:'png'})).arrayBuffer()));
