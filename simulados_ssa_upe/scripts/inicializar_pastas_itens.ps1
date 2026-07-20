$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot

foreach ($simulado in @('simulado_01_ssa1', 'simulado_02_ssa1')) {
    for ($question = 1; $question -le 90; $question++) {
        $questionPath = Join-Path $projectRoot ('simulados/{0}/questoes/Q{1:d3}' -f $simulado, $question)
        foreach ($subfolder in @('item', 'resolucao', 'fontes', 'imagens', 'revisoes', 'aprovado')) {
            New-Item -ItemType Directory -Path (Join-Path $questionPath $subfolder) -Force | Out-Null
        }
    }
}

$count = (Get-ChildItem -Path (Join-Path $projectRoot 'simulados') -Directory -Recurse |
    Where-Object { $_.Name -match '^Q\d{3}$' }).Count
Write-Output "Pastas de itens prontas: $count"
