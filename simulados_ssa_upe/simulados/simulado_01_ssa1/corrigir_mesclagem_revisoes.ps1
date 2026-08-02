param(
    [string]$Pasta = (Join-Path $PSScriptRoot 'feitos_arrumado'),
    [string]$OriginalRecuperado = 'C:\tmp\ssa1_original_recovered\simulados_ssa_upe\simulados\simulado_01_ssa1\feitos_arrumado\simulado_01_ssa1_ORGANIZADO.docx'
)

$ErrorActionPreference = 'Stop'

$fonteRevisoes = Join-Path $Pasta 'simulado_01_ssa1_ORGANIZADO_COM_REVISOES.docx'
$saida = Join-Path $Pasta 'simulado_01_ssa1_ORGANIZADO_COM_REVISOES_CORRIGIDAS.docx'
$itensLogicos = @(8, 16, 18, 19, 30, 31, 33, 37, 38, 39, 40, 41, 43, 44, 45, 54, 60, 72, 78, 83, 84, 87)

foreach ($arquivo in @($fonteRevisoes, $OriginalRecuperado)) {
    if (-not (Test-Path -LiteralPath $arquivo -PathType Leaf)) {
        throw "Arquivo não encontrado: $arquivo"
    }
}

function Get-ParagraphText {
    param($Paragraph)
    return (($Paragraph.Range.Text -replace "[`r`a]", '').Trim())
}

function Get-QuestionLimits {
    param($Document)

    $limites = @{}
    for ($i = 1; $i -le $Document.Paragraphs.Count; $i++) {
        $paragrafo = $Document.Paragraphs.Item($i)
        $texto = Get-ParagraphText $paragrafo
        if ($texto -match '^(\d+)\.$') {
            $numero = [int]$Matches[1]
            $limites[$numero] = [pscustomobject]@{
                Inicio = $paragrafo.Range.Start
                Fim = $paragrafo.Range.End
            }
        }
    }
    foreach ($numero in 1..94) {
        if (-not $limites.ContainsKey($numero)) {
            throw "Questão física $numero não localizada."
        }
    }
    return $limites
}

[System.IO.File]::Copy($OriginalRecuperado, $saida, $true)

$word = $null
$origem = $null
$destino = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.Options.CheckSpellingAsYouType = $false
    $word.Options.CheckGrammarAsYouType = $false

    $origem = $word.Documents.Open($fonteRevisoes, $false, $true, $false)
    $destino = $word.Documents.Open($saida, $false, $false, $false)

    $limitesOrigem = Get-QuestionLimits $origem
    $limitesDestino = Get-QuestionLimits $destino

    $mapeamento = foreach ($item in $itensLogicos) {
        [pscustomobject]@{
            ItemLogico = $item
            PosicaoFonte = $item
            PosicaoDestino = if ($item -le 23) { $item } else { $item + 4 }
        }
    }

    foreach ($mapa in ($mapeamento | Sort-Object PosicaoDestino -Descending)) {
        $inicioFonte = $limitesOrigem[$mapa.PosicaoFonte].Fim
        $fimFonte = $limitesOrigem[$mapa.PosicaoFonte + 1].Inicio
        $blocoFonte = $origem.Range($inicioFonte, $fimFonte)

        $inicioDestino = $limitesDestino[$mapa.PosicaoDestino].Fim
        $fimDestino = $limitesDestino[$mapa.PosicaoDestino + 1].Inicio
        $blocoDestino = $destino.Range($inicioDestino, $fimDestino)
        $blocoDestino.FormattedText = $blocoFonte.FormattedText
    }

    $destino.Save()
    Write-Output "SAIDA=$saida"
    Write-Output "ITENS_LOGICOS_SUBSTITUIDOS=$($itensLogicos.Count)"
    Write-Output "MAPEAMENTO=$((($mapeamento | ForEach-Object { ""$($_.ItemLogico)->$($_.PosicaoDestino)"" }) -join ','))"
}
finally {
    if ($null -ne $origem) {
        $origem.Close(0)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($origem)
    }
    if ($null -ne $destino) {
        $destino.Close(0)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($destino)
    }
    if ($null -ne $word) {
        $word.Quit()
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word)
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
