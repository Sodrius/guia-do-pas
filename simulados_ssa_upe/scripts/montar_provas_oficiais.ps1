[CmdletBinding()]
param(
    [switch]$PlanOnly,
    [string]$Filter = '',
    [int]$Max = 0,
    [int]$MaxTimeSec = 600
)

$ErrorActionPreference = 'Continue'
$root      = Split-Path -Parent $PSScriptRoot            # ...\simulados_ssa_upe
$rawRoot   = Join-Path $root 'corpus\raw\ssa_upe'
$cleanRoot = Join-Path $root 'corpus\provas_oficiais'
$base      = 'https://processodeingresso.upe.pe.gov.br'
$tsvs      = @('links_ssa1_descobertos.tsv','links_ssa2_descobertos.tsv','links_ssa3_descobertos.tsv') |
             ForEach-Object { Join-Path $root ("research\" + $_) }

function Test-Pdf([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return $false }
    try {
        $fs = [IO.File]::OpenRead($path)
        try {
            if ($fs.Length -lt 1000) { return $false }
            $head = New-Object byte[] 4; [void]$fs.Read($head,0,4)
            $tl = [Math]::Min(2048,$fs.Length); [void]$fs.Seek(-$tl,[IO.SeekOrigin]::End)
            $tail = New-Object byte[] $tl; [void]$fs.Read($tail,0,$tl)
            return ([Text.Encoding]::ASCII.GetString($head) -eq '%PDF') -and `
                   ([Text.Encoding]::ASCII.GetString($tail).Contains('%%EOF'))
        } finally { $fs.Dispose() }
    } catch { return $false }
}

# --- index every valid PDF already in raw, keyed by lowercased basename ---
$rawIndex = @{}
Get-ChildItem -LiteralPath $rawRoot -Recurse -Filter *.pdf -File | ForEach-Object {
    if (Test-Pdf $_.FullName) {
        $k = $_.Name.ToLowerInvariant()
        if (-not $rawIndex.ContainsKey($k)) { $rawIndex[$k] = $_.FullName }
    }
}

function Classify([string]$url) {
    $name = [Uri]::UnescapeDataString([IO.Path]::GetFileName($url))
    $u = $url
    # fase
    $fase = $null
    if ($u -match '(?i)arquivos/ssa[_]?([123])') { $fase = [int]$Matches[1] }
    elseif ($u -match '(?i)fase\s*(i{1,3})') {
        $fase = @{ 'i'=1; 'ii'=2; 'iii'=3 }[$Matches[1].ToLower()]
    } elseif ($u -match '(?i)([123])\s*fase') { $fase = [int]$Matches[1] }
    # dia -- prefer digit glued/one-sep BEFORE "dia" (1DIA, 2-DIA, 1_DIA, 2 DIA);
    #        fallback to digit AFTER "dia" only when not part of a longer number (DIA-1 ok, DIA-2026 not)
    $dia = $null
    if     ($name -match '(?i)([12])[ _\-]?d[íi]?a')            { $dia = [int]$Matches[1] }
    elseif ($name -match '(?i)d[íi]?a[ _\-]?([12])(?![0-9])')   { $dia = [int]$Matches[1] }
    # tipo
    $tipo = $null
    if     ($name -match '(?i)errata')                          { $tipo = 'skip' }
    elseif ($name -match '(?i)manual')                          { $tipo = 'manual' }
    elseif ($name -match '(?i)recurso|resposta')               { $tipo = 'skip' }
    elseif ($name -match '(?i)gabarito' -and $name -match '(?i)definitiv') { $tipo = 'gab_def' }
    elseif ($name -match '(?i)gabarito')                        { $tipo = 'gab_pre' }
    elseif ($name -match '(?i)prova|caderno|fase' -or $dia)    { $tipo = 'prova' }
    else                                                        { $tipo = 'skip' }
    [pscustomobject]@{ Name=$name; Url=$u; Fase=$fase; Dia=$dia; Tipo=$tipo }
}

function Resolve-Url([int]$ano,[string]$link) {
    if ($link -match '^https?://') { $u = $link }
    elseif ($link.StartsWith('./')) { $u = "$base/processo$ano/" + $link.Substring(2) }
    elseif ($link.StartsWith('/'))  { $u = $base + $link }
    else { $u = "$base/processo$ano/" + $link }
    return ($u -replace ' ', '%20')
}

# --- parse all tsv lines ---
$rows = New-Object System.Collections.Generic.List[object]
foreach ($tsv in $tsvs) {
    if (-not (Test-Path -LiteralPath $tsv)) { continue }
    foreach ($line in Get-Content -LiteralPath $tsv) {
        if ($line -notmatch '^(?<y>\d{4})\t(?<l>.+)$') { continue }
        $ano = [int]$Matches.y
        $url = Resolve-Url $ano $Matches.l
        $c = Classify $url
        if ($c.Tipo -eq 'skip') { continue }
        if (-not $c.Fase) { continue }
        if ($c.Tipo -ne 'manual' -and -not $c.Dia) { continue }
        $rows.Add([pscustomobject]@{
            Fase=$c.Fase; Ano=$ano; Dia=$c.Dia; Tipo=$c.Tipo; Url=$c.Url; Name=$c.Name
        })
    }
}

# --- append authoritative rows from fontes.csv (curated catalog) ---
$fontesCsv = Join-Path $root 'research\fontes.csv'
$tipoMap = @{ 'caderno_prova'='prova'; 'gabarito_definitivo'='gab_def'; 'gabarito_preliminar'='gab_pre'; 'manual'='manual' }
if (Test-Path -LiteralPath $fontesCsv) {
    Import-Csv -LiteralPath $fontesCsv | ForEach-Object {
        if (-not $tipoMap.ContainsKey($_.tipo_documento)) { return }
        $tipo = $tipoMap[$_.tipo_documento]
        if ($_.fase -notmatch '(?i)ssa([123])') { return }
        $fase = [int]$Matches[1]
        $ano = [int]$_.ano_processo
        $dia = $null; if ($_.dia -match '([12])') { $dia = [int]$Matches[1] }
        if ($tipo -ne 'manual' -and -not $dia) { return }
        $url = ($_.url_original -replace ' ', '%20')
        $rows.Add([pscustomobject]@{
            Fase=$fase; Ano=$ano; Dia=$dia; Tipo=$tipo; Url=$url
            Name=[IO.Path]::GetFileName($_.url_original)
        })
    }
}

# --- selection / dedup ---
$plan = New-Object System.Collections.Generic.List[object]

# provas: 1 por fase/ano/dia
$rows | Where-Object Tipo -eq 'prova' | Group-Object Fase,Ano,Dia | ForEach-Object {
    $pick = $_.Group | Select-Object -First 1
    $plan.Add([pscustomobject]@{
        Clean = ('SSA{0}_{1}_Prova_Dia{2}.pdf' -f $pick.Fase,$pick.Ano,$pick.Dia)
        Fase=$pick.Fase; Ano=$pick.Ano; Cat='Prova'; Url=$pick.Url; Src=$pick.Name
    })
}
# gabaritos: definitivo preferido, senao preliminar
$rows | Where-Object { $_.Tipo -in @('gab_def','gab_pre') } | Group-Object Fase,Ano,Dia | ForEach-Object {
    $pick = $_.Group | Sort-Object @{e={ if($_.Tipo -eq 'gab_def'){0}else{1} }} | Select-Object -First 1
    $plan.Add([pscustomobject]@{
        Clean = ('SSA{0}_{1}_Gabarito_Dia{2}.pdf' -f $pick.Fase,$pick.Ano,$pick.Dia)
        Fase=$pick.Fase; Ano=$pick.Ano; Cat='Gabarito'; Url=$pick.Url; Src=$pick.Name
    })
}
# manuais: 1 por fase/ano
$rows | Where-Object Tipo -eq 'manual' | Group-Object Fase,Ano | ForEach-Object {
    $pick = $_.Group | Sort-Object @{e={ if($_.Name -match '(?i)final|revisad|definitiv'){0}else{1} }} | Select-Object -First 1
    $plan.Add([pscustomobject]@{
        Clean = ('SSA{0}_{1}_Manual.pdf' -f $pick.Fase,$pick.Ano)
        Fase=$pick.Fase; Ano=$pick.Ano; Cat='Manual'; Url=$pick.Url; Src=$pick.Name
    })
}

# --- attach source resolution (raw copy vs download) ---
foreach ($p in $plan) {
    $bn = [Uri]::UnescapeDataString([IO.Path]::GetFileName(([Uri]$p.Url).AbsolutePath)).ToLowerInvariant()
    if ($rawIndex.ContainsKey($bn)) {
        $p | Add-Member SourceType 'raw'     -Force
        $p | Add-Member SourcePath $rawIndex[$bn] -Force
    } else {
        $p | Add-Member SourceType 'download' -Force
        $p | Add-Member SourcePath ''         -Force
    }
}

# --- augment from raw: fill (fase,ano,dia,cat) slots already downloaded but absent from TSVs ---
$have = @{}; foreach ($p in $plan) { $have[$p.Clean] = $true }
$catMap = @{ 'prova'='Prova'; 'gab_def'='Gabarito'; 'gab_pre'='Gabarito'; 'manual'='Manual' }
Get-ChildItem -LiteralPath $rawRoot -Recurse -Filter *.pdf -File | ForEach-Object {
    $full = $_.FullName
    if (-not (Test-Pdf $full)) { return }
    $rel = $full.Substring($rawRoot.Length).TrimStart('\')
    if ($rel -notmatch '(?i)^ssa([123])\\') { return }
    $fase = [int]$Matches[1]
    $ano = $null
    if ($rel -match '(?i)processo_?(\d{4})') { $ano = [int]$Matches[1] }
    else {
        # strip leading UPE timestamp prefix (YYYYMMDDHHMM_-_) then take the LAST 4-digit year
        $stripped = $_.Name -replace '^\d{12}_-_',''
        $ys = [regex]::Matches($stripped,'(20\d\d)')
        if ($ys.Count -gt 0) { $ano = [int]$ys[$ys.Count-1].Groups[1].Value }
    }
    if (-not $ano) { return }
    $c = Classify $full
    if ($c.Tipo -eq 'skip') { return }
    if ($c.Tipo -ne 'manual' -and -not $c.Dia) { return }
    $cat = $catMap[$c.Tipo]
    $clean = if ($cat -eq 'Manual') { 'SSA{0}_{1}_Manual.pdf' -f $fase,$ano }
             else { 'SSA{0}_{1}_{2}_Dia{3}.pdf' -f $fase,$ano,$cat,$c.Dia }
    if ($have.ContainsKey($clean)) { return }
    $have[$clean] = $true
    $item = [pscustomobject]@{
        Clean=$clean; Fase=$fase; Ano=$ano; Cat=$cat; Url=''; Src=$_.Name
    }
    $item | Add-Member SourceType 'raw' -Force
    $item | Add-Member SourcePath $full -Force
    $plan.Add($item)
}

$plan = $plan | Sort-Object Fase,Ano,Cat,Clean

if ($PlanOnly) {
    $planCsv = Join-Path $root 'research\plano_provas_oficiais.csv'
    $plan | Select-Object Fase,Ano,Cat,Clean,SourceType,Src,Url | Export-Csv -LiteralPath $planCsv -NoTypeInformation -Encoding UTF8
    Write-Host ("Plano: {0} itens  ->  {1}" -f $plan.Count, $planCsv)
    Write-Host ("  copiar de raw : {0}" -f (($plan | Where-Object SourceType -eq 'raw').Count))
    Write-Host ("  baixar        : {0}" -f (($plan | Where-Object SourceType -eq 'download').Count))
    Write-Host ''
    $plan | Group-Object Fase | ForEach-Object {
        Write-Host ("=== SSA{0} ===" -f $_.Name)
        $_.Group | Sort-Object Ano,Cat | ForEach-Object {
            Write-Host ("  [{0,-8}] {1,-34} <- {2}" -f $_.SourceType,$_.Clean,$_.Src)
        }
    }
    Write-Host ''
    Write-Host '===== LACUNAS (esperado prova+gabarito d1/d2 por ano com prova) ====='
    $have2 = @{}; foreach ($p in $plan) { $have2[$p.Clean] = $true }
    foreach ($f in 1..3) {
        $anos = $plan | Where-Object { $_.Fase -eq $f -and $_.Cat -eq 'Prova' } | Select-Object -Expand Ano -Unique | Sort-Object
        foreach ($a in $anos) {
            $miss = @()
            foreach ($cat in 'Prova','Gabarito') { foreach ($d in 1,2) {
                $n = 'SSA{0}_{1}_{2}_Dia{3}.pdf' -f $f,$a,$cat,$d
                if (-not $have2.ContainsKey($n)) { $miss += ($cat[0].ToString()+'d'+$d) }
            } }
            if (-not $have2.ContainsKey(('SSA{0}_{1}_Manual.pdf' -f $f,$a))) { $miss += 'Manual' }
            if ($miss.Count) { Write-Host ("  SSA{0} {1}: falta {2}" -f $f,$a,($miss -join ', ')) }
        }
    }
    return
}

# ================= EXECUTION =================
function Get-File([string]$url,[string]$dest) {
    # server supports ranges (206); resume across attempts and reruns by keeping .part
    $part = $dest + '.part'
    for ($try=1; $try -le 2; $try++) {
        & curl.exe --http1.1 --location --fail --silent --show-error `
            --connect-timeout 20 --max-time $MaxTimeSec --continue-at - `
            --user-agent 'Mozilla/5.0' --output $part $url
        $rc = $LASTEXITCODE
        if (Test-Pdf $part) {
            Move-Item -LiteralPath $part -Destination $dest -Force
            return $true
        }
        # rc 33/36 = range/resume mismatch: restart clean once
        if ($rc -in 33,36) { Remove-Item -LiteralPath $part -Force -ErrorAction SilentlyContinue }
    }
    return $false   # keep .part so a later run resumes
}

$logPath = Join-Path $root 'research\log_provas_oficiais.txt'
$manPath = Join-Path $root 'research\manifesto_provas_oficiais.csv'
"[{0}] iniciando execucao: {1} itens" -f (Get-Date -Format s), $plan.Count | Set-Content -LiteralPath $logPath -Encoding UTF8

if ($Filter) { $plan = $plan | Where-Object { $_.Clean -match $Filter } }

$man = New-Object System.Collections.Generic.List[object]
$done = 0; $fail = 0
foreach ($p in $plan) {
    $destDir = Join-Path $cleanRoot ('SSA{0}\{1}' -f $p.Fase,$p.Ano)
    New-Item -ItemType Directory -Path $destDir -Force | Out-Null
    $dest = Join-Path $destDir $p.Clean
    $status = ''
    if ((Test-Path -LiteralPath $dest) -and (Test-Pdf $dest)) {
        $status = 'ja_existia'
    } elseif ($p.SourceType -eq 'raw') {
        Copy-Item -LiteralPath $p.SourcePath -Destination $dest -Force
        $status = if (Test-Pdf $dest) { 'copiado_raw' } else { 'erro_copia' }
    } else {
        $status = if (Get-File $p.Url $dest) { 'baixado' } else { 'erro_download' }
    }
    if ($status -like 'erro*') { $fail++ } elseif ($status -ne 'ja_existia') { $done++ }
    $sha = ''; $bytes = 0
    if (Test-Path -LiteralPath $dest) {
        $bytes = (Get-Item -LiteralPath $dest).Length
        if (Test-Pdf $dest) { $sha = (Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant() }
    }
    $man.Add([pscustomobject][ordered]@{
        arquivo=('SSA{0}/{1}/{2}' -f $p.Fase,$p.Ano,$p.Clean)
        fase=('SSA'+$p.Fase); ano_processo=$p.Ano; categoria=$p.Cat
        origem=$p.SourceType; status=$status; bytes=$bytes; sha256=$sha
        fonte=$(if($p.Url){$p.Url}else{$p.Src})
    })
    "[{0}] {1,-34} {2}" -f (Get-Date -Format HH:mm:ss), $p.Clean, $status |
        Add-Content -LiteralPath $logPath -Encoding UTF8
    $man | Export-Csv -LiteralPath $manPath -NoTypeInformation -Encoding UTF8
    if ($Max -gt 0 -and ($done + $fail) -ge $Max) { break }
}

# indice legivel
$idx = New-Object System.Collections.Generic.List[string]
$idx.Add('# Provas oficiais SSA/UPE — conjunto organizado')
$idx.Add('')
$idx.Add(('Gerado em {0}. Ano = "processo" da UPE (a prova e aplicada em dez. do ano anterior).' -f (Get-Date -Format 'yyyy-MM-dd')))
$idx.Add('Cada dia tem 1 caderno de prova + 1 gabarito (definitivo quando disponivel). Manual do candidato quando existe.')
$idx.Add('')
$man | Group-Object fase | ForEach-Object {
    $idx.Add(('## ' + $_.Name)); $idx.Add('')
    $_.Group | Group-Object ano_processo | Sort-Object Name | ForEach-Object {
        $ok = ($_.Group | Where-Object { $_.status -notlike 'erro*' }).Count
        $idx.Add(('- **{0}** ({1} arquivos): {2}' -f $_.Name, $ok, (($_.Group | Sort-Object arquivo | ForEach-Object { $_.arquivo.Split('/')[-1] }) -join ', ')))
    }
    $idx.Add('')
}
$idx | Set-Content -LiteralPath (Join-Path $cleanRoot 'INDICE.md') -Encoding UTF8

"[{0}] concluido. ok={1} falhas={2}" -f (Get-Date -Format s), $done, $fail | Add-Content -LiteralPath $logPath -Encoding UTF8
Write-Host ("CONCLUIDO: ok={0} falhas={1}  ->  {2}" -f $done,$fail,$cleanRoot)
