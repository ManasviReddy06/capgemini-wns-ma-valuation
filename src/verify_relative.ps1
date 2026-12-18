$ErrorActionPreference='Stop'
$path=Join-Path (Get-Location) 'outputs/relative'
$app=New-Object -ComObject Excel.Application
try {
    $app.Visible=$false
    $app.DisplayAlerts=$false
    $app.AutomationSecurity=3
    $book=$app.Workbooks.Open("$path\Relative_valuation.xlsx",0,$false)
    $app.CalculateFullRebuild()
    $s=$book.Worksheets.Item('Summary')
    $before=$s.Range('C3').Value2
    $p=$book.Worksheets.Item('Prices')
    $i=3
    while ($i -le 10 -and $p.Cells.Item($i,1).Value2 -ne 'G') {$i++}
    if ($i -gt 10) {throw 'Missing G'}
    $cell=$p.Cells.Item($i,3)
    $old=$cell.Value2
    $cell.Value2=[double]$old+1.0
    $app.CalculateFull()
    if ($s.Range('C3').Value2 -le $before) {throw 'Refresh failed'}
    $cell.Value2=$old
    $app.CalculateFullRebuild()
    if ($s.Range('C3').Value2 -ne $before) {throw 'Reset failed'}
    Write-Output "Core $before, expanded $($s.Range('C8').Value2)"
    $book.Save()
} finally {
    if ($book) {$book.Close($false)}
    $app.Quit()
    [void][Runtime.Interopservices.Marshal]::ReleaseComObject($app)
}
