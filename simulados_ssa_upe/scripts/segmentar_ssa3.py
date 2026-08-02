#!/usr/bin/env python3
"""Segmenta os espelhos SSA3 2025/2026 em uma imagem por posição oficial.

Formato vigente:
  Dia 1: Q1..45 (Q18..23 aparecem em Inglês e Espanhol no mesmo caderno).
  Dia 2: Q1..50, convertidas para as posições globais Q46..95.

O detector trabalha em coordenadas da página. Usa a camada de texto quando ela
existe e EasyOCR nas páginas rasterizadas. Âncoras confirmadas visualmente podem
ser registradas em ``MANUAL_ANCHORS``; elas têm precedência e tornam o processo
reprodutível mesmo quando o OCR varia entre máquinas.
"""
from __future__ import annotations

import argparse
import csv
import re
from dataclasses import dataclass
from pathlib import Path

import fitz
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
PROVAS = ROOT / "corpus/provas_oficiais/SSA3"
CLASSIF = ROOT / "corpus/processed/ssa_upe/ssa3/classificacao_raiox_ssa3.csv"

ZOOM = 3.0
OCR_ZOOM = 2.25
LEFT_MARGIN_PT = 72
CROP_X0_PT = 20
CROP_X1_PAD_PT = 18
HEADER_FLOOR_PT = 36
SAFE_MARGIN_PT = 11
FOOTER_RE = re.compile(r"SSA\s*UPE|3.?\s*FASE|\bDIA\b", re.I)

_OCR_READER = None


# Chave: (ano, dia, rótulo). O rótulo é "18i"/"18e" no trecho bilíngue.
# Valor: (índice zero-based da página no PDF, y do topo do número em pontos).
# O diagnóstico de OCR é deliberadamente preservado em processed/diagnosticos.
MANUAL_ANCHORS: dict[tuple[str, int, str], tuple[int, float]] = {
    # 2025 dia 1: confirmadas visualmente em 2026-07-31 (17 âncoras que o
    # OCR/extração de texto não achou — ver corpus/processed/.../diagnosticos).
    ("2025", 1, "12"): (12, 349.0),
    ("2025", 1, "13"): (12, 609.0),
    ("2025", 1, "18i"): (17, 47.5),
    ("2025", 1, "19i"): (17, 218.5),
    ("2025", 1, "20i"): (17, 448.5),
    ("2025", 1, "21i"): (17, 560.0),
    ("2025", 1, "22i"): (18, 457.5),
    ("2025", 1, "21e"): (21, 47.5),
    ("2025", 1, "22e"): (21, 148.0),
    ("2025", 1, "23e"): (21, 251.5),
    ("2025", 1, "29"): (24, 47.5),
    ("2025", 1, "30"): (24, 363.5),
    ("2025", 1, "31"): (25, 47.5),
    ("2025", 1, "32"): (25, 324.0),
    ("2025", 1, "34"): (26, 47.5),
    ("2025", 1, "35"): (26, 309.0),
    ("2025", 1, "36"): (26, 507.5),
}


@dataclass(frozen=True)
class Candidate:
    number: int
    page: int
    y: float
    x: float
    source: str
    text: str
    confidence: float | None = None


@dataclass(frozen=True)
class Anchor:
    label: str
    number: int
    page: int
    y: float
    source: str


def ocr_reader():
    global _OCR_READER
    if _OCR_READER is None:
        import easyocr

        _OCR_READER = easyocr.Reader(["pt", "en"], gpu=False, verbose=False)
    return _OCR_READER


def load_materia() -> dict[tuple[str, int], tuple[str, str]]:
    if not CLASSIF.exists():
        raise FileNotFoundError(
            f"Classificação ausente: {CLASSIF}. Rode gerar_classificacao_raiox_ssa3.py."
        )
    result: dict[tuple[str, int], tuple[str, str]] = {}
    with CLASSIF.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            result[(row["ano"], int(row["numero_global"]))] = (
                row["materia"],
                row["materia_slug"],
            )
    return result


