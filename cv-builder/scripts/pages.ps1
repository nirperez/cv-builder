param([string]$Docx, [string]$Pdf)
# Count pages of a .docx via Word COM; optionally export a PDF.
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Open($Docx, $false, $true)  # ReadOnly
$pages = $doc.ComputeStatistics(2)  # wdStatisticPages
if ($Pdf) { $doc.ExportAsFixedFormat($Pdf, 17) }   # 17 = wdExportFormatPDF
$doc.Close($false)
$word.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
Write-Output "PAGES=$pages"
