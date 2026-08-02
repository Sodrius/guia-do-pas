#!/usr/bin/env python3
"""Mede recursos (Imagem?, 2 ou + textos) e palavras por item do SSA3 2025/2026.

Reaproveita as âncoras de scripts/segmentar_ssa3.py (mesmas fronteiras usadas
para recortar a imagem) para extrair o texto de cada item e produzir os DOIS
números que a planilha usa (decisão do coordenador, 2026-08-02):

- `palavras_total`: **todas** as palavras do item do espelho, INCLUINDO a
  referência bibliográfica. É a coluna F da aba SSA3.
- `media_palavras_alternativa`: média de palavras das cinco alternativas. É a
  coluna G.

Os dois são medidos sempre no item do espelho correspondente.

Saída: corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv (uma linha por
(ano, dia, rótulo) — rótulos "18i"/"18e" saem separados, para as linhas
próprias de Espanhol).

DUAS FONTES DE TEXTO. O 2025 Dia 1 é a única prova sem camada de texto (as 32
páginas são imagem; a camada traz de 0 a 262 palavras de resíduo, contra 300 a
700 de uma página normal). Para ela o texto vem de OCR. O easyocr que
`segmentar_ssa3` usa para achar as âncoras serve para localizar o número do
item, mas **não lê os marcadores `a)`–`e)`** (achava 1 de 15 numa página de
teste, mesmo subindo zoom, mexendo em `width_ths` ou recortando a margem), e
sem eles não há como separar as alternativas. O RapidOCR lê os 15 de 15 na
mesma página, então a MEDIÇÃO usa um cache próprio de RapidOCR
(`diagnosticos/rapid_dia{N}/`). As âncoras continuam vindo do easyocr de
`segmentar_ssa3`, de propósito: mudar o motor de âncora moveria as fronteiras
dos recortes já validados e do `metadados_itens.csv`.

Quando as cinco alternativas não são localizadas, `media_palavras_alternativa`
sai VAZIA. A versão antiga tinha um fallback que dividia por 5 tudo que vinha
depois do primeiro `a)` — como esse `a)` costuma estar dentro do texto
motivador, ele produzia absurdos (83,8 e 108,0 palavras por alternativa) que
foram parar na planilha. Preferir célula vazia a número inventado.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import segmentar_ssa3 as seg  # noqa: E402

ROOT = seg.ROOT

# Prova sem camada de texto: a medição lê do cache de RapidOCR, não do PDF.
ESCANEADAS = {("2025", 1)}
RAPID_ZOOM = 2.5          # onde o RapidOCR leu 15/15 marcadores na página de teste
RAPID_CONF_MIN = 0.30

_RAPID_ENGINE = None


# Fronteira real entre o item 17 e o bloco de Língua Estrangeira. O bloco de LE
# não tem número próprio, então nenhuma âncora o separa do item 17 e a medição
# saía com o item inteiro + o bloco (1153 palavras em 2025, 962 em 2026). Esta
# frase de instrução abre o bloco nos dois anos e é o corte correto. O `[^\s]{1,4}`
# no lugar de `õ` absorve o que o OCR faz com o acento na página escaneada.
LE_INSTRUCAO_RE = re.compile(r"As\s+quest[^\s]{1,4}es\s+de\s+18\s+a\s+23", re.I)


def page_text_words(page: fitz.Page, top: float, bottom: float) -> list[str]:
    words = []
    for w in page.get_text("words"):
        if top - 2 <= w[1] <= bottom + 2:
            words.append(w[4])
    return words


def page_text_lines(page: fitz.Page, top: float, bottom: float) -> list[str]:
    """Linhas da camada de texto, na ordem em que aparecem na página.

    A separação das alternativas trabalha por LINHA, não sobre o texto colado:
    o marcador `a)` de uma alternativa está sempre no começo da sua linha,
    enquanto um `a)` solto no meio de um período é quase sempre outra coisa.
    Concatenar tudo antes de procurar apagava justamente essa diferença.
    """
    agrupadas: dict[tuple[int, int], list] = {}
    for w in page.get_text("words"):
        if not (top - 2 <= w[1] <= bottom + 2):
            continue
        agrupadas.setdefault((w[5], w[6]), []).append(w)
    linhas = []
    for chave, palavras in agrupadas.items():
        palavras.sort(key=lambda w: w[0])
        y = min(w[1] for w in palavras)
        linhas.append((y, min(w[0] for w in palavras),
                       " ".join(w[4] for w in palavras)))
    linhas.sort(key=lambda t: (round(t[0], 1), t[1]))
    return [t[2] for t in linhas]


def ocr_words(year: str, day: int, page_index: int, top: float, bottom: float) -> list[str]:
    cache = seg.ocr_cache_path(year, day, page_index)
    if not cache.exists():
        return []
    words: list[str] = []
    with cache.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            y = float(row["y0_pt"])
            conf = float(row["confianca"])
            if conf < 0.25:
                continue
            if top - 2 <= y <= bottom + 2:
                words.extend(str(row["texto"]).split())
    return words


def rapid_cache_path(year: str, day: int, page_index: int) -> Path:
    folder = ROOT / (
        f"corpus/processed/ssa_upe/ssa3/processo_{year}/diagnosticos/rapid_dia{day}"
    )
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"pagina_{page_index + 1:02d}.csv"


def rapid_engine():
    global _RAPID_ENGINE
    if _RAPID_ENGINE is None:
        from rapidocr_onnxruntime import RapidOCR

        _RAPID_ENGINE = RapidOCR()
    return _RAPID_ENGINE


def rapid_rows(page: fitz.Page, year: str, day: int, page_index: int) -> list[dict]:
    """Linhas de RapidOCR da página, com cache em disco (uma vez por página)."""
    import numpy as np

    cache = rapid_cache_path(year, day, page_index)
    if cache.exists():
        with cache.open(encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))

    pix = page.get_pixmap(matrix=fitz.Matrix(RAPID_ZOOM, RAPID_ZOOM), alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    resultado, _ = rapid_engine()(img)
    linhas = []
    for box, texto, conf in (resultado or []):
        linhas.append({
            "pagina_pdf": page_index + 1,
            "y0_pt": round(min(p[1] for p in box) / RAPID_ZOOM, 3),
            "x0_pt": round(min(p[0] for p in box) / RAPID_ZOOM, 3),
            "confianca": round(float(conf), 6),
            "texto": str(texto).strip(),
        })
    linhas.sort(key=lambda r: (r["y0_pt"], r["x0_pt"]))
    with cache.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=["pagina_pdf", "y0_pt", "x0_pt", "confianca", "texto"])
        writer.writeheader()
        writer.writerows(linhas)
    print(f"  RapidOCR {year} dia{day} pagina {page_index + 1}: "
          f"{len(linhas)} linhas", flush=True)
    return linhas


def rapid_words(page: fitz.Page, year: str, day: int, page_index: int,
                top: float, bottom: float) -> list[str]:
    palavras: list[str] = []
    for row in rapid_rows(page, year, day, page_index):
        if float(row["confianca"]) < RAPID_CONF_MIN:
            continue
        if top - 2 <= float(row["y0_pt"]) <= bottom + 2:
            palavras.extend(str(row["texto"]).split())
    return palavras


def rapid_lines(page: fitz.Page, year: str, day: int, page_index: int,
                top: float, bottom: float) -> list[str]:
    linhas = []
    for row in rapid_rows(page, year, day, page_index):
        if float(row["confianca"]) < RAPID_CONF_MIN:
            continue
        if top - 2 <= float(row["y0_pt"]) <= bottom + 2:
            linhas.append((float(row["y0_pt"]), float(row["x0_pt"]),
                           str(row["texto"])))
    linhas.sort(key=lambda t: (round(t[0], 1), t[1]))
    return [t[2] for t in linhas]


def region_lines(doc: fitz.Document, year: str, day: int,
                 start: tuple[int, float], end: tuple[int, float]) -> list[str]:
    start_page, start_y = start
    end_page, end_y = end
    parts: list[str] = []
    for page_index in range(start_page, end_page + 1):
        content_top, content_bottom = seg.content_bounds_pt(doc[page_index])
        top = start_y if page_index == start_page else content_top
        bottom = end_y if page_index == end_page else content_bottom
        top = max(0.0, top)
        bottom = min(doc[page_index].rect.height, bottom)
        if bottom - top < 4:
            top = start_y if page_index == start_page else seg.HEADER_FLOOR_PT
            bottom = end_y if page_index == end_page else (doc[page_index].rect.height - 30)
            top = max(0.0, top)
            bottom = min(doc[page_index].rect.height, bottom)
            if bottom - top < 4:
                continue
        page = doc[page_index]
        # Prova escaneada lê do RapidOCR; prova com camada de texto lê do PDF.
        # Não dá para escolher "a que tem mais palavras" no 2025 Dia 1: a camada
        # de texto de lá é resíduo (0 a 262 palavras soltas por página) e
        # misturá-la com o OCR duplicaria trechos.
        if (year, day) in ESCANEADAS:
            parts.extend(rapid_lines(page, year, day, page_index, top, bottom))
        else:
            parts.extend(page_text_lines(page, top, bottom))
    return [p for p in parts if p.strip()]


# Marcador de alternativa: SÓ vale no começo da linha. É o que separa o `a)` de
# uma alternativa do `a)` solto no meio de um período (item de gramática,
# citação, enumeração dentro do texto motivador).
MARCADOR_LINHA_RE = re.compile(r"^\s*\(?([a-eA-E])\s*[\)\.]\s*")

# Abertura do item seguinte, que às vezes vaza uma linha para dentro da faixa
# deste. Sem isso a alternativa `e)` engorda com o enunciado do item de baixo.
PROXIMO_ITEM_RE = re.compile(r"^\s*\d{1,2}\s*[.)]\s+(?=[A-ZÀ-Ú\"“(])")


MARCADOR_INTERNO_RE = re.compile(r"(?<=[\s.;:!?])(?=[a-eA-E]\s*\)\s)")


def _explodir(linhas: list[str]) -> list[str]:
    """Quebra a linha em cada marcador interno.

    Na camada de texto o PDF às vezes gruda o fim do comando com a primeira
    alternativa ("... é a a) viralização ..."), ou as cinco numa linha só. Sem
    isso o detector por início de linha não enxerga o bloco.
    """
    saida = []
    for linha in linhas:
        pedacos = [p for p in MARCADOR_INTERNO_RE.split(linha) if p.strip()]
        saida.extend(pedacos if pedacos else [linha])
    return saida


def _corridas(linhas: list[str]) -> list[int] | None:
    """Índices das linhas que abrem a) b) c) d) e), na ordem — a ÚLTIMA corrida.

    As alternativas são a última coisa do item, então quando o texto tem mais
    de uma sequência candidata (enumeração dentro do motivador, por exemplo) a
    que vale é a final.
    """
    marcas = []
    for i, linha in enumerate(linhas):
        m = MARCADOR_LINHA_RE.match(linha)
        if m:
            marcas.append((i, m.group(1).lower()))

    melhor = None
    for k, (_, letra) in enumerate(marcas):
        if letra != "a":
            continue
        seq = [marcas[k][0]]
        esperada = "b"
        for j in range(k + 1, len(marcas)):
            if marcas[j][1] == esperada:
                seq.append(marcas[j][0])
                if esperada == "e":
                    break
                esperada = chr(ord(esperada) + 1)
        if len(seq) == 5:
            melhor = seq          # fica com a última corrida completa
    return melhor


def separar_alternativas(linhas: list[str]) -> tuple[list[str], list[list[str]]] | None:
    """Corta o item em (linhas do motivador, [5 blocos de alternativa]).

    Procura as linhas que ABREM com a) b) c) d) e), nessa ordem — é o que
    distingue o marcador de uma alternativa do `a)` solto no meio de um
    período. Uma alternativa que quebra em várias linhas fica com as linhas
    seguintes até o próximo marcador. Devolve None quando os cinco não
    aparecem: melhor célula vazia do que média inventada.
    """
    corte = _corridas(linhas)
    if corte is None:
        explodidas = _explodir(linhas)
        corte = _corridas(explodidas)
        if corte is None:
            return None
        linhas = explodidas

    motivador = linhas[: corte[0]]
    blocos = []
    for k, ini in enumerate(corte):
        fim = corte[k + 1] if k + 1 < len(corte) else len(linhas)
        bloco = list(linhas[ini:fim])
        # tira o próprio marcador da contagem
        bloco[0] = MARCADOR_LINHA_RE.sub("", bloco[0], count=1)
        if k == len(corte) - 1:                 # última: corta o item seguinte
            for j, linha in enumerate(bloco):
                if j and PROXIMO_ITEM_RE.match(linha):
                    bloco = bloco[:j]
                    break
        blocos.append(bloco)
    return motivador, blocos


def contar(linhas: list[str]) -> dict:
    if linhas:
        linhas = list(linhas)
        linhas[0] = re.sub(r"^\s*\d{1,2}[.)]\s*", "", linhas[0])

    # Coluna F: TUDO que o item tem, referência bibliográfica inclusive.
    palavras_total = sum(len(l.split()) for l in linhas)

    separado = separar_alternativas(linhas)
    if separado is None:
        return {
            "palavras_total": palavras_total,
            "palavras_sem_alternativas": None,
            "media_palavras_alternativa": None,
            "n_alternativas_detectadas": 0,
        }

    motivador, blocos = separado
    palavras_alt = [sum(len(l.split()) for l in b) for b in blocos]
    return {
        "palavras_total": palavras_total,
        "palavras_sem_alternativas": sum(len(l.split()) for l in motivador),
        "media_palavras_alternativa": round(sum(palavras_alt) / len(palavras_alt), 1),
        "n_alternativas_detectadas": len(palavras_alt),
    }


def contar_imagens(doc: fitz.Document, start: tuple[int, float], end: tuple[int, float]) -> int:
    """Quantas figuras o item tem no espelho (0, 1, 2, 3...).

    Antes devolvia só True/False, e o coordenador precisa da quantidade quando o
    item tem mais de uma (ver docs/DECISOES.md, 2026-07-27).

    Dois cuidados:
    - ignora ícone/logo (área <= 2000);
    - ignora o raster que cobre a página quase inteira: nas páginas escaneadas
      (2025 Dia 1) a página toda é uma imagem só, e contá-la marcaria figura em
      todo item da página.
    """
    start_page, start_y = start
    end_page, end_y = end
    total = 0
    for page_index in range(start_page, end_page + 1):
        page = doc[page_index]
        area_pagina = page.rect.width * page.rect.height
        top = start_y if page_index == start_page else 0.0
        bottom = end_y if page_index == end_page else page.rect.height
        caixas = []
        vistas = set()
        for img in page.get_image_info():
            bbox = img["bbox"]
            if not (bbox[3] > top and bbox[1] < bottom):
                continue
            area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
            if area <= 2000:
                continue
            if area > 0.7 * area_pagina:  # fundo de página escaneada, não é figura
                continue
            chave = (round(bbox[0]), round(bbox[1]), round(bbox[2]), round(bbox[3]))
            if chave in vistas:  # o mesmo raster repete no get_image_info
                continue
            vistas.add(chave)
            caixas.append(tuple(bbox))
        total += len(agrupar_figuras(caixas))
    return total


def agrupar_figuras(caixas: list[tuple], folga: float = 14.0) -> list[tuple]:
    """Junta rasters encostados/sobrepostos num único visual.

    O PDF guarda uma figura composta como vários rasters — a capa de revista do
    item 6/2026, por exemplo, são 6 rasters que aos olhos do coordenador são
    UMA imagem (e o item tem 2: Texto I e Texto II). Contar raster cru inflava a
    coluna `Imagem?`. Aqui as caixas que se tocam (com `folga` de tolerância)
    viram um grupo só, e o que se conta é o número de grupos.
    """
    grupos: list[list[float]] = []
    for x0, y0, x1, y1 in caixas:
        atual = [x0, y0, x1, y1]
        fundidos = True
        while fundidos:
            fundidos = False
            for g in list(grupos):
                encosta = (
                    atual[0] <= g[2] + folga and g[0] <= atual[2] + folga
                    and atual[1] <= g[3] + folga and g[1] <= atual[3] + folga
                )
                if encosta:
                    atual = [min(atual[0], g[0]), min(atual[1], g[1]),
                             max(atual[2], g[2]), max(atual[3], g[3])]
                    grupos.remove(g)
                    fundidos = True
        grupos.append(atual)
    return [tuple(g) for g in grupos]


def contar_textos(texto: str) -> int:
    """Quantos textos-base distintos o item usa.

    A versão antiga só casava dígito (`Texto 1`) — mas o SSA rotula em ALGARISMO
    ROMANO (`Texto I`, `Texto II`), então ela passava batido e só 10 de 202 itens
    saíam com dois ou mais textos. Além do rótulo, agora também vale o comando do
    enunciado, que é o critério que o plano manda usar.
    """
    rotulos = set(
        m.group(1).upper()
        for m in re.finditer(r"\bText[oa]s?\s+([IVX]{1,4}|\d{1,2})\b", texto, re.I)
    )
    if len(rotulos) >= 2:
        return len(rotulos)

    # comando explícito de pluralidade, mesmo sem rótulo numerado
    comandos = [
        r"\bos\s+textos\b", r"\bdois\s+textos\b", r"\btr[êe]s\s+textos\b",
        r"\bambos\s+os\s+textos\b", r"\bcom\s+base\s+nos\s+textos\b",
        r"\bnos\s+textos\s+(?:acima|a\s+seguir|apresentados)\b",
        r"\bleia\s+os\s+(?:dois|tr[êe]s)\b",
    ]
    if any(re.search(p, texto, re.I) for p in comandos):
        return 2
    return len(rotulos)


def processar_dia(year: str, day: int, writer: csv.DictWriter) -> None:
    pdf = seg.PROVAS / year / f"SSA3_{year}_Prova_Dia{day}.pdf"
    doc = fitz.open(pdf)
    candidates = seg.scan_candidates(doc, year, day, use_ocr=True)
    anchors, missing = seg.assign_labels(candidates, year, day)
    if missing:
        print(f"AVISO: {year} dia{day} ainda com âncoras faltando: {missing}")
        return
    for index, anchor in enumerate(anchors):
        if index + 1 < len(anchors):
            nxt = anchors[index + 1]
            end = (nxt.page, nxt.y)
        else:
            end = (anchor.page, seg.content_bounds_pt(doc[anchor.page])[1])
        start = (anchor.page, anchor.y)
        linhas = region_lines(doc, year, day, start, end)
        # O item 17 do Dia 1 vinha marcado como contaminado e sem número. Agora
        # a fronteira é cortada de fato na linha que abre o bloco de LE;
        # `contaminado` só continua True se o corte não for encontrado.
        contaminado = False
        if day == 1 and anchor.label == "17":
            for j, linha in enumerate(linhas):
                if LE_INSTRUCAO_RE.search(linha):
                    linhas = linhas[:j]
                    break
            else:
                contaminado = True
        metrica = contar(linhas)
        texto = " ".join(linhas)
        row = {
            "ano": year,
            "dia": day,
            "rotulo": anchor.label,
            "numero_global": anchor.number if day == 1 else anchor.number + 45,
            "imagem": contar_imagens(doc, start, end),
            "n_textos": contar_textos(texto),
            "contaminado_fronteira": contaminado,
            **metrica,
        }
        writer.writerow(row)
    print(f"{year} dia{day}: {len(anchors)} itens medidos")


def main() -> None:
    out_path = ROOT / "corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv"
    fields = [
        "ano", "dia", "rotulo", "numero_global", "imagem", "n_textos",
        "contaminado_fronteira", "palavras_total", "palavras_sem_alternativas",
        "media_palavras_alternativa", "n_alternativas_detectadas",
    ]
    with out_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for year in ("2025", "2026"):
            for day in (1, 2):
                processar_dia(year, day, writer)
    print("salvo em", out_path)


if __name__ == "__main__":
    main()
