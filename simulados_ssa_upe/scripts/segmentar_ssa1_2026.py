"""Gera recortes de trabalho dos 90 itens do SSA 1 / processo 2026.

As disciplinas são uma classificação operacional automática e devem ser
revisadas. No primeiro dia, as duas versões de língua estrangeira (itens
20--23) são reunidas em uma única imagem por número.
"""
from __future__ import annotations

import csv
import io
import re
from pathlib import Path

import fitz
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "corpus/raw/ssa_upe/ssa1/processo_2026"
OUT = ROOT / "corpus/processed/ssa_upe/ssa1/processo_2026/itens"
CSV_PATH = OUT.parent / "metadados_itens.csv"

PDFS = {
    1: RAW / "202512071528_-_CADERNO_DE_PROVAS_-_SSA_1_-_1_DIA.pdf",
    2: RAW / "202512141523_-_CADERNO_DE_PROVAS_-_SSA_1_-_2_DIA.pdf",
}

# Classificação inicial para organização do corpus. A distribuição dos blocos
# é estável; a atribuição item a item nas áreas integradas continua revisável.
DAY1 = {
    1: "arte", 2: "lingua_portuguesa", 3: "lingua_portuguesa",
    4: "lingua_portuguesa", 5: "educacao_fisica",
    6: "lingua_portuguesa", 7: "lingua_portuguesa",
    8: "educacao_fisica", 9: "lingua_portuguesa", 10: "arte",
    11: "arte", 12: "lingua_portuguesa", 13: "lingua_portuguesa",
    14: "lingua_portuguesa", 15: "lingua_portuguesa", 16: "arte",
    17: "educacao_fisica", 18: "lingua_portuguesa",
    19: "lingua_portuguesa",
    **{n: "lingua_estrangeira" for n in range(20, 24)},
    24: "geografia", 25: "geografia", 26: "historia", 27: "filosofia",
    28: "geografia", 29: "filosofia", 30: "historia", 31: "geografia",
    32: "historia", 33: "historia", 34: "geografia", 35: "geografia",
    36: "filosofia", 37: "historia", 38: "historia", 39: "geografia",
    40: "historia", 41: "geografia", 42: "sociologia", 43: "filosofia",
    44: "historia", 45: "sociologia",
}
DAY2 = {
    **{n: "matematica" for n in range(1, 23)},
    23: "fisica", 24: "biologia", 25: "quimica", 26: "biologia",
    27: "biologia", 28: "fisica", 29: "fisica", 30: "biologia",
    31: "biologia", 32: "fisica", 33: "quimica", 34: "quimica",
    35: "fisica", 36: "quimica", 37: "biologia", 38: "quimica",
    39: "fisica", 40: "quimica", 41: "biologia", 42: "fisica",
    43: "biologia", 44: "fisica", 45: "biologia",
}
NOMES_ARQUIVO = {"lingua_portuguesa": "portugues"}


def occurrences(doc: fitz.Document, day: int):
    """Seleciona marcadores conforme a sequência editorial esperada.

    O filtro por sequência descarta números de tabelas/listas. O dia 1 contém
    duas sequências 20--23 (inglês e espanhol), e o marcador 32 não tem ponto.
    """
    candidates = []
    for page_index in range(1, len(doc) - 1):
        for word in doc[page_index].get_text("words"):
            token = word[4]
            match = re.fullmatch(r"(\d{1,2})\.", token)
            if day == 1 and token == "32":
                number = 32
            elif match:
                number = int(match.group(1))
            else:
                continue
            # Os marcadores das questões ficam alinhados perto da margem.
            if word[0] < 70 and 1 <= number <= 45:
                candidates.append({"n": number, "page": page_index, "y": word[1]})
    candidates.sort(key=lambda item: (item["page"], item["y"]))

    expected = (
        list(range(1, 20)) + list(range(20, 24)) * 2 + list(range(24, 46))
        if day == 1 else list(range(1, 46))
    )
    selected = []
    cursor = 0
    for number in expected:
        while cursor < len(candidates) and candidates[cursor]["n"] != number:
            cursor += 1
        if cursor == len(candidates):
            raise RuntimeError(
                f"Dia {day}: marcador {number} ausente após {len(selected)} ocorrências"
            )
        selected.append(candidates[cursor])
        cursor += 1
    return selected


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
    for index, occ in enumerate(occs):
        stop = occs[index + 1] if index + 1 < len(occs) else {
            "page": len(doc) - 2, "y": 790
        }
        candidates = []
        for page_index in range(occ["page"], stop["page"] + 1):
            for word in doc[page_index].get_text("words"):
                if word[4].lower() != "e)":
                    continue
                if page_index == occ["page"] and word[1] <= occ["y"]:
                    continue
                if page_index == stop["page"] and word[1] >= stop["y"]:
                    continue
                candidates.append((page_index, word))
        if not candidates:
            ends.append((stop["page"], max(72, stop["y"] - 5)))
            continue
        page_index, e_word = candidates[-1]
        bottom = e_word[3]
        page = doc[page_index]
        for line in page_lines(page):
            if line["y0"] < bottom - 0.5:
                continue
            if page_index == stop["page"] and line["y0"] >= stop["y"]:
                break
            if line["y0"] - bottom > 6 or line["x0"] <= 45:
                break
            bottom = line["y1"]

        # Se a alternativa terminou colada ao rodapé, ela pode continuar no
        # topo da página seguinte (quebra de página no meio do texto).
        page_bottom_margin = page.rect.height - 38
        if page_index < stop["page"] and bottom >= page_bottom_margin - 20:
            next_page = doc[page_index + 1]
            next_lines = [ln for ln in page_lines(next_page) if ln["y0"] > 40]
            if next_lines and next_lines[0]["x0"] > 45:
                page_index += 1
                bottom = next_lines[0]["y1"]
                for line in page_lines(next_page)[1:]:
                    if page_index == stop["page"] and line["y0"] >= stop["y"]:
                        break
                    if line["y0"] - bottom > 6 or line["x0"] <= 45:
                        break
                    bottom = line["y1"]
        ends.append((page_index, bottom))
    return ends


