param(
    [int]$Conc = 5,        # downloads simultaneos
    [int]$PerFile = 220,   # max-time por arquivo (s)
    [int]$Budget = 500,    # orcamento total da janela (s) antes de sair limpo
    [string]$Exclude = '', # regex de Clean a pular
    [string]$Include = ''  # regex de Clean a manter (particao)
)
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
$cleanRoot = Join-Path $root 'corpus\provas_oficiais'
$planCsv = Join-Path $root 'research\plano_provas_oficiais.csv'

function Test-Pdf([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return $false }
    try {
        $fs = [IO.File]::OpenRead($path)
        try {
            if ($fs.Length -lt 1000) { return $false }
            $h = New-Object byte[] 4; [void]$fs.Read($h,0,4)
            $tl = [Math]::Min(2048,$fs.Length); [void]$fs.Seek(-$tl,[IO.SeekOrigin]::End)
            $t = New-Object byte[] $tl; [void]$fs.Read($t,0,$tl)
            return ([Text.Encoding]::ASCII.GetString($h) -eq '%PDF') -and `
                   ([Text.Encoding]::ASCII.GetString($t).Contains('%%EOF'))
        } finally { $fs.Dispose() }
    } catch { return $false }
}

function Get-Missing {
    $list = New-Object System.Collections.Generic.List[object]
    Import-Csv -LiteralPath $planCsv | Where-Object { $_.Cat -eq 'Prova' -and $_.Url -and ($Exclude -eq '' -or $_.Clean -notmatch $Exclude) -and ($Include -eq '' -or $_.Clean -match $Include) } | ForEach-Object {
        $dest = Join-Path $cleanRoot ('SSA{0}\{1}\{2}' -f $_.Fase,$_.Ano,$_.Clean)
        if (-not (Test-Pdf $dest)) {
            $list.Add([pscustomobject]@{ Url=$_.Url; Dest=$dest; Part=($dest+'.part'); Name=$_.Clean })
        }
    }
    return $list
}

$sw = [Diagnostics.Stopwatch]::StartNew()
$done = 0; $still = 0
while ($true) {
    $missing = Get-Missing
    if ($missing.Count -eq 0) { break }
    if ($sw.Elapsed.TotalSeconds -ge $Budget) { $still = $missing.Count; break }
    $wave = $missing | Select-Object -First $Conc
    $procs = @()
    foreach ($m in $wave) {
        New-Item -ItemType Directory -Path (Split-Path $m.Dest) -Force | Out-Null
        $a = @('--http1.1','--location','--fail','--silent','--show-error',
               '--connect-timeout','20','--max-time',"$PerFile",'--continue-at','-',
               '--user-agent','Mozilla/5.0','--output',$m.Part,$m.Url)
        $p = Start-Process -FilePath 'curl.exe' -ArgumentList $a -NoNewWindow -PassThru
        $procs += [pscustomobject]@{ P=$p; M=$m }
    }
    $ids = $procs.P.Id
    try { Wait-Process -Id $ids -Timeout ($PerFile+30) -ErrorAction SilentlyContinue } catch {}
    foreach ($x in $procs) {
        if (-not $x.P.HasExited) { try { $x.P.Kill() } catch {} }
        if (Test-Pdf $x.M.Part) {
            Move-Item -LiteralPath $x.M.Part -Destination $x.M.Dest -Force
            $done++
            Write-Host ("OK   {0}" -f $x.M.Name)
        } else {
            $sz = if (Test-Path $x.M.Part) { (Get-Item $x.M.Part).Length } else { 0 }
            Write-Host ("...  {0}  (parcial {1} bytes, resume depois)" -f $x.M.Name,$sz)
        }
    }
}
$rem = (Get-Missing).Count
Write-Host ("=== janela: baixados={0}  faltam={1}  elapsed={2}s ===" -f $done,$rem,[int]$sw.Elapsed.TotalSeconds)
