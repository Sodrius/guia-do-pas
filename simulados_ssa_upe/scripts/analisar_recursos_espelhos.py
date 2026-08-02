"""Conta, item a item das provas-espelho, quantas FIGURAS e quantos TEXTOS o
enunciado usa. Alimenta as colunas "Imagem?" e "2 ou + textos" da planilha mestra.

Definicao de intervalo (span) do item n: vai do fim da alternativa e) do item
n-1 ate o fim da alternativa e) do item n. Ou seja, inclui o estimulo (texto,
figura, tabela) que antecede o numero da questao -- que e' exatamente o que o
elaborador precisa reproduzir.

Deteccao de figura = uniao de:
  * imagens raster embutidas (page.get_image_info);
  * manchas de tinta remanescentes depois de apagar todas as palavras da pagina
    (pega figura vetorial: grafico, figura geometrica, tabela com fio).
Manchas proximas sao fundidas, para nao contar um mesmo desenho duas vezes.

Limitacao registrada: SSA 2 / processo 2026 / Dia 2 e' 100% escaneada (sem
camada de texto). Esses 45 itens saem com contagem `None` e sao conferidos a
olho; o resultado da conferencia entra em `conferencia_manual.csv`.
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
from pathlib import Path

import fitz
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
PROVAS = ROOT / "corpus/provas_oficiais"
OUT = ROOT / "analysis/recursos_espelhos.csv"
MANUAL = ROOT / "analysis/recursos_espelhos_conferencia_manual.csv"

# Referencia/rotulo de texto numerado ("Texto 3", "nos textos 1 e 2").
TEXTO_RE = re.compile(r"\btextos?\s+(\d{1,2})(?:\s*(?:e|,)\s*(\d{1,2}))?", re.I)
# Marcador de fonte: cada texto do estimulo carrega o seu.
FONTE_RE = re.compile(r"(dispon[ií]vel\s+em|fonte:|adaptado\s+de|^in:)", re.I)


def _load(name: str, fname: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / fname)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


s25 = _load("_seg25", "segmentar_ssa1_2025.py")
s26 = _load("_seg26", "segmentar_ssa1_2026.py")
s2 = _load("_seg2", "segmentar_ssa2.py")


# ----------------------------------------------------------------- ancoras ---
def anchors_for(fase: str, ano: int, dia: int, doc: fitz.Document):
    """Devolve [(label, numero_no_dia, page_index, y_pt)] em ordem de leitura."""
    if fase == "SSA1":
        mod = s25 if ano == 2025 else s26
        occs = mod.occurrences(doc) if ano == 2025 else mod.occurrences(doc, dia)
        out, phase = [], "i"
        for o in occs:
            label = str(o["n"])
            if dia == 1 and 20 <= o["n"] <= 23:
                label = f"{o['n']}{phase}"
                if o["n"] == 23 and phase == "i":
                    phase = "e"
            out.append((label, o["n"], o["page"], o["y"]))
        return out
    return s2.day_anchors(doc, str(ano), dia, use_ocr=False)


def alternative_ends(doc, anchors):
    """Fim (page, y) da alternativa e) de cada ancora."""
    ends = []
    for i, (_, _, pi0, y0) in enumerate(anchors):
        if i + 1 < len(anchors):
            pi1, y1 = anchors[i + 1][2], anchors[i + 1][3]
        else:
            pi1, y1 = len(doc) - 2, doc[len(doc) - 2].rect.height
        cands = []
        for pi in range(pi0, pi1 + 1):
            for w in doc[pi].get_text("words"):
                if w[4] != "e)":
                    continue
                if pi == pi0 and w[1] <= y0:
                    continue
                if pi == pi1 and w[1] >= y1:
                    continue
                cands.append((pi, w))
        if not cands:
            ends.append((pi1, max(60.0, y1 - 5)))
            continue
        pi, ew = cands[-1]
        bottom = ew[3]
        for ln in s25.page_lines(doc[pi]):
            if ln["y0"] < bottom - 0.5:
                continue
            if pi == pi1 and ln["y0"] >= y1:
                break
            if ln["y0"] - bottom > 6 or ln["x0"] <= 45:
                break
            bottom = ln["y1"]
        ends.append((pi, bottom))
    return ends


def spans_for(doc, anchors):
    """span do item i = do fim da alternativa e) do item i-1 ate o fim do item i."""
    ends = alternative_ends(doc, anchors)
    # O estimulo do 1o item costuma comecar antes do numero "1.", na primeira
    # pagina de conteudo (capa e verso ficam para tras).
    first_page = anchors[0][2]
    for pi in range(1, first_page + 1):
        if len(doc[pi].get_text().strip()) > 200:
            first_page = pi
            break
    prev = (first_page, s2.content_bounds_pt(doc[first_page])[0])
    spans = []
    for end in ends:
        rects = []
        for pi in range(prev[0], end[0] + 1):
            page = doc[pi]
            ct, cb = s2.content_bounds_pt(page)
            top = prev[1] if pi == prev[0] else ct
            bot = end[1] if pi == end[0] else cb
            if bot - top > 4:
                rects.append((pi, fitz.Rect(34, top, page.rect.width - 34, bot)))
        spans.append(rects)
        prev = end
    return spans


# ----------------------------------------------------------------- figuras ---
def _blobs_de_tinta(doc, rects, zoom=2.0):
    """Manchas de tinta que sobram depois de apagar as palavras da pagina."""
    out = []
    for pi, r in rects:
        page = doc[pi]
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=r, alpha=False)
        dark = np.frombuffer(pix.samples, dtype=np.uint8)
        dark = dark.reshape(pix.height, pix.width, 3).min(axis=2) < 200
        for w in page.get_text("words"):
            wr = fitz.Rect(w[:4])
            if wr.y1 < r.y0 or wr.y0 > r.y1:
                continue
            dark[max(0, int((wr.y0 - r.y0) * zoom) - 2):int((wr.y1 - r.y0) * zoom) + 2,
                 max(0, int((wr.x0 - r.x0) * zoom) - 2):int((wr.x1 - r.x0) * zoom) + 2] = False
        if not dark.any():
            continue
        for y0, y1 in _bandas(dark.sum(axis=1), thr=3, gap=int(8 * zoom)):
            sub = dark[y0:y1 + 1]
            for x0, x1 in _bandas(sub.sum(axis=0), thr=0, gap=int(10 * zoom)):
                w_pt, h_pt = (x1 - x0) / zoom, (y1 - y0) / zoom
                if w_pt >= 40 and h_pt >= 30 and w_pt * h_pt >= 2500:
                    out.append((pi, fitz.Rect(r.x0 + x0 / zoom, r.y0 + y0 / zoom,
                                              r.x0 + x1 / zoom, r.y0 + y1 / zoom)))
    return out


def _bandas(perfil, thr, gap):
    bandas, start, vazio = [], None, 0
    for i, v in enumerate(perfil):
        if v > thr:
            if start is None:
                start = i
            vazio = 0
        elif start is not None:
            vazio += 1
            if vazio > gap:
                bandas.append((start, i - vazio))
                start = None
    if start is not None:
        bandas.append((start, len(perfil) - 1))
    return bandas


def _fundir(caixas, folga_x=60.0, folga_y=26.0):
    """Funde caixas proximas: partes do mesmo desenho separadas por espaco branco.

    Conservador de proposito -- e' melhor dizer '1 figura' do que inventar '3'.
    """
    caixas = [(pi, fitz.Rect(r)) for pi, r in caixas]
    mudou = True
    while mudou:
        mudou = False
        for i in range(len(caixas)):
            for j in range(i + 1, len(caixas)):
                (pa, ra), (pb, rb) = caixas[i], caixas[j]
                if pa != pb:
                    continue
                dx = max(ra.x0 - rb.x1, rb.x0 - ra.x1, 0)
                dy = max(ra.y0 - rb.y1, rb.y0 - ra.y1, 0)
                if dx <= folga_x and dy <= folga_y:
                    caixas[i] = (pa, ra | rb)
                    caixas.pop(j)
                    mudou = True
                    break
            if mudou:
                break
    return caixas


def contar_figuras(doc, rects):
    """Figuras do span.

    As imagens raster tem bbox exata: sao a fonte primaria e so' se fundem
    quando praticamente encostam (ladrilhos de uma mesma foto). O detector de
    tinta entra apenas onde nao ha raster, para pegar figura vetorial; ai' sim
    com fusao generosa, porque ele quebra um mesmo desenho em pedacos.

    O raster precisa estar CONTIDO no span: uma imagem que so' encosta na borda
    pertence ao item vizinho.
    """
    rasters = []
    for pi, r in rects:
        for im in doc[pi].get_image_info():
            b = fitz.Rect(im["bbox"])
            if b.y0 < r.y0 - 2 or b.y1 > r.y1 + 2:
                continue
            if b.width >= 40 and b.height >= 30:
                rasters.append((pi, b))
    rasters = _fundir(rasters, folga_x=8.0, folga_y=8.0)

    vetor = []
    for pi, b in _fundir(_blobs_de_tinta(doc, rects)):
        if any(p == pi and (b & rb).get_area() > 0.25 * min(b.get_area(), rb.get_area())
               for p, rb in rasters):
            continue
        vetor.append((pi, b))
    return rasters, vetor


# ------------------------------------------------------------------ textos ---
def _linhas_do_span(doc, rects):
    for pi, r in rects:
        for ln in s25.page_lines(doc[pi]):
            if ln["y1"] < r.y0 or ln["y0"] > r.y1:
                continue
            yield pi, ln


def _e_legenda(pi, ln, figuras):
    """A linha e' legenda/credito de uma figura (logo abaixo dela)?"""
    for fpi, fb in figuras:
        if fpi != pi:
            continue
        if fb.y1 - 6 <= ln["y0"] <= fb.y1 + 42:
            return True
    return False