def render_interval(doc, start, end, zoom=3.0):
    parts = []
    for page_index in range(start[0], end[0] + 1):
        page = doc[page_index]
        content_top, content_bottom = page_content_bounds(page)
        top = start[1] if page_index == start[0] else content_top
        bottom = end[1] if page_index == end[0] else content_bottom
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
    width = max(part.width for part in parts)
    canvas = Image.new("RGB", (width, sum(part.height for part in parts)), "white")
    y = 0
    for part in parts:
        canvas.paste(part, (0, y))
        y += part.height
    return canvas


def segment_day(day, pdf):
    with fitz.open(pdf) as doc:
        occs = occurrences(doc, day)
        ends = alternative_ends(doc, occs)
        rendered = {}
        previous_end = (2, page_content_bounds(doc[2])[0])
        for occ, end in zip(occs, ends):
            rendered.setdefault(occ["n"], []).append(
                render_interval(doc, previous_end, end)
            )
            previous_end = end
    return rendered


def main():
    for pdf in PDFS.values():
        data = pdf.read_bytes()
        if data[:4] != b"%PDF" or b"%%EOF" not in data[-1024:]:
            raise RuntimeError(f"PDF inválido/incompleto: {pdf}")
    OUT.mkdir(parents=True, exist_ok=True)
    # Evita sobras com siglas/classificações antigas em reexecuções.
    for old_image in OUT.glob("*.png"):
        old_image.unlink()
    rows = []
    for day, pdf in PDFS.items():
        grouped = segment_day(day, pdf)
        if set(grouped) != set(range(1, 46)):
            raise RuntimeError(f"Dia {day}: numeração encontrada {sorted(grouped)}")
        mapping = DAY1 if day == 1 else DAY2
        for local in range(1, 46):
            variants = grouped[local]
            width = max(image.width for image in variants)
            total_height = sum(image.height for image in variants) + 18 * (len(variants) - 1)
            image = Image.new("RGB", (width, total_height), "white")
            y = 0
            for variant_index, variant in enumerate(variants):
                image.paste(variant, (0, y))
                y += variant.height
                if variant_index + 1 < len(variants):
                    y += 18
            global_number = local if day == 1 else local + 45
            discipline = mapping[local]
            file_discipline = NOMES_ARQUIVO.get(discipline, discipline)
            name = f"{global_number:02d}_{file_discipline}_ssa1_2026.png"
            image.save(OUT / name, optimize=True)
            rows.append({
                "processo_seletivo": "SSA/UPE", "fase": "SSA 1",
                "ano_processo": 2026, "dia": day,
                "numero_global": global_number, "numero_no_dia": local,
                "classificacao_principal": discipline,
                "status_classificacao": "automatica_pendente_revisao",
                "arquivo_imagem": f"itens/{name}",
                "variantes_no_pdf": len(variants),
                "observacao": "Inglês e espanhol reunidos" if len(variants) > 1 else "",
            })
    with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    images = list(OUT.glob("*.png"))
    if len(images) != 90 or len(rows) != 90:
        raise RuntimeError(f"Saída inválida: imagens={len(images)} metadados={len(rows)}")
    print(f"imagens={len(images)} metadados={len(rows)}")


if __name__ == "__main__":
    main()
