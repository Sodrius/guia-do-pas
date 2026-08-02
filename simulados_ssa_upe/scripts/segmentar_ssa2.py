"""Segmenta as provas oficiais do SSA 2 (UPE) em 1 imagem por item (Q01..Q90).

Espelho para os simulados SSA2 V1 (processo 2025) e V2 (processo 2026).

Estrutura das provas (confirmada pelos gabaritos):
  Dia 1 -> Linguagens (Q1-17) + Lingua estrangeira bilingue (Q18-23 Ingles/Espanhol)
           + Ciencias Humanas (Q24-45).  Global 1..45.
  Dia 2 -> Matematica (Q1-22) + Ciencias da Natureza (Q23-45).  Global 46..90.

Desafio: parte das provas nao tem camada de texto (2026 Dia 2 e' 100% escaneada;
2025 Dia 2 tem itens em imagem). Por isso o detector de numero de questao usa o
texto quando existe e OCR (easyocr) para preencher as lacunas. Tudo e' resolvido
em espaco de PIXEL da pagina renderizada, para misturar as duas fontes.

A materia por item vem da classificacao curada do raio-x
(corpus/processed/ssa_upe/ssa2/classificacao_raiox_ssa2.csv); status pendente de
revisao humana, como no SSA 1.
"""
from __future__ import annotations

import csv
import re
import unicodedata
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PROVAS = ROOT / "corpus/provas_oficiais/SSA2"
CLASSIF = ROOT / "corpus/processed/ssa_upe/ssa2/classificacao_raiox_ssa2.csv"

ZOOM = 3.0                     # fator de render (pixels = pontos * ZOOM)
LEFT_MARGIN_PT = 48            # x maximo (em pontos) de um numero de questao
CROP_X0, CROP_X1_PAD = 22, 20  # recorte lateral do conteudo (pontos)
FOOTER_RE = re.compile(r"SSA\s*UPE|2.?\s*FASE|\bDIA\b", re.I)

_OCR_READER = None

# Ancoras determinadas por inspecao visual, para itens SEM camada de texto
# (paginas rasterizadas) ou em coluna direita. Chave: (ano, dia, numero_no_dia)
# -> (indice_pagina_pdf, y_em_pontos do topo do numero da questao).
# 2026 Dia 2 e' 100% escaneada; 2025 Dia 2 tem itens em imagem; Q16 de 2026
# Dia 1 fica na coluna direita ao lado do Texto 8.
MANUAL_ANCHORS = {
    ("2026", 1, 16): (9, 407),
    ("2025", 2, 35): (19, 76), ("2025", 2, 36): (19, 258),
    ("2025", 2, 41): (22, 570), ("2025", 2, 42): (23, 72),
    ("2025", 2, 43): (23, 322), ("2025", 2, 44): (24, 322),
    ("2026", 2, 1): (2, 101), ("2026", 2, 2): (2, 320), ("2026", 2, 3): (3, 31),
    ("2026", 2, 4): (4, 250), ("2026", 2, 5): (4, 528), ("2026", 2, 6): (5, 39),
    ("2026", 2, 7): (5, 296), ("2026", 2, 8): (5, 530), ("2026", 2, 9): (6, 39),
    ("2026", 2, 10): (6, 218), ("2026", 2, 11): (7, 215), ("2026", 2, 12): (8, 39),
    ("2026", 2, 13): (8, 210), ("2026", 2, 14): (8, 525), ("2026", 2, 15): (9, 39),
    ("2026", 2, 16): (9, 296), ("2026", 2, 17): (10, 78), ("2026", 2, 18): (10, 525),
    ("2026", 2, 19): (11, 39), ("2026", 2, 20): (11, 374), ("2026", 2, 21): (12, 39),
    ("2026", 2, 22): (13, 39), ("2026", 2, 23): (14, 101), ("2026", 2, 24): (14, 561),
    ("2026", 2, 25): (15, 172), ("2026", 2, 26): (15, 374), ("2026", 2, 27): (16, 62),
    ("2026", 2, 28): (16, 483), ("2026", 2, 29): (17, 39), ("2026", 2, 30): (18, 62),
    ("2026", 2, 31): (19, 39), ("2026", 2, 32): (19, 327), ("2026", 2, 33): (20, 47),
    ("2026", 2, 34): (20, 365), ("2026", 2, 35): (21, 218), ("2026", 2, 36): (21, 437),
    ("2026", 2, 37): (22, 62), ("2026", 2, 38): (22, 483), ("2026", 2, 39): (23, 47),
    ("2026", 2, 40): (23, 429), ("2026", 2, 41): (24, 55), ("2026", 2, 42): (24, 218),
    ("2026", 2, 43): (24, 452), ("2026", 2, 44): (25, 39), ("2026", 2, 45): (25, 429),
}


