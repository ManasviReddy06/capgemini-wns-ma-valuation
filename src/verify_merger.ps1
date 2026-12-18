$ErrorActionPreference='Stop'
$path=Join-Path (Get-Location) 'outputs/merger'
$ledger=Import-Csv "$path\ledger.csv" | Where-Object { $_.formula } | Group-Object sheet
$app=New-Object -ComObject Excel.Application
try {
    $app.Visible=$false
    $app.DisplayAlerts=$false
    $app.AutomationSecurity=3
    $book=$app.Workbooks.Open("$path\Capgemini_WNS_merger.xlsx",0,$false)
    $control=$book.Worksheets.Item('Control')
    $inputs=$book.Worksheets.Item('Inputs')
    $checks=$book.Worksheets.Item('Checks')
    $econ=$book.Worksheets.Item('Economics')
    $result=foreach ($case in 'Downside','Low','High','Zero','Midpoint') {
        $control.Range('B2').Formula=[string]$case
        $app.CalculateFullRebuild()
        $gate=$checks.Range('B24').Text
        Write-Host "$case $gate NPV $($econ.Range('B14').Text)"
        if ($gate -ne 'PASS') {
            foreach ($r in 13..22) {Write-Host "$r $($checks.Range("B$r").Text)"}
            throw 'Integrity checks failed'
        }
        foreach ($group in $ledger) {
            $values=$book.Worksheets.Item($group.Name).UsedRange.Value2
            foreach ($line in $group.Group) {
                $row=[int]$line.row
                $column=[int]$line.column
                $num=$values[$row,$column]
                $diff=[math]::Abs([double]$num-[double]$line.$case)
                if ($diff -gt 0.000001) {throw "$case $($line.key) Excel $num Python $($line.$case)"}
                [pscustomobject]@{scenario=$case;key=$line.key;value=$num;absolute_error=$diff}
            }
        }
    }
    $original=$inputs.Range('B5').Value2
    $inputs.Range('B5').Value2=85.0
    $app.CalculateFull()
    if($checks.Range('B24').Text -ne 'PASS'){throw 'Issuance incorrectly includes cash-funded uses'}
    $inputs.Range('B5').Value2=125.0
    $app.CalculateFull()
    if($checks.Range('B24').Text -ne 'FAIL'){throw 'Over-limit issuance accepted'}
    $inputs.Range('B5').Value2=[double]$original
    $oldClose=$inputs.Range('B6').Value2
    $inputs.Range('B6').Value2=0.0
    $app.CalculateFull()
    if($checks.Range('B24').Text -ne 'FAIL'){throw 'Zero reference close accepted'}
    $inputs.Range('B6').Value2=[double]$oldClose
    $app.CalculateFull()
    $max=$econ.Range('B18').Value2
    $inputs.Range('B5').Value2=[double]$max
    $app.CalculateFull()
    if ([math]::Abs($econ.Range('B14').Value2) -gt 0.000001) {throw 'Price root failed'}
    $inputs.Range('B5').Value2=[double]$original
    $app.CalculateFull()
    $scale=$inputs.Range('B92').Value2
    $inputs.Range('B92').Value2=[double]$econ.Range('B33').Value2
    $app.CalculateFull()
    if ([math]::Abs($econ.Range('B14').Value2) -gt 0.000001) {throw 'Capture root failed'}
    $inputs.Range('B92').Value2=[double]$scale
    $inputs.Range('B92').ClearContents()
    $app.CalculateFull()
    if ($checks.Range('B24').Text -ne 'FAIL') {throw 'Missing value not detected'}
    $inputs.Range('B92').Value2=[double]$scale
    $app.CalculateFullRebuild()
    if ($checks.Range('B24').Text -ne 'PASS') {throw 'Restore failed'}
    $book.Save()
    $result | Export-Csv "$path\excel_validation.csv" -NoTypeInformation
    Write-Output "$($result.Count) calculations matched. Both break-even controls and missing input passed."
} finally {
    if ($book) {$book.Close($false)}
    $app.Quit()
    [void][Runtime.Interopservices.Marshal]::ReleaseComObject($app)
}