def contar_textos(doc, rects, figuras=()):
    """Quantos textos distintos o item exige.

    1) Quando a prova numera os textos ("Texto 3"), conta os rotulos e as
       referencias do enunciado -- inclusive os textos que ficaram no span de um
       item anterior por serem compartilhados.
    2) Quando nao ha numeracao, cai no numero de marcadores de fonte
       ("Disponivel em", "Fonte:", "Adaptado de") dentro do span: cada texto do
       estimulo traz o seu.
    """
    linhas = list(_linhas_do_span(doc, rects))
    ids = set()
    for _, ln in linhas:
        for m in TEXTO_RE.finditer(ln["text"]):
            for g in m.groups():
                if g:
                    ids.add(int(g))
    if ids:
        return ids, len(ids)
    # sem numeracao: cada texto do estimulo traz uma fonte propria; creditos
    # colados numa figura sao legenda, nao texto.
    fontes = sum(1 for pi, ln in linhas
                 if FONTE_RE.search(ln["text"]) and not _e_legenda(pi, ln, figuras))
    return set(), fontes


# ------------------------------------------------------------------ driver ---
PROVAS_ALVO = [
    ("SSA1", 2025, "SIM1"),
    ("SSA1", 2026, "SIM2"),
    ("SSA2", 2025, "SSA2V1"),
    ("SSA2", 2026, "SSA2V2"),
]
SEM_CAMADA_TEXTO = {("SSA2", 2026, 2)}


