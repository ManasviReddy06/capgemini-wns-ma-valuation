$ErrorActionPreference='Stop'
$path=Join-Path (Get-Location) 'outputs/valuation'
$app=New-Object -ComObject Excel.Application
try {
    $app.Visible=$false
    $app.DisplayAlerts=$false
    $app.AutomationSecurity=3
    $book=$app.Workbooks.Open("$path\WNS_valuation.xlsx",0,$false)
    $app.CalculateFullRebuild()
    $sheet=$book.Worksheets.Item('Value')
    $driver=$book.Worksheets.Item('Drivers')
    $inputs=$book.Worksheets.Item('Inputs')
    $before=$sheet.Range('C6').Value2
    Write-Output "$before | $($driver.Range('C22').Text) | $($inputs.Range('B50').Text)"
    if ($driver.Range('C22').Value2 -ne 'OK') {throw 'Invalid model'}
    $originalGrowth=$driver.Range('C11').Value2
    $originalRate=$inputs.Range('B3').Value2
    $driver.Range('C11').Value2=([double]$driver.Range('C21').Value2+0.01)
    $app.CalculateFull()
    if ($driver.Range('C22').Value2 -ne 'INVALID') {throw 'g guard failed'}
    $driver.Range('C11').Value2=$originalGrowth
    $inputs.Range('B3').ClearContents()
    $app.CalculateFull()
    if ($driver.Range('C22').Value2 -ne 'INVALID') {throw 'blank guard failed'}
    $inputs.Range('B3').Value2=([double]$originalRate+0.005)
    $app.CalculateFull()
    if ($sheet.Range('C6').Value2 -ge $before) {throw 'rate response failed'}
    $inputs.Range('B3').Value2=$originalRate
    $app.CalculateFullRebuild()
    if ([Math]::Abs($sheet.Range('C6').Value2-$before) -gt 0.0000001) {throw 'restore failed'}
    $book.Save()
    $sheet.Activate()
    foreach ($index in 1,2) {
        $chart=$sheet.ChartObjects($index)
        $chart.Activate()
        $file=if ($index -eq 1) {'waterfall'} else {'football_field'}
        $chart.Chart.Export("$path\$file.png",'PNG')
    }
    Write-Output 'Rate, blank and terminal growth tests passed'
} finally {
    if ($book) {$book.Close($false)}
    $app.Quit()
    [void][Runtime.Interopservices.Marshal]::ReleaseComObject($app)
}