def expected_sequence(day: int) -> list[tuple[str, int]]:
    if day == 1:
        return (
            [(str(number), number) for number in range(1, 18)]
            + [(f"{number}i", number) for number in range(18, 24)]
            + [(f"{number}e", number) for number in range(18, 24)]
            + [(str(number), number) for number in range(24, 46)]
        )
    return [(str(number), number) for number in range(1, 51)]


def text_candidates(page: fitz.Page, page_index: int, day: int) -> list[Candidate]:
    upper = 45 if day == 1 else 50
    result: list[Candidate] = []
    for word in page.get_text("words"):
        token = word[4].strip()
        match = re.fullmatch(r"(\d{1,2})[.)]", token)
        if not match or word[0] > LEFT_MARGIN_PT:
            continue
        number = int(match.group(1))
        if 1 <= number <= upper:
            result.append(Candidate(number, page_index, word[1], word[0], "texto", token))
    return result


def ocr_cache_path(year: str, day: int, page_index: int) -> Path:
    folder = ROOT / (
        f"corpus/processed/ssa_upe/ssa3/processo_{year}/diagnosticos/"
        f"ocr_dia{day}"
    )
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"pagina_{page_index + 1:02d}.csv"


def ocr_page(
    page: fitz.Page, year: str, day: int, page_index: int
) -> list[dict[str, object]]:
    """Executa ou relê o OCR completo de uma página, preservando o resultado."""
    import numpy as np

    cache = ocr_cache_path(year, day, page_index)
    if cache.exists():
        with cache.open(encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))

    pix = page.get_pixmap(matrix=fitz.Matrix(OCR_ZOOM, OCR_ZOOM), alpha=False)
    image = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    result: list[dict[str, object]] = []
    for box, raw_text, confidence in ocr_reader().readtext(
        image,
        detail=1,
        paragraph=False,
        width_ths=0.9,
        mag_ratio=1.0,
    ):
        x = min(point[0] for point in box) / OCR_ZOOM
        y = min(point[1] for point in box) / OCR_ZOOM
        x1 = max(point[0] for point in box) / OCR_ZOOM
        y1 = max(point[1] for point in box) / OCR_ZOOM
        result.append({
            "pagina_pdf": page_index + 1,
            "pagina_indice": page_index,
            "x0_pt": round(x, 3),
            "y0_pt": round(y, 3),
            "x1_pt": round(x1, 3),
            "y1_pt": round(y1, 3),
            "confianca": round(float(confidence), 6),
            "texto": raw_text.strip(),
        })
    fields = [
        "pagina_pdf", "pagina_indice", "x0_pt", "y0_pt", "x1_pt", "y1_pt",
        "confianca", "texto",
    ]
    with cache.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result)
    return result


def ocr_candidates(
    page: fitz.Page, year: str, page_index: int, day: int
) -> list[Candidate]:
    """Filtra do OCR completo os prefixos de linha na margem esquerda."""
    upper = 45 if day == 1 else 50
    result: list[Candidate] = []
    for raw in ocr_page(page, year, day, page_index):
        confidence = float(raw["confianca"])
        if confidence < 0.20:
            continue
        x = float(raw["x0_pt"])
        y = float(raw["y0_pt"])
        if x > LEFT_MARGIN_PT:
            continue
        text = str(raw["texto"]).strip()
        match = re.match(r"^[\[(]?\s*(\d{1,2})\s*[.)](?:\s|$)", text)
        if not match:
            continue
        number = int(match.group(1))
        if 1 <= number <= upper:
            result.append(
                Candidate(number, page_index, y, x, "ocr", text, float(confidence))
            )
    return result


def scan_candidates(
    doc: fitz.Document, year: str, day: int, use_ocr: bool
) -> list[Candidate]:
    result: list[Candidate] = []
    for page_index, page in enumerate(doc):
        text_hits = text_candidates(page, page_index, day)
        result.extend(text_hits)
        needs_ocr = use_ocr and len(page.get_text().strip()) < 40
        if needs_ocr:
            print(f"OCR página {page_index + 1}/{len(doc)}", flush=True)
            result.extend(ocr_candidates(page, year, page_index, day))
    return sorted(result, key=lambda item: (item.page, item.y, item.x))


