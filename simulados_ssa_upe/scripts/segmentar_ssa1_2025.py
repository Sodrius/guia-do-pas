"""Gera imagens de trabalho dos 90 itens do SSA 1 / processo 2025.

As disciplinas são uma classificação operacional automática e devem ser revisadas.
Os recortes usam o fim da alternativa (e) anterior como início do estímulo seguinte.
"""
from __future__ import annotations

import csv
import io
import re
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "corpus/raw/ssa_upe/ssa1/processo_2025"
OUT = ROOT / "corpus/processed/ssa_upe/ssa1/processo_2025/itens"
CSV_PATH = OUT.parent / "metadados_itens.csv"

PDFS = {
    1: RAW / "CADERNO_DE_PROVAS_-_SSA_1_-_DIA-1_-_20241208.pdf",
    2: RAW / "CADERNO_DE_PROVAS_-_SSA_1_2_DIA_20241215.pdf",
}

DAY1 = {
    **{n: "lingua_portuguesa" for n in range(1, 12)},
    **{n: "arte" for n in range(12, 15)},
    **{n: "educacao_fisica" for n in range(15, 20)},
    **{n: "lingua_estrangeira" for n in range(20, 24)},
    24: "geografia", 25: "geografia", 26: "historia", 27: "sociologia",
    28: "geografia", 29: "historia", 30: "historia", 31: "geografia",
    32: "filosofia", 33: "geografia", 34: "historia", 35: "geografia",
    36: "historia", 37: "sociologia", 38: "historia", 39: "geografia",
    40: "historia", 41: "filosofia", 42: "geografia", 43: "geografia",
    44: "filosofia", 45: "historia",
}
DAY2 = {
    **{n: "matematica" for n in range(1, 23)},
    23: "biologia", 24: "biologia", 25: "fisica", 26: "quimica",
    27: "biologia", 28: "quimica", 29: "fisica", 30: "fisica",
    31: "quimica", 32: "biologia", 33: "biologia", 34: "quimica",
    35: "fisica", 36: "biologia", 37: "fisica", 38: "quimica",
    39: "biologia", 40: "quimica", 41: "fisica", 42: "quimica",
    43: "biologia", 44: "fisica", 45: "biologia",
}

NOMES_ARQUIVO = {
    "lingua_portuguesa": "portugues",
}


def page_blocks(page: fitz.Page):
    return sorted(page.get_text("blocks"), key=lambda b: (round(b[1], 1), b[0]))


def occurrences(doc: fitz.Document):
    found = []
    # Exclui capa/instruções e a última página de grade de respostas.
    for pi in range(1, len(doc) - 1):
        # O número pode compartilhar um bloco com cabeçalho ou continuação da
        # página anterior. A coordenada horizontal separa o marcador da questão
        # (margem esquerda) de números presentes em textos, fórmulas e imagens.
        for word in doc[pi].get_text("words"):
            m = re.fullmatch(r"(\d{1,2})\.", word[4])
            # Q23 de inglês está deslocada para a coluna direita na página 19.
            if m and (word[0] < 80 or (int(m.group(1)) == 23 and word[0] < 340)) and 1 <= int(m.group(1)) <= 45:
                found.append({"n": int(m.group(1)), "page": pi, "y": word[1]})
    found.sort(key=lambda x: (x["page"], x["y"]))
    return found


def page_lines(page: fitz.Page):
    """Agrupa palavras em linhas físicas, ignorando o número de bloco do PyMuPDF.

    O recuo pendurado das alternativas (texto embaixo de "e)") frequentemente
    cai em um bloco novo mesmo sendo a continuação visual da mesma linha, o
    que quebrava o agrupamento por block_no e cortava a última alternativa no
    meio da frase.
    """
    grouped: dict[tuple[int, int], list] = {}
    for word in page.get_text("words"):
        grouped.setdefault((word[5], word[6]), []).append(word)
    lines = [
        {
            "x0": min(w[0] for w in words),
            "y0": min(w[1] for w in words),
            "y1": max(w[3] for w in words),
            "text": " ".join(w[4] for w in words),
        }
        for words in grouped.values()
    ]
    lines.sort(key=lambda ln: ln["y0"])
    return lines


def page_content_bounds(page: fitz.Page):
    """Topo/rodapé reais de conteúdo da página.

    A altura do cabeçalho corrido ("SSA UPE ... FASE ... DIA") e a presença
    ou não de um título de seção variam de página para página, então usar
    uma constante fixa corta o início do texto em algumas páginas. Aqui o
    topo pula só a linha do cabeçalho corrido, e o rodapé pula o número de
    página isolado, quando presente.
    """
    lines = page_lines(page)
    if not lines:
        return 48.0, page.rect.height - 34
    top = lines[0]["y0"]
    if lines[0]["y1"] < 40 and len(lines) > 1:
        top = lines[1]["y0"]
    bottom = lines[-1]["y1"]
    if lines[-1]["text"].strip().isdigit() and len(lines) > 1:
        bottom = lines[-2]["y1"]
    return max(1.0, top - 2), min(page.rect.height - 1, bottom + 2)


