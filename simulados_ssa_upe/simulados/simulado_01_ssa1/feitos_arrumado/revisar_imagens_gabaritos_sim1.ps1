param(
    [string]$SourceDocx = "C:\davi_sousa_o_mestre\guia_do_pas\simulados_ssa_upe\simulados\simulado_01_ssa1\feitos_arrumado\ssa1_v1_a_corrigir.docx",
    [string]$OutputDocx = "C:\davi_sousa_o_mestre\guia_do_pas\simulados_ssa_upe\simulados\simulado_01_ssa1\feitos_arrumado\ssa1_v1_a_corrigir_REVISADO_GABARITOS_IMAGENS.docx",
    [string]$ImageDir = "C:\davi_sousa_o_mestre\guia_do_pas\simulados_ssa_upe\simulados\simulado_01_ssa1\imagens_substitutas_wikimedia"
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $SourceDocx)) {
    throw "Arquivo de origem não encontrado: $SourceDocx"
}
if (Test-Path -LiteralPath $OutputDocx) {
    throw "O arquivo de saída já existe: $OutputDocx"
}
if (-not (Test-Path -LiteralPath $ImageDir)) {
    throw "Pasta de imagens não encontrada: $ImageDir"
}

$sourceResolved = (Resolve-Path -LiteralPath $SourceDocx).Path
$sourceDir = Split-Path -Parent $sourceResolved
$outputFull = [System.IO.Path]::GetFullPath($OutputDocx)
if (-not $outputFull.StartsWith($sourceDir, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "A saída precisa permanecer na pasta do caderno."
}

Copy-Item -LiteralPath $sourceResolved -Destination $outputFull

$word = $null
$doc = $null

function Get-CleanParagraphText {
    param($Paragraph)
    return $Paragraph.Range.Text.Trim([char]13, [char]7, " ", "`t")
}

function Get-QuestionRange {
    param($Document, [int]$Number)

    $start = $null
    $end = $Document.Content.End
    for ($i = 1; $i -le $Document.Paragraphs.Count; $i++) {
        $text = Get-CleanParagraphText $Document.Paragraphs.Item($i)
        # Ignora espaços invisíveis (NBSP, largura zero, BOM) que impedem a comparação exata.
        $text = ($text -replace '[\u00A0\u200B\u200C\u200D\uFEFF]', '').Trim()
        if ($null -eq $start -and $text -eq "$Number.") {
            $start = $Document.Paragraphs.Item($i).Range.Start
            continue
        }
        if ($null -ne $start -and $text -match '^\d{1,3}\.$') {
            $end = $Document.Paragraphs.Item($i).Range.Start
            break
        }
    }
    if ($null -eq $start) {
        # Mostra o que existe no lugar, para distinguir cabeçalho ausente de cabeçalho fundido.
        $vizinhos = @()
        for ($i = 1; $i -le $Document.Paragraphs.Count; $i++) {
            $t = Get-CleanParagraphText $Document.Paragraphs.Item($i)
            if ($t -match "^\s*$Number\b") {
                $vizinhos += ("  par {0}: {1}" -f $i, $t.Substring(0, [Math]::Min(90, $t.Length)))
            }
        }
        throw ("Cabeçalho da questão $Number não encontrado.`n" + ($vizinhos -join "`n"))
    }
    return $Document.Range($start, $end)
}

function Replace-ParagraphContaining {
    param($QuestionRange, [string]$Token, [string]$NewText)

    foreach ($paragraph in $QuestionRange.Paragraphs) {
        $text = Get-CleanParagraphText $paragraph
        if ($text.Contains($Token)) {
            $range = $paragraph.Range.Duplicate
            $range.End = $range.End - 1
            $range.Text = $NewText
            return
        }
    }
    throw "Trecho-fonte não encontrado: $Token"
}

function Replace-AllLiteral {
    param($Document, [string]$FindText, [string]$ReplaceText)

    $range = $Document.Content.Duplicate
    $find = $range.Find
    $find.ClearFormatting()
    $find.Replacement.ClearFormatting()
    [void]$find.Execute(
        $FindText,
        $false,
        $false,
        $false,
        $false,
        $false,
        $true,
        1,
        $false,
        $ReplaceText,
        2
    )
}

function Normalize-BareCorrectMarkers {
    param($Document)

    # O trecho consumido usa só espaços/tabs: \s* engoliria a marca de parágrafo (\r) ou a quebra
    # de linha manual (\v) e fundiria parágrafos/alternativas. Já o lookahead, por ser de largura
    # zero, pode atravessar o \v que separa as alternativas na mesma linha.
    $pattern = [regex]'(?i)[ \t]*(?:[-–][ \t]*)?c(?=[ \t\v]*(?:[a-e][ \t]*\)|\r|$))'
    # Percorre por índice: o enumerador do Word pula parágrafos quando o texto é alterado
    # durante a iteração. A substituição não cria nem remove parágrafos, então o índice é estável.
    for ($p = 1; $p -le $Document.Paragraphs.Count; $p++) {
        $paragraph = $Document.Paragraphs.Item($p)
        $text = $paragraph.Range.Text
        # A classe inclui espaços de largura zero, que não são \s e escondiam alternativas como "​a) 5  C".
        if ($text -notmatch '(?i)(?:^|[\s\u00A0\u200B\u200C\u200D\uFEFF])[a-e][ \t]*\)') {
            continue
        }
        $matches = @($pattern.Matches($text))
        for ($i = $matches.Count - 1; $i -ge 0; $i--) {
            $match = $matches[$i]
            $replacement = $Document.Range(
                $paragraph.Range.Start + $match.Index,
                $paragraph.Range.Start + $match.Index + $match.Length
            )
            $replacement.Text = " (C)"
        }
    }
}

function Remove-CorrectMarkers {
    param($QuestionRange)

    $find = $QuestionRange.Find
    $find.ClearFormatting()
    $find.Replacement.ClearFormatting()
    # Wrap = 0 (wdFindStop): com wdFindContinue a busca sai do intervalo da questão
    # e apaga os marcadores do caderno inteiro.
    [void]$find.Execute(
        "(C)",
        $false,
        $false,
        $false,
        $false,
        $false,
        $true,
        0,
        $false,
        "",
        2
    )
}

function Fit-InlineShape {
    param($Shape, [double]$MaxWidth, [double]$MaxHeight)

    $Shape.LockAspectRatio = -1
    if ($Shape.Width -gt $MaxWidth) {
        $Shape.Width = $MaxWidth
    }
    if ($Shape.Height -gt $MaxHeight) {
        $Shape.Height = $MaxHeight
    }
}

function Replace-QuestionImages {
    param(
        $Document,
        [int]$Question,
        [string[]]$Files,
        [string]$Credit,
        [double]$SingleMaxWidth = 360,
        [double]$SingleMaxHeight = 230
    )

    $questionRange = Get-QuestionRange $Document $Question
    if ($questionRange.InlineShapes.Count -lt 1) {
        throw "Nenhuma imagem em linha encontrada na questão $Question."
    }

    $anchorParagraph = $questionRange.InlineShapes.Item(1).Range.Paragraphs.Item(1)
    $anchorStart = $anchorParagraph.Range.Start

    while ($questionRange.InlineShapes.Count -gt 0) {
        $questionRange.InlineShapes.Item(1).Delete()
    }

    $insertRange = $Document.Range($anchorStart, $anchorStart)
    $inserted = @()
    foreach ($file in $Files) {
        $full = Join-Path $ImageDir $file
        if (-not (Test-Path -LiteralPath $full)) {
            throw "Imagem não encontrada: $full"
        }
        if ($inserted.Count -gt 0) {
            $insertRange = $Document.Range($inserted[-1].Range.End, $inserted[-1].Range.End)
            $insertRange.Text = "  "
            $insertRange.Collapse(0)
        }
        $shape = $Document.InlineShapes.AddPicture($full, $false, $true, $insertRange)
        if ($Files.Count -gt 1) {
            Fit-InlineShape $shape 225 165
        } else {
            Fit-InlineShape $shape $SingleMaxWidth $SingleMaxHeight
        }
        $inserted += $shape
    }

    $sourcePos = $anchorParagraph.Range.End
    $sourceRange = $Document.Range($sourcePos, $sourcePos)
    $sourceRange.Text = "$Credit`r"

    return [pscustomobject]@{
        Question = $Question
        Removed = "ok"
        Inserted = $inserted.Count
    }
}

function Get-CommentCandidateTexts {
    param($Document)

    $items = New-Object System.Collections.Generic.List[string]
    foreach ($paragraph in $Document.Paragraphs) {
        $text = Get-CleanParagraphText $paragraph
        if ($text -match '(?i)^(trocar|ver\b|texto adaptado$|colocar|arranjar|arrumar|certa\b|achar\b|wikimedia\b)') {
            $items.Add($text)
        }
    }
    return ,$items.ToArray()
}

try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($outputFull, $false, $false)

    $nativeCommentsBefore = $doc.Comments.Count
    $commentCandidatesBefore = @(Get-CommentCandidateTexts $doc)

    # Corrige a numeração ausente da questão 20 de Inglês, sem tocar nos comentários.
    $englishPrompt = $null
    foreach ($paragraph in $doc.Paragraphs) {
        if ((Get-CleanParagraphText $paragraph).StartsWith("Acerca do Text 1")) {
            $englishPrompt = $paragraph
            break
        }
    }
    if ($null -ne $englishPrompt) {
        $before = $doc.Range($englishPrompt.Range.Start, $englishPrompt.Range.Start)
        $before.Text = "20.`r"
    }

    # Padronização dos marcadores antigos.
    foreach ($old in @(
        "(Gabarito)",
        "(GABARITO)",
        "(gabarito)",
        "(Correta)",
        "(CORRETA)",
        "(Correto)",
        "(CORRETO)",
        "- GABARITO",
        "– GABARITO"
    )) {
        Replace-AllLiteral $doc $old "(C)"
    }
    Normalize-BareCorrectMarkers $doc

    # Questões sem resposta única válida.
    Remove-CorrectMarkers (Get-QuestionRange $doc 51)
    Remove-CorrectMarkers (Get-QuestionRange $doc 69)
    Remove-CorrectMarkers (Get-QuestionRange $doc 74)

    # Separa fontes textuais das fontes das imagens.
    Replace-ParagraphContaining (Get-QuestionRange $doc 16) "Texto adaptado de AMERICAN COLLEGE" `
        "Texto adaptado de AMERICAN COLLEGE OF SPORTS MEDICINE. Resistance Training Prescription for Muscle Function, Hypertrophy, and Physical Performance in Healthy Adults, 2026; JEROMIN; MARTIN. Effects of fitspiration content on body image, 2022. Acesso em: 23 jul. 2026."
    Replace-ParagraphContaining (Get-QuestionRange $doc 18) "Texto adaptado de TANG et al." `
        "Texto adaptado de TANG et al. What is esports? A systematic scoping review and concept analysis of esports. Heliyon, 2023. Acesso em: 22 jul. 2026."
    Replace-ParagraphContaining (Get-QuestionRange $doc 19) "Contemporary physical activities" `
        "Texto adaptado de TAINIO, Matti. Contemporary physical activities: the aesthetic justification. Sport in Society, v. 22, n. 5, p. 846–860, 2019. Disponível em: https://doi.org/10.1080/17430437.2018.1430483. Acesso em: 28 jul. 2026."
    Replace-ParagraphContaining (Get-QuestionRange $doc 38) "commons.wikimedia.org/wiki/File:Varangian_routes" ""
    Replace-ParagraphContaining (Get-QuestionRange $doc 39) "commons.wikimedia.org/wiki/File:Valjean_e_Javert" ""
    Replace-ParagraphContaining (Get-QuestionRange $doc 42) "commons.wikimedia.org/wiki/File:Serra_Negra" ""
    Replace-ParagraphContaining (Get-QuestionRange $doc 78) "Texto adaptado de OPENSTAX" `
        "Texto adaptado de WANG, Y.; ZHAO, S. Vascular Biology of the Placenta. NCBI Bookshelf, 2010. Disponível em: https://www.ncbi.nlm.nih.gov/books/NBK53254/. Acesso em: 28 jul. 2026."
    Replace-ParagraphContaining (Get-QuestionRange $doc 84) "Texto adaptado de OPENSTAX" `
        "Texto adaptado de AHMAD, M.; WOLBERG, A.; KAHWAJI, C. I. Biochemistry, Electron Transport Chain. StatPearls/NCBI Bookshelf, 2023. Disponível em: https://www.ncbi.nlm.nih.gov/books/NBK526105/. Acesso em: 28 jul. 2026."

    $imageResults = @()
    $imageResults += Replace-QuestionImages $doc 16 @(
        "Q16_calistenia_DVIDS.jpg",
        "Q16_treinamento_pesos_DVIDS.jpg"
    ) "Fontes das imagens: Ryan Lucas/U.S. Army, DVIDS, Pull-ups, domínio público; Brynn Bouchard/U.S. Marine Corps, DVIDS, U.S. Marine Corps Body Bearer Weight Training, domínio público. Disponível em: https://www.dvidshub.net/image/6142095/pull-ups; https://www.dvidshub.net/image/9289989/us-marine-corps-body-bearer-weight-training. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 18 @(
        "Q18_esports_DVIDS.jpg"
    ) "Fonte da imagem: Samantha White/U.S. Air Force, DVIDS, Yokota gamers gather for first esports event of the year, domínio público. Disponível em: https://www.dvidshub.net/image/8218571/yokota-gamers-gather-first-esports-event-year. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 19 @(
        "Q19_skate_CC0.jpg",
        "Q19_ginastica_ritmica_CBG_acao.jpeg"
    ) "Fontes das imagens: Good Free Photos, Skateboarder doing tricks, CC0; Confederação Brasileira de Ginástica, Bárbara Domingos alcança outra façanha inédita e se classifica para Paris-2024. Disponível em: https://www.goodfreephotos.com/people/skateboarder-doing-tricks.jpg.php; https://cbginastica.com.br/noticia/1967/ginastas_da_selecao_de_ginastica_artistica_feminina_fazem_escala_em_paris_antes_do_mundial. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 38 @(
        "Q38_rotas_vikings_museu.jpg"
    ) "Fonte da imagem: Viking Ship Museum. The Viking Age Geography. Disponível em: https://www.vikingeskibsmuseet.dk/en/professions/education/the-viking-age-geography. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 39 @(
        "Q39_les_miserables_paris_musees.jpg"
    ) "Fonte da imagem: NEUVILLE, Alphonse de; OUTHWAITE, Jean Jacques. Jean Valjean et Marius dans l'égout, c. 1866. Paris Musées, CC0. Disponível em: https://www.parismuseescollections.paris.fr/en/node/811880. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 42 @(
        "Q42_mirante_carambola_UNICAMP.png"
    ) "Fonte da imagem: DIAZ, C. C. F. et al. Diagnóstico ambiental do Parque Ecológico da Serra Negra, Bezerros-PE. Figura 8 — Mirante da Carambola. DOI: 10.20396/sbgfa.v1i2017.2032. Acesso em: 28 jul. 2026."
    $imageResults += Replace-QuestionImages $doc 78 @(
        "Q78_circulacao_placentaria_NCBI.jpg"
    ) "Fonte da imagem: WANG, Y.; ZHAO, S. Vascular Biology of the Placenta. Figura 2.2. NCBI Bookshelf, 2010. Disponível em: https://www.ncbi.nlm.nih.gov/books/NBK53254/. Acesso em: 28 jul. 2026." 330 245
    $imageResults += Replace-QuestionImages $doc 84 @(
        "Q84_mitocondrias_musculo_NCBI.jpg"
    ) "Fonte da imagem: CHOMENTOWSKI, P. et al. Skeletal Muscle Mitochondria in Insulin Resistance. Figura 1. PMCID: PMC3048328. Disponível em: https://pmc.ncbi.nlm.nih.gov/articles/PMC3048328/. Acesso em: 28 jul. 2026." 300 230

    $nativeCommentsAfter = $doc.Comments.Count
    $commentCandidatesAfter = @(Get-CommentCandidateTexts $doc)
    if ($nativeCommentsBefore -ne $nativeCommentsAfter) {
        throw "A contagem de comentários nativos do Word mudou: $nativeCommentsBefore -> $nativeCommentsAfter"
    }
    if (($commentCandidatesBefore -join "`n") -ne ($commentCandidatesAfter -join "`n")) {
        throw "Um ou mais comentários em linha foram alterados."
    }

    $contentText = $doc.Content.Text
    $markerCount = ([regex]::Matches($contentText, '\(C\)')).Count
    $commonsLinks = ([regex]::Matches($contentText, 'commons\.wikimedia\.org', 'IgnoreCase')).Count
    $openStaxCount = ([regex]::Matches($contentText, 'OPENSTAX', 'IgnoreCase')).Count

    $doc.Save()
    $doc.Close()
    $word.Quit()
    $doc = $null
    $word = $null

    [pscustomobject]@{
        Output = $outputFull
        CorrectMarkers = $markerCount
        WikimediaSourceLinks = $commonsLinks
        OpenStaxMentions = $openStaxCount
        NativeWordComments = $nativeCommentsAfter
        InlineCommentCandidates = $commentCandidatesAfter.Count
        ImagesInserted = ($imageResults | Measure-Object -Property Inserted -Sum).Sum
    } | Format-List
}
catch {
    if ($null -ne $doc) {
        try { $doc.Close($false) } catch {}
    }
    if ($null -ne $word) {
        try { $word.Quit() } catch {}
    }
    throw
}
finally {
    if ($null -ne $doc) {
        [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc)
    }
    if ($null -ne $word) {
        [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
    }
    [gc]::Collect()
    [gc]::WaitForPendingFinalizers()
}
