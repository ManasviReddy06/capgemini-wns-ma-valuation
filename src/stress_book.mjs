import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const wb=Workbook.create(),root='reports/stress/';
const navy='#102C49',teal='#116960';
const names={evusd:'EV $m',dcfeq:'Equity $m',npv:'NPV €m',g26:'26 pre EPS Δ',g27:'27 post EPS Δ',acc1:'26 rpt EPS Δ',paid:'Paid by 2030',loan5:'Loan 30 €m',lowcover:'Min cover x',peak:'Peak ND/EBITDA',roic1:'ROIC 26',roic5:'ROIC 30',maxprice:'Ceiling $',benefits:'Benefit PV €m',finite:'2035 NPV €m',draw:'Loan €m',lowcash:'Min cash €m',headroom:'Issue room €m',minres:'Min residual €m',interest1:'26 interest €m',pre:'Norm pre Δ',post:'Norm post Δ',acc:'Reported Δ',lev:'ND/EBITDA',positive:'P(gain)',negative:'P(loss)',tail_loss:'Worst 5% loss',growth:'Net CAGR',margin:'FY31 before shift',shift:'Margin shift',loss:'Loss',buyer:'Buyer growth',bmargin:'Buyer margin',intcost:'Integration €m',fx:'USD per EUR',cashuse:'Cash €m',savecap:'Cost capture',salescap:'Sales capture',returnterm:'Terminal ROIC',cm:'Contribution',taxrate:'WNS tax'};
function band(s,r,n,txt,fill){
 const z=s.getRangeByIndexes(r,0,1,n);z.merge();z.values=[[txt]];z.format={fill,font:{color:'#FFFFFF',bold:true,size:r?10:15},verticalAlignment:'center',rowHeight:r?25:34}
}
function tab(name,sub,headers,data){
 const s=wb.worksheets.add(name),n=headers.length;
 band(s,0,Math.min(n,7),'CAPGEMINI    /    WNS       •       '+name.toUpperCase(),navy);
 band(s,1,Math.min(n,9),sub,teal);
 const h=s.getRangeByIndexes(2,0,1,n);h.values=[headers];h.format={fill:'#D9E7EF',font:{bold:true,color:navy,size:10},rowHeight:26,verticalAlignment:'center'};
 const a=s.getRangeByIndexes(3,0,data.length,n);a.values=data;a.format.font={size:10,color:navy};a.format.rowHeight=20;
 for(let j=0;j<n;j++)s.getRangeByIndexes(0,j,1,1).format.columnWidth=j===0?31:Math.max(16,String(headers[j]).length+4);
 for(let j=0;j<data.length;j+=2)s.getRangeByIndexes(3+j,0,1,n).format.fill='#EDF4F7';
 s.freezePanes.freezeRows(3);return s
}
const num='#,##0.00;[Red](#,##0.00);0.00',pct='0.00%;[Red](0.00%);0.00%';
const read=async file=>(await fs.readFile(root+file+'.csv','utf8')).trim().split(/\r?\n/).map(l=>l.split(',').map(t=>t===''?null:isNaN(+t)?t:+t));
const data=await read('scenarios'),rows=data.slice(1);
const s=tab('Decision','07 JUL 2025    /    Model stresses   •   €m unless marked   •   credit screens are analyst choices',['Scenario','Buyer NPV','Δ vs base','Value','Ceiling USD','Min cover x','Peak leverage','Loan 2030','Credit screen'],rows.map(x=>[x[0],...Array(8).fill(null)]));
s.getRange('B4:I'+(rows.length+3)).formulas=rows.map((_,j)=>{let i=j+4;return ['=Outcomes!D'+i,'=B'+i+'-$B$4','=IF(B'+i+'>0,"Creates",IF(B'+i+'<0,"Destroys","Neutral"))','=Outcomes!N'+i,'=Outcomes!J'+i,'=Outcomes!K'+i,'=Outcomes!I'+i,'=IF(OR(F'+i+'<6,G'+i+'>1.5,H'+i+'>0.000001),"Review","Clear")']});
s.getRange('B4:C'+(rows.length+3)).setNumberFormat(num);s.getRange('E4:H'+(rows.length+3)).setNumberFormat(num);
for(const [file,title,note] of [
['scenarios','Outcomes','WNS EV and equity in USD m   •   Buyer cash flows in EUR m   •   2026 pre and 2027 post are normalized EPS changes'],
['inputs','Drivers','Scenario snapshots   •   Shift applies FY27–31   •   Loss is a permanent sales haircut   •   Delay in years'],
['annual','Annual','Calendar years   •   €m except rates and multiples   •   Residual follows mandatory principal and distributions'],
['roots','Thresholds','One driver at a time   •   Negative spend infeasible'],
['risk','Simulation','100,000 draws per design   •   €m   •   capacity_flag measures gross program before fees, not debt issuance'],
['convergence','Convergence','Cumulative draws   •   Buyer NPV and standard error in EUR m'],
['distributions','Distribution','Low, mode and high in native units   •   Last three fields are latent factor loadings'],
['checks','Validation','Absolute distribution gap < 0.012   •   Correlation error < 0.02'],
['Operating','Operations','NPV €m   •   Rows net growth   /   Columns terminal operating margin'],
['Economics','Terms','NPV €m   •   Rows common realization   /   Columns offer USD']]){
 let [h,...d]=await read(file),grid=['Operating','Economics'].includes(file);
 let headers=h.map((k,i)=>grid?(i?(file==='Operating'?(k*100).toFixed(0)+'%':'$'+k):'Driver'):names[k]||k||'Scenario');
 let sh=tab(title,note,headers,d);
 h.forEach((k,j)=>{
 let fmt='g26 g27 acc1 paid roic1 roic5 pre post acc roic growth margin savecap salescap cm coupon g wacc hurdle shift buyer bmargin capex wc returnterm sweep taxrate positive negative se eps26 eps27 both both_loss over115 over125 over150 capture above100 finite_positive capacity_flag'.split(' ').includes(k)||grid&&!j||file==='inputs'&&k==='loss'?pct:num;
 if(k==='year'||k==='paths'||k==='n'||k==='delay')fmt='0';
 if(k==='fx'||file==='checks'||file==='distributions'||k==='residual'&&file==='roots')fmt='0.000000';
 sh.getRangeByIndexes(3,j,d.length,1).setNumberFormat(fmt)
 });
 if(file==='roots'){sh.getRange('B4:B11').setNumberFormat(pct);sh.getRange('B5').setNumberFormat(num);sh.getRange('B1:C1').format.columnWidth=26;}
 if(grid)d.forEach((row,i)=>row.slice(1).forEach((v,j)=>sh.getRangeByIndexes(i+3,j+1,1,1).format.fill=v>=0?'#C9E9DC':v< -800?'#F1C8C5':'#F9E8E3'));
}
await(await SpreadsheetFile.exportXlsx(wb)).save('reports/Scenario_Analysis.xlsx');
