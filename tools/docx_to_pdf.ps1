# Convertit des fichiers Word (.docx) en PDF avec Microsoft Word (mise en page fidèle).
# Usage : powershell -ExecutionPolicy Bypass -File docx_to_pdf.ps1 <fichier.docx ou dossier> [...]
# Crée <nom>.pdf à côté de chaque .docx (écrase l'ancienne version).
param([Parameter(Mandatory = $true, ValueFromRemainingArguments = $true)][string[]]$Paths)

$files = foreach ($p in $Paths) {
    $item = Get-Item -LiteralPath $p
    if ($item.PSIsContainer) { Get-ChildItem -LiteralPath $item.FullName -Filter *.docx | Where-Object { $_.Name -notlike '~$*' } }
    else { $item }
}
if (-not $files) { Write-Error "Aucun fichier .docx trouvé."; exit 1 }

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    foreach ($f in $files) {
        $pdf = [IO.Path]::ChangeExtension($f.FullName, '.pdf')
        $doc = $word.Documents.Open($f.FullName, $false, $true)  # lecture seule
        try { $doc.ExportAsFixedFormat($pdf, 17) ; "OK  $pdf  ($($doc.ComputeStatistics(2)) pages)" }  # 17 = PDF
        finally { $doc.Close($false) }
    }
}
finally {
    $word.Quit()
    [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}