def ocr_reader():
    global _OCR_READER
    if _OCR_READER is None:
        import easyocr
        _OCR_READER = easyocr.Reader(["pt"], gpu=False, verbose=False)
    return _OCR_READER


# ---------------------------------------------------------------- materia -----
def load_materia():
    """(ano, numero_global) -> (materia, materia_slug)."""
    out = {}
    with CLASSIF.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            out[(r["ano"], int(r["numero_global"]))] = (r["materia"], r["materia_slug"])
    return out


def slug(s):
    n = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", n).strip("_")


# ------------------------------------------------------------ render/geom -----
def content_bounds_pt(page):
    """Topo/rodape reais (em pontos) pulando cabecalho corrido e numero de pagina."""
    lines = []
    grouped = {}
    for w in page.get_text("words"):
        grouped.setdefault((w[5], w[6]), []).append(w)
    for words in grouped.values():
        lines.append((min(x[1] for x in words), max(x[3] for x in words),
                      " ".join(x[4] for x in words).strip()))
    lines.sort()
    if not lines:
        return 46.0, page.rect.height - 34
    top = lines[0][0]
    if lines[0][1] < 40 and len(lines) > 1:
        top = lines[1][0]
    # descarta rodape corrido (numero de pagina isolado ou "SSA UPE ... DIA")
    bottom = None
    for lo, hi, txt in reversed(lines):
        if txt.isdigit() or FOOTER_RE.search(txt):
            continue
        bottom = hi
        break
    if bottom is None:
        bottom = lines[-1][1]
    return max(1.0, top - 3), min(page.rect.height - 1, bottom + 3)


def render_page(page):
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


# --------------------------------------------------------- deteccao numeros ---
def text_numbers(page):
    """Numeros de questao pela camada de texto: n -> lista de y (pontos)."""
    hits = []
    for w in page.get_text("words"):
        m = re.fullmatch(r"(\d{1,2})\.", w[4])
        if m and 1 <= int(m.group(1)) <= 45 and w[0] <= LEFT_MARGIN_PT:
            hits.append((int(m.group(1)), w[1]))
    return hits


OCR_ZOOM = 2.0
OCR_LEFT_PT = 60  # OCR: x maximo (pontos) do inicio de uma linha de questao


