param(
    [int]$AnoInicial = 2017,
    [int]$AnoFinal = 2026
)

$ErrorActionPreference = 'Continue'
$projectRoot = Split-Path -Parent $PSScriptRoot
$discoveryPath = Join-Path $projectRoot 'research/links_ssa1_descobertos.tsv'
$statusPath = Join-Path $projectRoot ("research/status_download_provas_ssa1_{0}_{1}.csv" -f $AnoInicial,$AnoFinal)
$rawRoot = Join-Path $projectRoot 'corpus/raw/ssa_upe/ssa1'
$officialRoot = 'https://processodeingresso.upe.pe.gov.br'

if (-not (Test-Path -LiteralPath $discoveryPath)) {
    throw "Execute antes a descoberta de links: $discoveryPath"
}

$items = foreach ($line in Get-Content -LiteralPath $discoveryPath) {
    if ($line -notmatch '^(?<year>\d{4})\t(?<link>.+)$') { continue }
    $year = [int]$Matches.year
    $link = $Matches.link
    if ($year -lt $AnoInicial -or $year -gt $AnoFinal) { continue }
    if ($link -notmatch '(?i)(caderno[^/]*prova|prova[^/]*ssa|prova-ssa|caderno-de-provas)') { continue }
    if ($link -notmatch '(?i)\.pdf$') { continue }
    if ($link -match '(?i)manual|resultado|isenc|recurso|gabarito') { continue }

    if ($link -match '^https?://') { $url = $link }
    elseif ($link.StartsWith('./')) { $url = "$officialRoot/processo$year/" + $link.Substring(2) }
    elseif ($link.StartsWith('/processo')) { $url = $officialRoot + $link }
    else { $url = "$officialRoot/processo$year/" + $link.TrimStart('/') }

    $uri = [Uri]$url
    $fileName = [Uri]::UnescapeDataString([IO.Path]::GetFileName($uri.AbsolutePath))
    foreach ($invalid in [IO.Path]::GetInvalidFileNameChars()) { $fileName = $fileName.Replace($invalid, '_') }
    [pscustomobject]@{ Ano=$year; Url=$url.Replace(' ', '%20'); File=$fileName }
}

$items = $items | Sort-Object Ano,Url -Unique
$statusRows = @()
foreach ($item in $items) {
    $destination = Join-Path $rawRoot ("processo_{0}" -f $item.Ano)
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    $localPath = Join-Path $destination $item.File
    $partPath = $localPath + '.part'
    $valid = $false

    if (Test-Path -LiteralPath $localPath) {
        $stream = [IO.File]::OpenRead($localPath)
        try {
            $head = New-Object byte[] 4; [void]$stream.Read($head,0,4)
            $tailLength = [Math]::Min(1024,$stream.Length); [void]$stream.Seek(-$tailLength,[IO.SeekOrigin]::End)
            $tail = New-Object byte[] $tailLength; [void]$stream.Read($tail,0,$tailLength)
            $valid = ([Text.Encoding]::ASCII.GetString($head) -eq '%PDF') -and ([Text.Encoding]::ASCII.GetString($tail).Contains('%%EOF'))
        } finally { $stream.Dispose() }
    }

    if (-not $valid) {
        & curl.exe --http1.1 --location --fail --silent --show-error --connect-timeout 10 --max-time 180 --user-agent 'Mozilla/5.0' --continue-at - --output $partPath $item.Url
        if ($LASTEXITCODE -eq 0 -and (Test-Path -LiteralPath $partPath)) {
            $stream = [IO.File]::OpenRead($partPath)
            try {
                $head = New-Object byte[] 4; [void]$stream.Read($head,0,4)
                $tailLength = [Math]::Min(1024,$stream.Length); [void]$stream.Seek(-$tailLength,[IO.SeekOrigin]::End)
                $tail = New-Object byte[] $tailLength; [void]$stream.Read($tail,0,$tailLength)
                $valid = ([Text.Encoding]::ASCII.GetString($head) -eq '%PDF') -and ([Text.Encoding]::ASCII.GetString($tail).Contains('%%EOF'))
            } finally { $stream.Dispose() }
            if ($valid) { Move-Item -LiteralPath $partPath -Destination $localPath -Force }
        }
    }

    $statusRows += [pscustomobject][ordered]@{
        ano_processo=$item.Ano
        url=$item.Url
        arquivo_local=('corpus/raw/ssa_upe/ssa1/processo_' + $item.Ano + '/' + $item.File)
        status=if ($valid) {'validado'} elseif (Test-Path -LiteralPath $partPath) {'parcial'} else {'erro'}
        bytes=if ($valid) {(Get-Item -LiteralPath $localPath).Length} elseif (Test-Path -LiteralPath $partPath) {(Get-Item -LiteralPath $partPath).Length} else {0}
        sha256=if ($valid) {(Get-FileHash -LiteralPath $localPath -Algorithm SHA256).Hash.ToLowerInvariant()} else {''}
        data_acesso='2026-07-20'
        confiabilidade='oficial'
    }
    $statusRows | Export-Csv -LiteralPath $statusPath -NoTypeInformation -Encoding UTF8
}

$statusRows | Group-Object ano_processo,status | Select-Object Name,Count | Format-Table -AutoSize
