param([ValidateSet('before','after','review','stress')] [string]$Stage='after')
$ErrorActionPreference='Stop'
$dir=(New-Item -Type Directory -Force "qa/cross/$Stage").FullName
$paths=@('outputs/Historical_analysis.xlsx','outputs/valuation/WNS_valuation.xlsx','outputs/relative/Relative_valuation.xlsx','outputs/merger/Capgemini_WNS_merger.xlsx','release/Acquisition.xlsx','reports/Financial_Source_Register.xlsx','data/raw/betas24.xls','data/raw/vebitda24.xls')
if($Stage -eq 'review'){$paths=@('reports/Excel_Python_Reconciliation.xlsx')}
if($Stage -eq 'stress'){$paths=@('reports/Scenario_Analysis.xlsx')}
$paths+=@(Get-ChildItem qa/cross/embedded -Filter *.xlsx -ErrorAction SilentlyContinue | Where-Object {$Stage -notin 'review','stress'} | ForEach-Object {$_.FullName})
$x=New-Object -ComObject Excel.Application
$log=@()
$probes=@()
try{
 $x.Visible=$false
 $x.AutomationSecurity=3
 $x.DisplayAlerts=$false
 foreach($path in $paths){
  $file=Get-Item -LiteralPath $path
  $book=$x.Workbooks.Open($file.FullName,0,$true)
  try{
   $x.Iteration=$false
   $x.CalculateFullRebuild()
   $links=@($book.LinkSources(1) | Where-Object {$_}).Count
   foreach($sheet in $book.Worksheets){
    $cycle='unchecked'
    if($sheet.Visible -eq -1){
     $sheet.Activate()
     $cycle=if($null -ne $x.CircularReference){$x.CircularReference.Address()}else{'none'}
    }
    $errors='none'
    try{$errors=$sheet.UsedRange.SpecialCells(-4123,16).Address()}catch{if($_.Exception.HResult -ne -2146827284){throw}}
    $log+=[pscustomobject]@{file=$file.Name;sheet=$sheet.Name;cycle=$cycle;errors=$errors;links=$links}
   }
   if($file.Extension -eq '.xls'){$book.SaveAs("$dir\$($file.BaseName).xlsx",51)}
   else{$book.SaveCopyAs("$dir\$($file.Name)")}
   if($file.Name -in 'Acquisition.xlsx','Capgemini_WNS_merger.xlsx'){
    foreach($case in 'Downside','Zero','High','Low','Midpoint'){
     $book.Worksheets.Item('Control').Range('B2').Value2=$case
     $x.CalculateFullRebuild()
     $book.SaveCopyAs("$dir\$case-$($file.Name)")
    }
   }
   if($file.Name -eq 'Acquisition.xlsx'){
    $decision=$book.Worksheets.Item('Decision')
    foreach($test in 'Inputs,B5,80','Inputs,B16,1.1','D_Drivers,C4,0.06','D_Drivers,C6,0.15','D_Drivers,C11,0.03','Inputs,B60,150000','H_Capgemini,F6,23000','H_WNS,F44,200000','Inputs,B6,0','D_Inputs,B53,0','Inputs,B93,-1','R_Prices,C7,0','H_WNS,F7,blank'){
     $name,$addr,$value=$test.Split(',')
     $cell=$book.Worksheets.Item($name).Range($addr)
     $prior=$cell.Formula
     if($value -eq 'blank'){$null=$cell.ClearContents()}else{$cell.Formula=$value}
     $x.CalculateFullRebuild()
     $row=[pscustomobject]@{test=$test;gate=$decision.Range('B11').Text;npv=$decision.Range('B7').Value2;price=$decision.Range('B5').Value2;cash=$book.Worksheets.Item('R_WNS').Range('B8').Value2;buyer=$book.Worksheets.Item('Inputs').Range('B23').Value2}
     $probes+=$row
     $cell.Formula=$prior
     $x.CalculateFullRebuild()
    }
   }
   Write-Output $file.Name
  }finally{$book.Close($false)}
 }
}finally{if($probes.Count){$probes | Export-Csv "$dir/probes.csv" -NoTypeInformation}
$log | Export-Csv "$dir/native.csv" -NoTypeInformation;$x.Quit()}