def ocr_numbers(page):
    """Numeros de questao por OCR: linha na margem esquerda que comeca com 'N.'.

    Em paginas rasterizadas o numero vem colado ao inicio do enunciado
    ('3. Leia o titulo ...'); detectamos pelo prefixo. n -> lista de y (pontos).
    """
    import numpy as np
    pix = page.get_pixmap(matrix=fitz.Matrix(OCR_ZOOM, OCR_ZOOM), alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    hits = []
    for box, txt, conf in ocr_reader().readtext(img):
        if conf < 0.30:
            continue
        x = min(p[0] for p in box) / OCR_ZOOM
        y = min(p[1] for p in box) / OCR_ZOOM
        if x > OCR_LEFT_PT:
            continue
        m = re.match(r"^(\d{1,2})\.(\s|$)", txt.strip())
        if not m:
            continue
        n = int(m.group(1))
        if 1 <= n <= 45:
            hits.append((n, y))
    return hits


HEADER_FLOOR_PT = 44  # nao encaixar acima disso (zona do cabecalho corrido)


SAFE_MARGIN_PT = 14  # respiro acima da ancora visual para nunca cortar o numero


def refine_anchor(page, y_est):
    """Ajusta uma ancora lida a olho para nao cortar o numero da questao.

    As ancoras manuais (paginas escaneadas) tem imprecisao de leitura de ~+-15pt.
    Recuar um respiro fixo acima da estimativa garante que o numero e a 1a linha
    do enunciado nunca sejam cortados; no pior caso entra um pequeno espaco (ou a
    cauda do item anterior) no topo, o que e' aceitavel para um print de espelho.
    Nao sobe ao cabecalho corrido (HEADER_FLOOR_PT).
    """
    return max(HEADER_FLOOR_PT, y_est - SAFE_MARGIN_PT)


def day_anchors(doc, ano, dia, use_ocr=False):
    """Lista ordenada de ancoras (label, n, page_index, y_pt) para o dia inteiro.

    label distingue as duas versoes da lingua estrangeira: '18i'/'18e' etc.
    Fontes: camada de texto + ancoras manuais (paginas escaneadas/coluna direita)
    refinadas por pixel + OCR opcional para lacunas remanescentes.
    """
    per_page = {}
    for pi in range(1, len(doc) - 1):
        merged = {}
        for n, y in text_numbers(doc[pi]):
            merged.setdefault(n, y)
        per_page[pi] = merged

    # ancoras manuais (tem prioridade; refinadas ao topo real do numero)
    for (a, d, n), (pi, y_est) in MANUAL_ANCHORS.items():
        if a == ano and d == dia:
            per_page.setdefault(pi, {})[n] = refine_anchor(doc[pi], y_est)

    if use_ocr:
        faltam = set(range(1, 46)) - {n for pg in per_page.values() for n in pg}
        if faltam:
            for pi in range(1, len(doc) - 1):
                for n, y in ocr_numbers(doc[pi]):
                    if n in faltam:
                        per_page.setdefault(pi, {}).setdefault(n, y)

    # candidatos em ordem de leitura
    toks = []
    for pi in sorted(per_page):
        for n, y in sorted(per_page[pi].items(), key=lambda t: t[1]):
            toks.append((n, pi, y))

    anchors, expected, phase = [], 1, "ingles"
    for n, pi, y in toks:
        if n != expected:
            continue
        # bloco bilingue da lingua estrangeira (Q18-23 x2) so' existe no Dia 1
        if dia == 1 and 18 <= n <= 23:
            label = f'{n}{"i" if phase == "ingles" else "e"}'
            anchors.append((label, n, pi, y))
            if phase == "ingles" and n == 23:
                expected, phase = 18, "espanhol"
            elif phase == "espanhol" and n == 23:
                expected, phase = 24, None
            else:
                expected += 1
        else:
            anchors.append((str(n), n, pi, y))
            expected += 1
    return anchors


# ------------------------------------------------------------ recorte item ----
def crop_region(doc, rendered, start, end):
    """Recorta de (page,y) start ate (page,y) end, atravessando paginas."""
    (sp, sy), (ep, ey) = start, end
    parts = []
    for pi in range(sp, ep + 1):
        ct, cb = content_bounds_pt(doc[pi])
        top = sy if pi == sp else ct
        bot = ey if pi == ep else cb
        top = max(0.0, top)
        bot = min(doc[pi].rect.height, bot)
        if bot - top < 4:
            continue
        img = rendered[pi]
        box = (int(CROP_X0 * ZOOM), int(top * ZOOM),
               int(img.width - CROP_X1_PAD * ZOOM), int(bot * ZOOM))
        parts.append(img.crop(box))
    if not parts:
        return None
    w = max(p.width for p in parts)
    canvas = Image.new("RGB", (w, sum(p.height for p in parts)), "white")
    y = 0
    for p in parts:
        canvas.paste(p, (0, y)); y += p.height
    return canvas


def stack(images, gap=18):
    imgs = [i for i in images if i is not None]
    if not imgs:
        return None
    w = max(i.width for i in imgs)
    h = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    canvas = Image.new("RGB", (w, h), "white")
    y = 0
    for i, im in enumerate(imgs):
        canvas.paste(im, (0, y)); y += im.height
        if i + 1 < len(imgs):
            y += gap
    return canvas


# ----------------------------------------------------------------- driver -----
def segment_day(doc, ano, dia, use_ocr=False):
    """Retorna global_n -> lista de PIL (1 recorte; 2 para lingua estrangeira)."""
    anchors = day_anchors(doc, ano, dia, use_ocr)
    last_page = max(pi for _, _, pi, _ in anchors) + 1
    rendered = {pi: render_page(doc[pi]) for pi in range(1, last_page + 1)}
    regions = []  # (label, n, (sp,sy), (ep,ey))
    for i, (label, n, pi, y) in enumerate(anchors):
        if i + 1 < len(anchors):
            _, _, np_, ny = anchors[i + 1]
            end = (np_, ny)
        else:
            # ultimo item: termina no fim de conteudo da propria pagina
            end = (pi, content_bounds_pt(doc[pi])[1])
        regions.append((label, n, (pi, y), end))

    by_global = {}
    for label, n, start, end in regions:
        img = crop_region(doc, rendered, start, end)
        gn = n if dia == 1 else n + 45
        by_global.setdefault(gn, []).append((label, img))
    # ordena LE: ingles antes de espanhol
    out = {}
    for gn, lst in by_global.items():
        lst.sort(key=lambda t: (0 if t[0].endswith("i") else 1 if t[0].endswith("e") else 0))
        out[gn] = [im for _, im in lst]
    return out


def main(anos=("2025", "2026")):
    materia = load_materia()
    for ano in anos:
        out_dir = ROOT / f"corpus/processed/ssa_upe/ssa2/processo_{ano}/itens"
        out_dir.mkdir(parents=True, exist_ok=True)
        rows = []
        for dia in (1, 2):
            pdf = PROVAS / ano / f"SSA2_{ano}_Prova_Dia{dia}.pdf"
            doc = fitz.open(pdf)
            scanned = len(doc[3].get_text().strip()) < 40
            grouped = segment_day(doc, ano, dia, use_ocr=False)
            expected = set(range(1, 46)) if dia == 1 else set(range(46, 91))
            got = set(grouped)
            if got != expected:
                print(f"  [AVISO] {ano} dia {dia}: faltam {sorted(expected-got)} sobra {sorted(got-expected)}")
            for gn in sorted(grouped):
                variants = grouped[gn]
                image = stack(variants)
                mat, mat_slug = materia.get((ano, gn), ("indefinido", "indefinido"))
                name = f"{gn:02d}_{mat_slug}_ssa2_{ano}.png"
                if image is not None:
                    image.save(out_dir / name, optimize=True)
                rows.append({
                    "processo_seletivo": "SSA/UPE", "fase": "SSA 2",
                    "ano_processo": ano, "dia": dia, "numero_global": gn,
                    "numero_no_dia": gn if dia == 1 else gn - 45,
                    "materia": mat, "materia_slug": mat_slug,
                    "status_classificacao": "raiox_pendente_revisao",
                    "fonte_prova": "escaneada" if scanned else "texto",
                    "arquivo_imagem": f"itens/{name}", "variantes_no_pdf": len(variants),
                    "observacao": "Ingles+Espanhol" if len(variants) > 1 else "",
                })
        csv_path = out_dir.parent / "metadados_itens.csv"
        with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            wr.writeheader(); wr.writerows(rows)
        n_png = len(list(out_dir.glob("*.png")))
        print(f"ANO {ano}: imagens={n_png} metadados={len(rows)} -> {out_dir}")


if __name__ == "__main__":
    import sys
    main(tuple(sys.argv[1:]) or ("2025", "2026"))
