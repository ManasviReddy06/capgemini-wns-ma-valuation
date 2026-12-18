$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$null=New-Item -ItemType Directory -Force release,qa
$x=New-Object -ComObject Excel.Application
try{
$x.DisplayAlerts=$false
$x.Visible=$false
$x.AutomationSecurity=3
$b=$x.Workbooks.Open("$root\outputs\merger\Capgemini_WNS_merger.xlsx",0,$true)
$b.SaveAs("$root\release\Acquisition.xlsx",51)
function Add-ModuleSheets($path,$prefix){
 $m=$x.Workbooks.Open("$root\outputs\$path",0,$true)
 foreach($sheet in $m.Worksheets){$sheet.Name=$prefix+$sheet.Name}
 $m.Worksheets.Copy([Type]::Missing,$b.Worksheets.Item($b.Worksheets.Count))
 $m.Close($false)
}
Add-ModuleSheets 'valuation\WNS_valuation.xlsx' 'D_'
Add-ModuleSheets 'relative\Relative_valuation.xlsx' 'R_'
Add-ModuleSheets 'Historical_analysis.xlsx' 'H_'
function Link-Model($name,$addr,$expr){
 $cell=$b.Worksheets.Item($name).Range($addr)
 $cell.Formula="=$expr"
 $cell.Font.Color=3562240
}
foreach($pair in '23:6','24:19','25:12','26:29','27:34','28:45','29:43','30:32','31:33','32:37','33:38','34:41','35:16','36:51','37:20','38:25','39:24','40:56','41:21','42:22','96:31','99:35','100:39'){
 $u,$w=$pair.Split(':')
 Link-Model Inputs "B$u" "H_Capgemini!F$w"
}
foreach($pair in '101:23','104:27','105:32'){
 $u,$w=$pair.Split(':')
 Link-Model Inputs "B$u" "H_WNS!F$w/1000"
}
Link-Model D_Inputs B11 'Inputs!B60'
Link-Model R_WNS B14 'Inputs!B64/1000'
Link-Model Deal B5 'IF(Inputs!B6>0,Inputs!B5/Inputs!B6-1,"INVALID")'
Link-Model D_Inputs B55 'IF(B53>0,B54*1000/B53,"INVALID")'
Link-Model D_Inputs B56 'IF(AND(B53>0,B54>0),(B36+B37)/(B36+B37+(B13-B14)/1000000*B55),"INVALID")'
Link-Model Checks B17 'MAX(0,Deal!B31-Inputs!B17,-Deal!B26,Inputs!B19-Opening!B13,Inputs!B87-Opening!B36)'
$b.Worksheets.Item('Checks').Range('A17').Value2='Issuance and liquidity shortfall'
foreach($pair in '35:21','36:30','37:31','38:16','39:15','40:11','41:45'){
 $u,$w=$pair.Split(':')
 Link-Model D_Inputs "B$u" "H_WNS!F$w/1000"
}
foreach($pair in '50:6','51:21','52:26','53:24','54:25','55:35','56:36','57:30','58:31','59:34'){
 $u,$w=$pair.Split(':')
 Link-Model Inputs "B$u" "H_WNS!F$w"
}
Link-Model R_WNS B20 'Inputs!B60/1000'
Link-Model Inputs B90 'D_Base!B32'
Link-Model Inputs B91 'D_Base!B35'
Link-Model Inputs B69 'D_Drivers!C10'
Link-Model Inputs B94 'D_Base!B15/D_Base!B4'
Link-Model D_Inputs B21 'Inputs!B5'
Link-Model R_WNS B10 'Inputs!B5'
Link-Model R_WNS B9 'D_Base!B35'
Link-Model R_WNS B11 'D_Base!B31'
Link-Model R_WNS B12 'D_Base!B7'
Link-Model R_WNS B23 'D_Drivers!C5'
Link-Model R_WNS B24 'D_Drivers!C8'
$b.Worksheets.Item('R_WNS').Range('A26').Value2='Live DCF values'
for($i=27;$i -le 29;$i++){
 $c='BCD'[$i-27]
 Link-Model R_WNS "B$i" "D_Value!$($c)6"
 Link-Model R_WNS "C$i" "D_Value!$($c)7"
}
foreach($c in 'B','C','D','E','F','G'){
 Link-Model Calendar "$($c)4" "D_Base!$($c)7"
 for($i=5;$i -le 8;$i++){
 $j=@(10,13,14,15)[$i-5]
 if($c -eq 'B' -and $i -eq 8){continue}
 Link-Model Calendar "$c$i" "D_Base!$c$j/D_Base!$($c)4"
 }
}
for($i=0;$i -lt 5;$i++){
 $c='BCDEF'[$i]
 $j=29+$i
 Link-Model D_Inputs "B$j" "H_WNS!$($c)6/1000"
 Link-Model D_Inputs "C$j" "H_WNS!$($c)7"
 Link-Model D_Inputs "D$j" "H_WNS!$($c)13/1000"
}
foreach($pair in '3:6','5:13','6:17','16:11','17:44','18:45','19:21','21:30','22:31'){
 $u,$w=$pair.Split(':')
 Link-Model R_WNS "B$u" "H_WNS!F$w/1000"
}
$s=$b.Worksheets.Add($b.Worksheets.Item(1))
$s.Name='Decision'
$x.ActiveWindow.DisplayGridlines=$false
$s.Columns.Item(1).ColumnWidth=33
$s.Columns.Item(2).ColumnWidth=21
$s.Columns.Item(3).ColumnWidth=72
$s.Range('A1:C26').Font.Name='Calibri'
$s.Range('A1:C26').Font.Size=11
$s.Range('A1:C26').RowHeight=21
function Band($row,$title){
 $a=$s.Range("A$row"+":C$row")
 $a.Merge()
 $a.Cells.Item(1,1).Value2=$title
 $a.Interior.Color=4731154
 $a.Font.Color=16777215
 $a.Font.Bold=$true
 $a.RowHeight=27
}
Band 1 'CAPGEMINI    /    WNS           Acquisition decision      |      7 July 2025'
Band 12 '02     Offer sensitivity     /     Buyer NPV in EUR millions'
Band 20 '03     Model guide     /     Select any tab name below'
function Entry($i,$label,$expr,$fmt,$note){
 $s.Range("A$i").Value2=$label
 $s.Range("B$i").Formula="=$expr"
 $s.Range("B$i").NumberFormat=$fmt
 $s.Range("C$i").Value2=$note
 if($i%2 -eq 0){$s.Range("A$i"+":C$i").Interior.Color=16118510}
}
$usd='"$"0.00'
$eur='#,##0.00;[Red](#,##0.00);0.00'
Entry 2 'Merger case' 'Control!B2' 'General' 'Select a case in Control B2. Standalone assumptions use D_Drivers C.'
Entry 3 'Offer per share' 'Inputs!B5' $usd 'Change Inputs B5 to reprice all three valuation modules.'
Entry 4 'Premium over July 3' 'Deal!B5' '0.00%' 'Last unaffected NYSE close. VWAP comparisons use other windows.'
Entry 5 'Standalone DCF' 'D_Base!B36' $usd 'USD per diluted proxy share. Calendar links annual DCF forecasts.'
Entry 6 'Benefits PV' 'Economics!B12' $eur 'EUR m after tax and incremental working capital.'
Entry 7 'Buyer NPV' 'Summary!B24' $eur 'EUR m after all modeled purchase and implementation payments.'
Entry 8 'Break-even offer' 'Summary!B27' $usd 'The buyer earns zero NPV at this price with the current assumptions.'
Entry 9 '2026 normalized EPS' 'Summary!C11' '0.00%' 'Accretion before benefits. Compare with the announced expectation.'
Entry 10 '2027 normalized EPS' 'Summary!D12' '0.00%' 'Accretion including realized benefits in the selected case.'
Entry 11 'Model status' 'IFERROR(IF(AND(COUNT(B3:B10)=8,Inputs!B6>0,D_Inputs!B53>0,D_Inputs!B54>0,Inputs!B93>=0,Inputs!B45>0,Inputs!B46>=Inputs!B45,COUNT(H_Capgemini!F6,H_Capgemini!F12,H_Capgemini!F16,H_Capgemini!F19:F22,H_Capgemini!F24:F25,H_Capgemini!F29,H_Capgemini!F31:F36,H_Capgemini!F38:F40,H_Capgemini!F42,H_Capgemini!F45,H_Capgemini!F51,H_Capgemini!F56)=23,COUNT(H_WNS!F23,H_WNS!F27,H_WNS!F32,Inputs!B60,Inputs!B64)=5,COUNT(H_WNS!B6:F7,H_WNS!B13:F13)=15,COUNT(H_WNS!F11,H_WNS!F15:F17,H_WNS!F21,H_WNS!F24:F26,H_WNS!F30:F31,H_WNS!F34:F36,H_WNS!F44:F45)=15,MIN(R_Prices!C3:C10)>0,COUNT(R_Prices!C3:C10)=8,D_Inputs!B50="OK",ABS(D_Sensitivity!C25-B3)<0.0001,ABS(D_Sensitivity!C26-B3)<0.0001,Checks!B24="PASS",COUNTIF(D_Drivers!B22:D22,"OK")=3,ISNUMBER(B7),ABS(B16-B7)<0.000001),"PASS","REVIEW"),"REVIEW")' 'General' 'Checks key inputs, funding, terminal values and reverse prices.'
$s.Range('A13').Value2='Change in offer (USD)'
$s.Range('B13').Value2='Buyer NPV'
$s.Range('C13').Value2='Offer price per share (USD)'
for($i=14;$i -le 18;$i++){
 $s.Range("A$i").Value2=[double](($i-16)*5)
 $s.Range("A$i").Font.Color=12013312
 $s.Range("C$i").Formula="=B3+A$i"
 $s.Range("B$i").Formula="=B7-A$i*Economics!B16"
}
$s.Range('A14:A18').NumberFormat=$usd
$s.Range('C14:C18').NumberFormat=$usd
$s.Range('B14:B18').NumberFormat=$eur
$s.Range('A13:C13').Font.Bold=$true
$s.Range('A7:C7').Font.Bold=$true
$s.Range('A19').Value2='Linear price test'
$s.Range('C19').Value2='Hold operations fixed. D_Sensitivity contains both two-way grids.'
$i=21
foreach($name in 'Control','D_Drivers','D_Sensitivity','R_Summary','H_Overview','Checks'){
 $null=$s.Hyperlinks.Add($s.Range("A$i"),'',"'" + $name + "'!A1",'Open section',$name)
 $s.Range("C$i").Value2=@('Scenario and integration inputs. Blue indicates inputs.','Base growth, margin, tax, terminal return and discount rates.','WACC versus growth and margin versus sales growth.','Peer multiples, control deals and linked source registers.','Historical statements in native units. Source observations stay fixed.','Review funding, purchase accounting and balance sheet checks.')[$i-21]
 $i++
}
$s.PageSetup.Orientation=2
$s.PageSetup.Zoom=$false
$s.PageSetup.FitToPagesWide=1
$s.PageSetup.FitToPagesTall=1
$s.PageSetup.PrintArea='A1:C26'
foreach($link in $b.LinkSources(1)){if($link){$b.ChangeLink($link,$b.FullName,1)}}
foreach($link in $b.LinkSources(1)){if($link){$b.BreakLink($link,1)}}
$x.CalculateFullRebuild()
$b.Save()
$ctrl=$b.Worksheets.Item('Control')
$ledger=Import-Csv 'outputs/merger/ledger.csv' | Where-Object {$_.formula} | Group-Object sheet
foreach($case in 'High','Downside','Zero','Low','Midpoint'){
 $ctrl.Range('B2').Value2=$case
 $x.CalculateFullRebuild()
 Write-Host $case $s.Range('B7').Text $s.Range('B11').Text
 if($s.Range('B11').Text -ne 'PASS'){throw 'Model fail'}
 foreach($g in $ledger){
  $values=$b.Worksheets.Item($g.Name).UsedRange.Value2
  foreach($l in $g.Group){
   if([math]::Abs($values[[int]$l.row,[int]$l.column]-[double]$l.$case) -gt 1e-6){throw $l.key}
  }
 }
}
$g=$b.Worksheets.Item('D_Drivers').Range('C4')
$old=$g.Value2
$before=$s.Range('B7').Value2
$g.Formula=[string]($old+0.01)
$x.CalculateFullRebuild()
if($s.Range('B7').Value2 -le $before){throw 'Growth link'}
$g.Formula=[string]$old
$offer=$b.Worksheets.Item('Inputs').Range('B5')
$old=$offer.Value2
$offer.Formula=[string]$s.Range('B8').Value2
$x.CalculateFullRebuild()
if([math]::Abs($s.Range('B7').Value2) -gt 1e-6){throw 'Price root'}
$offer.Formula=[string]$old
$x.CalculateFullRebuild()
$s.Activate()
$x.ActiveWindow.Zoom=85
$b.Save()
$s.ExportAsFixedFormat(0,"$root\qa\Decision.pdf")
}finally{if($b){$b.Close($false)};$x.Quit()}
