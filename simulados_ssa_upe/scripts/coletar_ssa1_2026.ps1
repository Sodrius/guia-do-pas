$ErrorActionPreference = 'Stop'

$projectRoot = Split-Path -Parent $PSScriptRoot
$destination = Join-Path $projectRoot 'corpus/raw/ssa_upe/ssa1/processo_2026'
$manifestPath = Join-Path $projectRoot 'research/fontes.csv'
$accessDate = '2026-07-20'
$baseUrl = 'https://processodeingresso.upe.pe.gov.br/processo2026/arquivos/ssa1_2026/'

$documents = @(
    [pscustomobject]@{ Id='upe_ssa1_p2026_manual'; Day=''; Type='manual'; Title='Manual do Candidato SSA 1/2028'; File='202506160949_-_SSA_1_REVISADO_-_16-06-2025_REVISADO_-_FINAL_COM_AJUSTE.pdf'; Pages='40' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_prova_d1'; Day='1'; Type='caderno_prova'; Title='Caderno de Provas SSA 1 - 1º Dia'; File='202512071528_-_CADERNO_DE_PROVAS_-_SSA_1_-_1_DIA.pdf'; Pages='' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_prova_d2'; Day='2'; Type='caderno_prova'; Title='Caderno de Provas SSA 1 - 2º Dia'; File='202512141523_-_CADERNO_DE_PROVAS_-_SSA_1_-_2_DIA.pdf'; Pages='' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_gab_pre_d1'; Day='1'; Type='gabarito_preliminar'; Title='Gabarito Preliminar SSA 1 - 1º Dia'; File='202512141810_-_GABARITO_PRELIMINAR-SSA_1_1_DIA_-_2026.pdf'; Pages='1' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_gab_pre_d2'; Day='2'; Type='gabarito_preliminar'; Title='Gabarito Preliminar SSA 1 - 2º Dia'; File='202512141811_-_GABARITO_PRELIMINAR-SSA1_2_DIA_-_2026.pdf'; Pages='1' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_gab_def_d1'; Day='1'; Type='gabarito_definitivo'; Title='Gabarito Definitivo SSA 1 - 1º Dia'; File='202601051300_-_GABARITO_DEFINITIVO_-_SSA_1_1_DIA-2026.pdf'; Pages='1' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_recursos_d1'; Day='1'; Type='respostas_recursos'; Title='Respostas aos Recursos SSA 1 - 1º Dia'; File='202601051301_-_SSA_1_-_1_DIA_-_RESPOSTAS_AOS_RECURSOS.pdf'; Pages='29' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_recursos_d2'; Day='2'; Type='respostas_recursos'; Title='Respostas aos Recursos SSA 1 - 2º Dia'; File='202601051302_-_SSA_1_-_2_DIA_RESPOSTAS_AOS_RECURSOS.pdf'; Pages='31' },
    [pscustomobject]@{ Id='upe_ssa1_p2026_gab_def_d2'; Day='2'; Type='gabarito_definitivo'; Title='Gabarito Definitivo SSA 1 - 2º Dia'; File='202601051303_-_GABARITO_DEFINITIVO-SSA1_2_DIA-2026.pdf'; Pages='1' }
)

New-Item -ItemType Directory -Path $destination -Force | Out-Null
$existingRows = @{}
if (Test-Path -LiteralPath $manifestPath) {
    Import-Csv -LiteralPath $manifestPath | ForEach-Object { $existingRows[$_.id] = $_ }
}

$rows = @()
foreach ($document in $documents) {
    $url = $baseUrl + $document.File
    $localPath = Join-Path $destination $document.File
    $status = 'baixado'
    try {
        $needsDownload = -not (Test-Path -LiteralPath $localPath)
        if (-not $needsDownload) {
            $stream = [System.IO.File]::OpenRead($localPath)
            try {
                $header = New-Object byte[] 4
                [void]$stream.Read($header, 0, 4)
                $tailLength = [Math]::Min(1024, $stream.Length)
                [void]$stream.Seek(-$tailLength, [System.IO.SeekOrigin]::End)
                $tail = New-Object byte[] $tailLength
                [void]$stream.Read($tail, 0, $tailLength)
                $hasEof = [System.Text.Encoding]::ASCII.GetString($tail).Contains('%%EOF')
                $needsDownload = ([System.Text.Encoding]::ASCII.GetString($header) -ne '%PDF') -or ($stream.Length -lt 1024) -or (-not $hasEof)
            }
            finally { $stream.Dispose() }
        }
        if ($needsDownload) {
            $temporaryPath = $localPath + '.part'
            & curl.exe --http1.1 --location --fail --silent --show-error --retry 2 --retry-all-errors --connect-timeout 10 --max-time 240 --user-agent 'Mozilla/5.0' --continue-at - --output $temporaryPath $url
            if ($LASTEXITCODE -ne 0) { throw "curl encerrou com código $LASTEXITCODE" }
            $stream = [System.IO.File]::OpenRead($temporaryPath)
            try {
                $header = New-Object byte[] 4
                [void]$stream.Read($header, 0, 4)
                $tailLength = [Math]::Min(1024, $stream.Length)
                [void]$stream.Seek(-$tailLength, [System.IO.SeekOrigin]::End)
                $tail = New-Object byte[] $tailLength
                [void]$stream.Read($tail, 0, $tailLength)
                $hasEof = [System.Text.Encoding]::ASCII.GetString($tail).Contains('%%EOF')
                if ([System.Text.Encoding]::ASCII.GetString($header) -ne '%PDF' -or $stream.Length -lt 1024 -or -not $hasEof) {
                    throw 'O arquivo recebido não é um PDF válido ou está vazio.'
                }
            }
            finally { $stream.Dispose() }
            Move-Item -LiteralPath $temporaryPath -Destination $localPath -Force
        }
        $hash = (Get-FileHash -LiteralPath $localPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    catch {
        $status = 'erro'
        $hash = ''
        Write-Warning "Falha em $url`: $($_.Exception.Message)"
    }

    $relativePath = 'corpus/raw/ssa_upe/ssa1/processo_2026/' + $document.File
    $existingRows[$document.Id] = [pscustomobject][ordered]@{
            id=$document.Id; instituicao='Universidade de Pernambuco'; processo='SSA/UPE'; fase='SSA1'
            ano_processo='2026'; ano_aplicacao='2025'; ano_ingresso='2028'; trienio='2025/2027'
            dia=$document.Day; tipo_documento=$document.Type; titulo_oficial=$document.Title
            url_original=$url; data_acesso=$accessDate; arquivo_local=$relativePath; formato='pdf'
            paginas=$document.Pages; sha256=$hash; status_download=$status
            tem_gabarito=if ($document.Type -like 'gabarito*') {'sim'} else {'nao_se_aplica'}
            tem_gabarito_definitivo=if ($document.Type -eq 'gabarito_definitivo') {'sim'} else {'nao_se_aplica'}
            tem_errata='nao_verificado'; tem_respostas_recursos=if ($document.Type -eq 'respostas_recursos') {'sim'} else {'nao_se_aplica'}
            confiabilidade='oficial'; observacoes='Página oficial do Processo de Ingresso UPE 2026.'
    }
}

$existingRows.Values | Sort-Object id | Export-Csv -LiteralPath $manifestPath -NoTypeInformation -Encoding UTF8

$documents | ForEach-Object {
    $path = Join-Path $destination $_.File
    [pscustomobject]@{
        id = $_.Id
        status = if ($existingRows[$_.Id].status_download -eq 'baixado') {'validado'} elseif (Test-Path -LiteralPath ($path + '.part')) {'parcial'} else {'ausente'}
        bytes = if (Test-Path -LiteralPath $path) {(Get-Item -LiteralPath $path).Length} else {0}
    }
} | Format-Table -AutoSize
