$ErrorActionPreference = 'Stop'

$projectRoot = Split-Path -Parent $PSScriptRoot
$buildDir = Join-Path $projectRoot 'keyman\build'
$sourceDir = Join-Path $projectRoot 'keyman\source'

$kmc = Get-Command kmc -ErrorAction SilentlyContinue
if (-not $kmc) {
    throw 'kmc bulunamadı. Keyman Developer kurun veya: npm install -g @keymanapp/kmc'
}

New-Item -ItemType Directory -Path $buildDir -Force | Out-Null
& $kmc.Source build (Join-Path $sourceDir 'osmanlica_q.kmn') --out-file (Join-Path $buildDir 'osmanlica_q.kmx')
& $kmc.Source build (Join-Path $sourceDir 'osmanlica_q.kps') --out-file (Join-Path $buildDir 'osmanlica_q.kmp')

Write-Host "Oluşturuldu: $buildDir\osmanlica_q.kmp"
