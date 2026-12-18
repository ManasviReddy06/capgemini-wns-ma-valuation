$ErrorActionPreference='Stop'
$x=New-Object -ComObject Excel.Application
try {
 $x.Visible=$false
 $x.DisplayAlerts=$false
 $x.AutomationSecurity=3
 $b=$x.Workbooks.Open((Resolve-Path release/Acquisition.xlsx).Path,0,$true)
 $x.Iteration=$false
 $x.CalculateFullRebuild()
 if ($b.LinkSources(1)){throw 'External workbook reference'}
 foreach($s in $b.Worksheets){
  $s.Activate()
  if($null -ne $x.CircularReference){throw "Cycle on $($s.Name)"}
  $errCells=$null
  try{$errCells=$s.UsedRange.SpecialCells(-4123,16)}catch{if($_.Exception.HResult -ne -2146827284){throw}}
  if($null -ne $errCells){throw "Error on $($s.Name)"}
 }
 "Excel checked $($b.Worksheets.Count) sheets, iteration disabled"
 $d=$b.Worksheets.Item('Decision')
 $ctrl=$b.Worksheets.Item('Control').Range('B2')
 $groups=Import-Csv outputs/merger/ledger.csv | Where-Object {$_.formula} | Group-Object sheet
 foreach($scenario in 'Downside','Low','High','Zero','Midpoint'){
  $ctrl.Value2=$scenario
  $x.CalculateFullRebuild()
  if($d.Range('B11').Text -ne 'PASS'){throw "Gate $scenario"}
  $count=0
  foreach($g in $groups){
   $values=$b.Worksheets.Item($g.Name).UsedRange.Value2
   foreach($line in $g.Group){
    $actual=$values[[int]$line.row,[int]$line.column]
    if($null -eq $actual -or [string]::IsNullOrEmpty($line.$scenario) -or [math]::Abs($actual-[double]$line.$scenario) -gt 1e-7){throw "$scenario $($line.key)"}
    $count++
   }
  }
  if($count -lt 500){throw 'Incomplete ledger'}
  "$scenario ledger reconciled $count cells"
 }
 foreach($case in 'H_WNS,F7,blank,REVIEW','R_Prices,C7,blank,REVIEW','Inputs,B5,80,PASS','Inputs,B5,125,REVIEW','D_Drivers,C4,-0.99,REVIEW'){
  $name,$address,$value,$expected=$case.Split(',')
  $c=$b.Worksheets.Item($name).Range($address)
  $old=$c.Formula
  if($value -eq 'blank'){$c.ClearContents()|Out-Null}else{$c.Formula=$value}
  $x.CalculateFullRebuild()
  "$case actual $($d.Range('B11').Text)"
  if($expected -ne $d.Range('B11').Text){throw 'Status'}
  $c.Formula=$old
  $x.CalculateFullRebuild()
  if($d.Range('B11').Text -ne 'PASS'){throw 'Restore'}
 }
}finally{if($b){$b.Close($false)};$x.Quit()}
