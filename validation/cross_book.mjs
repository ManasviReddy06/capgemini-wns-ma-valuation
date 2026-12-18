import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const data=JSON.parse(await fs.readFile('qa/reconcile.json','utf8')),wb=Workbook.create();
for(const [title,rows] of Object.entries(data)){
 const s=wb.worksheets.add(title),n=rows.length+3;
 [33,21,21,18,25,13,51].forEach((v,i)=>s.getRangeByIndexes(0,i,1,1).format.columnWidth=v);
 function line(i,value,color){
 const r=s.getRange('A'+i+':G'+i);r.merge();r.values=[[value]];r.format={fill:color,font:{color:'#FFFFFF',bold:true,size:i===1?14:10},rowHeight:i===1?32:23,verticalAlignment:'center'}}
 line(1,'CAPGEMINI    /    WNS       •       '+title.toUpperCase()+'     |     EXCEL    ×    PYTHON','#112F49');
 line(2,'07 JUL 2025     /     Rates in decimals     •     Excel less Python     •     Limit 1E-7 + 1E-10 × |Python|     •     Full cell ledger in cross_after.csv','#235777');
 let h=s.getRange('A3:G3');h.values=[['Metric','Excel Result','Python Result','Difference','Percentage Difference','Status','Explanation']];h.format={fill:'#D6E5ED',font:{bold:true,color:'#112F49'},rowHeight:24};
 s.getRange('A4:C'+n).values=rows.map(r=>r.slice(0,3));s.getRange('G4:G'+n).values=rows.map(r=>[r[3]]);
 s.getRange('D4:F'+n).formulas=rows.map((_,j)=>{let i=j+4;return ['=B'+i+'-C'+i,'=IF(C'+i+'=0,"n/m",D'+i+'/ABS(C'+i+'))','=IF(COUNT(B'+i+':C'+i+')<>2,"REVIEW",IF(ABS(D'+i+')<=1E-7+1E-10*ABS(C'+i+'),"PASS","FAIL"))']});
 s.getRange('B4:C'+n).setNumberFormat('#,##0.00000000;[Red](#,##0.00000000);0');
 s.getRange('D4:D'+n).setNumberFormat('0.00E+00;[Red](0.00E+00);0');
 s.getRange('E4:E'+n).setNumberFormat('0.000000%;[Red](0.000000%);0%');
 s.getRange('A4:G'+n).format.font={size:10,color:'#14364D'};
 for(let i=4;i<=n;i+=2)s.getRange('A'+i+':G'+i).format.fill='#EEF4F7';
 s.freezePanes.freezeRows(3);
}
await(await SpreadsheetFile.exportXlsx(wb)).save('reports/Excel_Python_Reconciliation.xlsx');