def aplicar_conferencia(linhas):
    """Sobrepoe a leitura a olho do coordenador/revisor ao resultado automatico.

    A deteccao automatica erra em dois sentidos previsiveis: confunde tabela e
    tarja de secao com figura, e funde ou separa demais desenhos vetoriais.
    O que foi conferido a olho manda.
    """
    if not MANUAL.exists():
        return
    idx = {(l["simulado"], int(l["numero_global"])): l for l in linhas}
    with MANUAL.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            alvo = idx.get((row["simulado"], int(row["numero_global"])))
            if alvo is None:
                continue
            if row["figuras"] != "":
                alvo["figuras"] = int(row["figuras"])
            if row["textos"] != "":
                alvo["textos"] = int(row["textos"])
            alvo["origem"] = "conferida_a_olho"
            alvo["nota"] = row.get("nota", "")


def main():
    linhas = []
    for fase, ano, sim in PROVAS_ALVO:
        for dia in (1, 2):
            pdf = PROVAS / fase / str(ano) / f"{fase}_{ano}_Prova_Dia{dia}.pdf"
            doc = fitz.open(pdf)
            if (fase, ano, dia) in SEM_CAMADA_TEXTO:
                for n in range(1, 46):
                    linhas.append(dict(
                        simulado=sim, fase=fase, ano=ano, dia=dia, numero_no_dia=n,
                        numero_global=n if dia == 1 else n + 45,
                        figuras="", raster="", vetor="", textos="", ids_textos="",
                        origem="pendente_conferencia_visual", nota=""))
                continue
            anchors = anchors_for(fase, ano, dia, doc)
            spans = spans_for(doc, anchors)
            por_item: dict[int, dict] = {}
            for (label, n, _, _), rects in zip(anchors, spans):
                ras, vet = contar_figuras(doc, rects)
                figs = ras + vet
                ids, n_txt = contar_textos(doc, rects, figs)
                acc = por_item.setdefault(n, {"figuras": 0, "raster": 0, "vetor": 0,
                                              "ids": set(), "textos": 0, "labels": []})
                acc["figuras"] = max(acc["figuras"], len(figs))
                acc["raster"] = max(acc["raster"], len(ras))
                acc["vetor"] = max(acc["vetor"], len(vet))
                acc["ids"] |= ids
                acc["textos"] = max(acc["textos"], n_txt)
                acc["labels"].append(label)
            for n in sorted(por_item):
                acc = por_item[n]
                total = max(len(acc["ids"]), acc["textos"])
                linhas.append(dict(
                    simulado=sim, fase=fase, ano=ano, dia=dia, numero_no_dia=n,
                    numero_global=n if dia == 1 else n + 45,
                    figuras=acc["figuras"], raster=acc["raster"], vetor=acc["vetor"],
                    textos=total,
                    ids_textos=";".join(str(i) for i in sorted(acc["ids"])),
                    origem="automatica", nota=""))
            print(f"{fase} {ano} dia {dia}: {len(por_item)} itens")
    aplicar_conferencia(linhas)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        wr.writeheader()
        wr.writerows(linhas)
    print("->", OUT, len(linhas), "linhas")


if __name__ == "__main__":
    main()
