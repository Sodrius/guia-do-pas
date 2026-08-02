#!/usr/bin/env python3
"""Mede recursos (Imagem?, 2 ou + textos) e palavras por item do SSA3 2025/2026.

Reaproveita as âncoras de scripts/segmentar_ssa3.py (mesmas fronteiras usadas
para recortar a imagem) para extrair o texto de cada item — camada de texto
quando existe, cache de OCR quando não — e aplicar as regras da Etapa C do
plano (docs/PLANO_ESQUELETO_SSA3.md): palavras totais (motivador + comando +
5 alternativas, sem a linha de fonte), palavras sem alternativas, média por
alternativa.

Saída: corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv (uma linha por
(ano, dia, rótulo) — rótulos "18i"/"18e" saem separados, para as linhas
próprias de Espanhol).

Limitação conhecida (documentada em analysis/ESTUDO_GERAL_SSA3_2017_2026.md,
seções 3 e 5): o item 17 de cada ano fica contaminado pelo bloco de texto de
Língua Estrangeira que não tem número próprio e cai entre as âncoras 17 e
18i. Este script marca esses casos com contaminado=True em vez de tentar
resolver a fronteira (fronteira própria fica para quando a Etapa C for
retomada com mais tempo).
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
# A citação de fonte tem de ser casada de forma LIMITADA. A versão antiga era
# `Dispon[íi]vel em.*?(Acesso em[^\n]*)?$` com re.S e `$` = fim da string: como o
# texto de um item cabe quase sempre numa linha só, ela apagava da fonte até o fim,
# levando junto o comando e as cinco alternativas. Era a causa de 67 itens saírem
# com n_alternativas_detectadas = 0 e, portanto, sem média por alternativa.
SOURCE_RE = re.compile(
    r"(?:Dispon[íi]vel\s+em|Fonte|Adaptado\s+de)\s*:?\s*"
    r"[^\s]{0,200}?"                                # a URL/referência, sem atravessar espaço
    r"(?:\s*Acesso\s+em\s*:?\s*[^.]{0,60}\.?)?",    # o "Acesso em: 3 mar. 2025." opcional
    re.I,
)


def page_text_words(page: fitz.Page, top: float, bottom: float) -> list[str]:
    words = []
    for w in page.get_text("words"):
        if top - 2 <= w[1] <= bottom + 2:
            words.append(w[4])
    return words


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


def region_text(doc: fitz.Document, year: str, day: int, start: tuple[int, float], end: tuple[int, float]) -> str:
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
        words = page_text_words(page, top, bottom)
        if not words:
            words = ocr_words(year, day, page_index, top, bottom)
        parts.append(" ".join(words))
    return "\n".join(p for p in parts if p)


def separar_alternativas(texto: str) -> tuple[str, list[str]] | None:
    """Corta o item em (motivador, [5 alternativas]).

    Procura os marcadores a) b) c) d) e) **em ordem**, cada um depois do
    anterior. Um `a)` solto dentro de uma citação não engana mais a separação,
    que era o que fazia `n_alternativas_detectadas` sair 3, 7 ou 8.
    Devolve None quando não achar os cinco em sequência.
    """
    marcadores = []
    cursor = 0
    for letra in "abcde":
        m = re.compile(r"(?:^|[\s.;:!?\"'\)\]])(" + letra + r")\s*\)\s*", re.I).search(texto, cursor)
        if not m:
            return None
        marcadores.append((m.start(1), m.end()))
        cursor = m.end()

    motivador = texto[: marcadores[0][0]]
    corpos = []
    for i, (_, fim) in enumerate(marcadores):
        proximo = marcadores[i + 1][0] if i + 1 < len(marcadores) else len(texto)
        corpos.append(texto[fim:proximo])
    return motivador, corpos


def contar(texto: str) -> dict:
    texto = re.sub(r"^\s*\d{1,2}[.)]\s*", "", texto.strip())

    # Separa PRIMEIRO, limpa a fonte DEPOIS: assim a regex de fonte só pode
    # comer parte do motivador, nunca as alternativas.
    separado = separar_alternativas(texto)
    if separado is None:
        # Fallback: nas páginas escaneadas o OCR não sustenta achar as cinco
        # letras em sequência, mas o formato do SSA garante que são cinco. Se der
        # para localizar só o começo do bloco de alternativas, ainda se mede o
        # motivador (coluna "Palavras s/ alternativas") e a média por alternativa
        # sai da divisão do resto por 5. Fica marcado com n_alternativas = -5
        # para distinguir da medição exata.
        limpo = SOURCE_RE.sub("", texto)
        inicio = re.search(r"(?:^|[\s.;:!?\"'\)\]])a\s*\)\s*", limpo, re.I)
        total = len(limpo.split())
        if inicio and inicio.start() > 0:
            motivador = len(limpo[: inicio.start()].split())
            resto = total - motivador
            if motivador > 0 and resto > 0:
                return {
                    "palavras_total": total,
                    "palavras_sem_alternativas": motivador,
                    "media_palavras_alternativa": round(resto / 5, 1),
                    "n_alternativas_detectadas": -5,
                }
        return {
            "palavras_total": total,
            "palavras_sem_alternativas": None,
            "media_palavras_alternativa": None,
            "n_alternativas_detectadas": 0,
        }

    motivador, corpos = separado
    motivador = SOURCE_RE.sub("", motivador)
    corpos = [SOURCE_RE.sub("", c) for c in corpos]

    palavras_motivador = len(motivador.split())
    palavras_alt = [len(c.split()) for c in corpos]
    return {
        "palavras_total": palavras_motivador + sum(palavras_alt),
        "palavras_sem_alternativas": palavras_motivador,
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
        texto = region_text(doc, year, day, start, end)
        metrica = contar(texto)
        contaminado = anchor.label == "17"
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