def assign_labels(
    candidates: list[Candidate], year: str, day: int
) -> tuple[list[Anchor], list[str]]:
    """Casa candidatos à sequência da prova, tolerando lacunas para diagnóstico."""
    sequence = expected_sequence(day)
    automatic: dict[str, Anchor] = {}
    sequence_index = 0
    for candidate in candidates:
        match_index = None
        for index in range(sequence_index, len(sequence)):
            if sequence[index][1] == candidate.number:
                match_index = index
                break
        if match_index is None:
            continue
        # Saltos muito grandes quase sempre são números internos, não questões.
        if match_index - sequence_index > 8:
            continue
        label, number = sequence[match_index]
        automatic[label] = Anchor(label, number, candidate.page, candidate.y, candidate.source)
        sequence_index = match_index + 1

    for label, number in sequence:
        manual = MANUAL_ANCHORS.get((year, day, label))
        if manual is not None:
            page_index, y_estimate = manual
            y = max(HEADER_FLOOR_PT, y_estimate - SAFE_MARGIN_PT)
            automatic[label] = Anchor(label, number, page_index, y, "manual")

    order = {label: index for index, (label, _) in enumerate(sequence)}
    anchors = sorted(automatic.values(), key=lambda item: order[item.label])
    missing = [label for label, _ in sequence if label not in automatic]

    # A ordem de leitura é um invariante: sem ela, um recorte atravessaria para trás.
    positions = [(item.page, item.y) for item in anchors]
    if positions != sorted(positions):
        raise RuntimeError(f"âncoras fora de ordem em {year} dia {day}: {anchors}")
    return anchors, missing


def diagnostic_paths(year: str, day: int) -> tuple[Path, Path]:
    folder = ROOT / f"corpus/processed/ssa_upe/ssa3/processo_{year}/diagnosticos"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"candidatos_dia{day}.csv", folder / f"ancoras_dia{day}.csv"


