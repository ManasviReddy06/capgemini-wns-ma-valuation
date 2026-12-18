$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$app = New-Object -ComObject Excel.Application
try {
    $app.Visible = $false
    $app.DisplayAlerts = $false
    $app.AutomationSecurity = 3
    $book = $app.Workbooks.Open("$root\outputs\Historical_analysis.xlsx",0,$true)
    $app.CalculateFullRebuild()
    $out = foreach ($name in 'Overview','WNS','Capgemini') {
        $sheet = $book.Worksheets.Item($name)
        $area = $sheet.UsedRange
        $values = $area.Value2
        $formulas = $area.Formula
        for ($i=1; $i -le $values.GetLength(0); $i++) {
            for ($j=2; $j -le 6; $j++) {
                if (("$($formulas[$i,$j])").StartsWith('=')) {
                    [pscustomobject]@{sheet=$name;row=$i;column=$j;value=$values[$i,$j]}
                }
            }
        }
    }
    $out | Export-Csv "$root\outputs\excel_recalculation.csv" -NoTypeInformation
    $ws=$book.Worksheets.Item('WNS')
    $base=$ws.Range('B6').Value2
    $ws.Range('B6').ClearContents()
    $app.CalculateFull()
    if ($book.Worksheets.Item('Overview').Range('B6').Value2 -ne 'missing') {throw 'Missing revenue guard failed'}
    $ws.Range('B6').Value2=([double]$base+1)
    $app.CalculateFull()
    if ($book.Worksheets.Item('Overview').Range('B6').Value2 -ne ($base+1)) {throw 'Refresh failed'}
    Write-Output "$($out.Count) Excel results collected. Missing and changed revenue checks passed."
} finally {
    if ($book) {$book.Close($false)}
    $app.Quit()
    [void][Runtime.Interopservices.Marshal]::ReleaseComObject($app)
}
