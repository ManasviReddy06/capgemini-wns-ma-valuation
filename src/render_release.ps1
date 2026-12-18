param([string]$mode="all")
$ErrorActionPreference='Stop'
$path=(Get-Location).Path+'\release'
if($mode -ne 'slides'){
 $word=New-Object -ComObject Word.Application
 try{
  $word.Visible=$false
  $word.DisplayAlerts=0
  $word.AutomationSecurity=3
  foreach($name in 'Research','Board_memo','Portfolio'){
   if(Test-Path "$path\$name.docx"){
    $doc=$word.Documents.Open("$path\$name.docx",$false,$true)
    $doc.ExportAsFixedFormat("$path\$name.pdf",17)
    $doc.Close(0)
   }
  }
 }finally{$word.Quit()}
}
if($mode -ne 'docs'){
 $ppt=New-Object -ComObject PowerPoint.Application
 $deck=$ppt.Presentations.Open("$path\Pitchbook.pptx",-1,0,0)
 try{
  $deck.SaveAs("$path\Pitchbook.pdf",32)
 }finally{$deck.Close();if($ppt.Presentations.Count -eq 0){$ppt.Quit()}}
}