def write_diagnostics(
    year: str,
    day: int,
    candidates: list[Candidate],
    anchors: list[Anchor],
    missing: list[str],
) -> None:
    candidate_path, anchor_path = diagnostic_paths(year, day)
    with candidate_path.open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["numero", "pagina_pdf", "pagina_indice", "x_pt", "y_pt", "fonte", "confianca", "texto"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for item in candidates:
            writer.writerow({
                "numero": item.number,
                "pagina_pdf": item.page + 1,
                "pagina_indice": item.page,
                "x_pt": round(item.x, 2),
                "y_pt": round(item.y, 2),
                "fonte": item.source,
                "confianca": "" if item.confidence is None else round(item.confidence, 4),
                "texto": item.text,
            })
    with anchor_path.open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["rotulo", "numero", "pagina_pdf", "pagina_indice", "y_pt", "fonte", "status"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for item in anchors:
            writer.writerow({
                "rotulo": item.label,
                "numero": item.number,
                "pagina_pdf": item.page + 1,
                "pagina_indice": item.page,
                "y_pt": round(item.y, 2),
                "fonte": item.source,
                "status": "detectada",
            })
        expected = dict(expected_sequence(day))
        for label in missing:
            writer.writerow({
                "rotulo": label,
                "numero": expected[label],
                "pagina_pdf": "",
                "pagina_indice": "",
                "y_pt": "",
                "fonte": "",
                "status": "FALTA_ANCORA_MANUAL",
            })
    print(f"diagnóstico: {candidate_path}", flush=True)
    print(f"âncoras: {anchor_path}; faltam={missing or 'nenhuma'}", flush=True)


def content_bounds_pt(page: fitz.Page) -> tuple[float, float]:
    grouped: dict[tuple[int, int], list[tuple]] = {}
    for word in page.get_text("words"):
        grouped.setdefault((word[5], word[6]), []).append(word)
    lines = []
    for words in grouped.values():
        lines.append((
            min(word[1] for word in words),
            max(word[3] for word in words),
            " ".join(word[4] for word in words).strip(),
        ))
    lines.sort()
    if not lines:
        return HEADER_FLOOR_PT, page.rect.height - 30
    top = lines[0][0]
    if lines[0][1] < HEADER_FLOOR_PT and len(lines) > 1:
        top = lines[1][0]
    bottom = None
    for low, high, text in reversed(lines):
        if text.isdigit() or FOOTER_RE.search(text):
            continue
        bottom = high
        break
    if bottom is None:
        bottom = page.rect.height - 30
    return max(1.0, top - 3), min(page.rect.height - 1, bottom + 3)


def render_page(page: fitz.Page) -> Image.Image:
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def crop_region(
    doc: fitz.Document,
    rendered: dict[int, Image.Image],
    start: tuple[int, float],
    end: tuple[int, float],
) -> Image.Image | None:
    start_page, start_y = start
    end_page, end_y = end
    parts: list[Image.Image] = []
    for page_index in range(start_page, end_page + 1):
        content_top, content_bottom = content_bounds_pt(doc[page_index])
        top = start_y if page_index == start_page else content_top
        bottom = end_y if page_index == end_page else content_bottom
        top = max(0.0, top)
        bottom = min(doc[page_index].rect.height, bottom)
        if bottom - top < 4:
            # content_bounds_pt só enxerga texto extraível; em página onde o
            # conteúdo real (enunciado/imagem) não tem camada de texto, ela
            # subestima a extensão e cortaria o recorte fora do lugar. Cai
            # para a extensão bruta da página como resguardo.
            top = start_y if page_index == start_page else HEADER_FLOOR_PT
            bottom = end_y if page_index == end_page else (doc[page_index].rect.height - 30)
            top = max(0.0, top)
            bottom = min(doc[page_index].rect.height, bottom)
            if bottom - top < 4:
                continue
        image = rendered[page_index]
        box = (
            int(CROP_X0_PT * ZOOM),
            int(top * ZOOM),
            int(image.width - CROP_X1_PAD_PT * ZOOM),
            int(bottom * ZOOM),
        )
        parts.append(image.crop(box))
    if not parts:
        return None
    width = max(part.width for part in parts)
    canvas = Image.new("RGB", (width, sum(part.height for part in parts)), "white")
    cursor = 0
    for part in parts:
        canvas.paste(part, (0, cursor))
        cursor += part.height
    return canvas


def stack(images: list[Image.Image | None], gap: int = 18) -> Image.Image | None:
    available = [image for image in images if image is not None]
    if not available:
        return None
    width = max(image.width for image in available)
    height = sum(image.height for image in available) + gap * (len(available) - 1)
    canvas = Image.new("RGB", (width, height), "white")
    cursor = 0
    for index, image in enumerate(available):
        canvas.paste(image, (0, cursor))
        cursor += image.height
        if index + 1 < len(available):
            cursor += gap
    return canvas


def segment_day(
    year: str,
    day: int,
    use_ocr: bool,
    diagnostics_only: bool = False,
) -> list[dict[str, object]]:
    pdf = PROVAS / year / f"SSA3_{year}_Prova_Dia{day}.pdf"
    doc = fitz.open(pdf)
    candidates = scan_candidates(doc, year, day, use_ocr)
    anchors, missing = assign_labels(candidates, year, day)
    write_diagnostics(year, day, candidates, anchors, missing)
    if diagnostics_only:
        return []
    if missing:
        raise RuntimeError(
            f"{year} dia {day}: faltam âncoras {missing}; registre-as em MANUAL_ANCHORS."
        )

    page_indexes = {anchor.page for anchor in anchors}
    rendered = {page_index: render_page(doc[page_index]) for page_index in page_indexes}
    # Itens que atravessam página precisam das páginas intermediárias.
    for page_index in range(min(page_indexes), max(page_indexes) + 1):
        rendered.setdefault(page_index, render_page(doc[page_index]))

    regions: list[tuple[Anchor, tuple[int, float], tuple[int, float]]] = []
    for index, anchor in enumerate(anchors):
        if index + 1 < len(anchors):
            next_anchor = anchors[index + 1]
            end = (next_anchor.page, next_anchor.y)
        else:
            end = (anchor.page, content_bounds_pt(doc[anchor.page])[1])
        regions.append((anchor, (anchor.page, anchor.y), end))

    grouped: dict[int, list[tuple[str, Image.Image | None, str]]] = {}
    for anchor, start, end in regions:
        global_number = anchor.number if day == 1 else anchor.number + 45
        grouped.setdefault(global_number, []).append(
            (anchor.label, crop_region(doc, rendered, start, end), anchor.source)
        )

    materia = load_materia()
    output_dir = ROOT / f"corpus/processed/ssa_upe/ssa3/processo_{year}/itens"
    output_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for global_number in sorted(grouped):
        variants = grouped[global_number]
        image = stack([variant[1] for variant in variants])
        material, material_slug = materia[(year, global_number)]
        filename = f"{global_number:02d}_{material_slug}_ssa3_{year}.png"
        if image is None:
            raise RuntimeError(f"recorte vazio: {year} dia {day} Q{global_number}")
        image.save(output_dir / filename, optimize=True)
        sources = sorted({variant[2] for variant in variants})
        rows.append({
            "processo_seletivo": "SSA/UPE",
            "fase": "SSA 3",
            "ano_processo": year,
            "dia": day,
            "numero_global": global_number,
            "numero_no_dia": global_number if day == 1 else global_number - 45,
            "materia": material,
            "materia_slug": material_slug,
            "status_classificacao": "raiox_curado_area_conferida",
            "fonte_ancora": "+".join(sources),
            "arquivo_imagem": f"itens/{filename}",
            "variantes_no_pdf": len(variants),
            "observacao": "Inglês+Espanhol" if len(variants) > 1 else "",
        })

    expected_global = set(range(1, 46)) if day == 1 else set(range(46, 96))
    if set(grouped) != expected_global:
        raise RuntimeError(
            f"{year} dia {day}: faltam={sorted(expected_global-set(grouped))}; "
            f"sobram={sorted(set(grouped)-expected_global)}"
        )
    metadata_path = output_dir.parent / f"metadados_dia{day}.csv"
    with metadata_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{year} dia {day}: {len(rows)} recortes -> {output_dir}", flush=True)
    return rows


def consolidate_metadata(year: str) -> None:
    folder = ROOT / f"corpus/processed/ssa_upe/ssa3/processo_{year}"
    rows: list[dict[str, str]] = []
    for day in (1, 2):
        path = folder / f"metadados_dia{day}.csv"
        if path.exists():
            with path.open(encoding="utf-8-sig", newline="") as handle:
                rows.extend(csv.DictReader(handle))
    if not rows:
        return
    rows.sort(key=lambda row: int(row["numero_global"]))
    path = folder / "metadados_itens.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"metadados consolidados: {path} ({len(rows)} linhas)", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ano", action="append", choices=("2025", "2026"), dest="anos")
    parser.add_argument("--dia", action="append", type=int, choices=(1, 2), dest="dias")
    parser.add_argument("--ocr", action="store_true", help="usa OCR nas páginas sem texto")
    parser.add_argument(
        "--somente-diagnostico",
        action="store_true",
        help="salva candidatos/âncoras sem exigir a sequência completa nem recortar",
    )
    parser.add_argument(
        "--somente-consolidar",
        action="store_true",
        help="recria metadados_itens.csv a partir dos dois metadados de dia",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    years = args.anos or ["2025", "2026"]
    days = args.dias or [1, 2]
    if args.somente_consolidar:
        for year in years:
            consolidate_metadata(year)
        return
    for year in years:
        for day in days:
            segment_day(year, day, use_ocr=args.ocr, diagnostics_only=args.somente_diagnostico)
        consolidate_metadata(year)


if __name__ == "__main__":
    main()