def alternative_ends(doc: fitz.Document, occs):
    ends = []
    for i, occ in enumerate(occs):
        stop = occs[i + 1] if i + 1 < len(occs) else {"page": len(doc) - 2, "y": 790}
        candidates = []
        for pi in range(occ["page"], stop["page"] + 1):
            words = doc[pi].get_text("words")
            for w in words:
                if w[4] != "e)":
                    continue
                if pi == occ["page"] and w[1] <= occ["y"]:
                    continue
                if pi == stop["page"] and w[1] >= stop["y"]:
                    continue
                candidates.append((pi, w))
        if not candidates:
            ends.append((stop["page"], max(72, stop["y"] - 5)))
            continue
        pi, eword = candidates[-1]
        bottom = eword[3]
        page = doc[pi]
        for line in page_lines(page):
            if line["y0"] < bottom - 0.5:
                continue
            if pi == stop["page"] and line["y0"] >= stop["y"]:
                break
            if line["y0"] - bottom > 6 or line["x0"] <= 45:
                break
            bottom = line["y1"]

        # Se a alternativa terminou colada ao rodapé, ela pode continuar no
        # topo da página seguinte (quebra de página no meio do texto).
        page_bottom_margin = page.rect.height - 38
        if pi < stop["page"] and bottom >= page_bottom_margin - 20:
            next_page = doc[pi + 1]
            next_lines = [ln for ln in page_lines(next_page) if ln["y0"] > 40]
            if next_lines and next_lines[0]["x0"] > 45:
                pi += 1
                bottom = next_lines[0]["y1"]
                for line in page_lines(next_page)[1:]:
                    if pi == stop["page"] and line["y0"] >= stop["y"]:
                        break
                    if line["y0"] - bottom > 6 or line["x0"] <= 45:
                        break
                    bottom = line["y1"]
        ends.append((pi, bottom))
    return ends


def render_interval(doc, start, end, zoom=3.0):
    parts = []
    for pi in range(start[0], end[0] + 1):
        page = doc[pi]
        content_top, content_bottom = page_content_bounds(page)
        top = start[1] if pi == start[0] else content_top
        bottom = end[1] if pi == end[0] else content_bottom
        # Sem folga extra: os limites já batem exatamente no fim/início real
        # da linha anterior/seguinte. Uma folga aqui reintroduziria a mesma
        # linha (ou um fragmento dela) na imagem vizinha.
        top = max(0.0, top)
        bottom = min(page.rect.height - 1, bottom)
        if bottom <= top:
            continue
        clip = fitz.Rect(34, top, page.rect.width - 34, bottom)
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip, alpha=False)
        parts.append(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB"))
    if not parts:
        raise RuntimeError(f"Intervalo vazio: {start}..{end}")
    width = max(x.width for x in parts)
    canvas = Image.new("RGB", (width, sum(x.height for x in parts)), "white")
    y = 0
    for part in parts:
        canvas.paste(part, (0, y)); y += part.height
    return canvas


def segment_day(day, pdf):
    doc = fitz.open(pdf)
    occs = occurrences(doc)
    ends = alternative_ends(doc, occs)
    rendered = {}
    previous_end = (2, page_content_bounds(doc[2])[0])
    for occ, end in zip(occs, ends):
        # Uma ocorrência nova começa logo após a alternativa e) da anterior.
        image = render_interval(doc, previous_end, end)
        rendered.setdefault(occ["n"], []).append(image)
        previous_end = end
    return rendered


def main():
    for pdf in PDFS.values():
        data = pdf.read_bytes()
        if data[:4] != b"%PDF" or b"%%EOF" not in data[-1024:]:
            raise RuntimeError(f"PDF inválido/incompleto: {pdf}")
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for day, pdf in PDFS.items():
        grouped = segment_day(day, pdf)
        if set(grouped) != set(range(1, 46)):
            raise RuntimeError(f"Dia {day}: numeração encontrada {sorted(grouped)}")
        mapping = DAY1 if day == 1 else DAY2
        for local in range(1, 46):
            variants = grouped[local]
            width = max(x.width for x in variants)
            total_h = sum(x.height for x in variants) + 18 * (len(variants) - 1)
            image = Image.new("RGB", (width, total_h), "white")
            y = 0
            for i, variant in enumerate(variants):
                image.paste(variant, (0, y)); y += variant.height
                if i + 1 < len(variants): y += 18
            global_n = local if day == 1 else local + 45
            disc = mapping[local]
            disc_arquivo = NOMES_ARQUIVO.get(disc, disc)
            name = f"{global_n:02d}_{disc_arquivo}_ssa1_2025.png"
            image.save(OUT / name, optimize=True)
            rows.append({
                "processo_seletivo": "SSA/UPE", "fase": "SSA 1",
                "ano_processo": 2025, "dia": day, "numero_global": global_n,
                "numero_no_dia": local, "classificacao_principal": disc,
                "status_classificacao": "automatica_pendente_revisao",
                "arquivo_imagem": f"itens/{name}", "variantes_no_pdf": len(variants),
                "observacao": "Inglês e espanhol reunidos" if len(variants) > 1 else "",
            })
    with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    print(f"imagens={len(list(OUT.glob('*.png')))} metadados={len(rows)}")


if __name__ == "__main__":
    main()
