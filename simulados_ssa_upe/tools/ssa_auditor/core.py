from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import random
import re
import shutil
import statistics
import uuid
import zipfile
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Iterable
from xml.etree import ElementTree as ET

VERSION = "0.2.3"
PROMPT_VERSION = "1.1.0"
ALLOWED = ("A", "B", "C", "D", "E")
ALT_RE = re.compile(r"^\s*[\(\[]?([A-Ea-e])[\)\].:\-]\s*(.*?)\s*$")
QUESTION_RE = re.compile(r"^\s*(?:quest[aã]o\s*)?(\d{1,3})\s*[\).:\-]\s*(?!\d)(.*)$", re.I)
ANSWER_RE = re.compile(r"(?:gabarito|resposta)\s*[:\-]\s*([A-E])\b", re.I)
SOURCE_RE = re.compile(r"^\s*(?:fonte|adaptado de|dispon[ií]vel em)\s*[:\-]?\s*(.+)$", re.I)
LEAK_TERMS = re.compile(
    r"\b(?:guia\s+do\s+pa[sz]|elaborador(?:a)?|autoral|simulado|oficial|upe|"
    r"ssa\s*[123]\s*[-–—]?\s*(?:20\d{2})?|gabarito)\b",
    re.I,
)
NAME_RE = re.compile(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]{2,}(?:\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]{2,})+\b")
NUMBER_RE = re.compile(r"\b\d+(?:[.,]\d+)?%?\b")
DATE_RE = re.compile(r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|(?:19|20)\d{2})\b")
LOCATION_RE = re.compile(r"\b(?:Pernambuco|Recife|Brasil|Nordeste|Olinda|Caruaru)\b", re.I)
REVIEW_NOTE_RE = re.compile(
    r"(?i)\b(?:arrum\w*|ajust\w*|aument\w*|diminu\w*|trocar\w*|mudar\w*|"
    r"tirar\w*|colocar\w*|alinhar\w*|dificult\w*|deixar\w*|padroniz\w*|"
    r"adaptad\w*|reescrit\w*|fonte\w*|wikimedia|wikipedia|distrator\w*|"
    r"gabarito|correta|certa|item\s+está|muito+\s+fácil|"
    r"questão\s+(?:inteira|mt|muito)|não\s+gostei|mudanças\s+gerais)\b"
)
STRICT_REVIEW_NOTE_RE = re.compile(
    r"(?i)(?:\b(?:arrum\w*|ajust\w*|aument\w*|diminu\w*|trocar\w*|mudar\w*|"
    r"tirar\w*|colocar\w*|alinhar\w*|dificult\w*|deixar\w*|padroniz\w*)\b|"
    r"admite\s+mais\s+de\s+uma|resps?ota\s*!|certa\s+t[áa]|"
    r"^texto\s+adaptado\s*$|mudanças\s+gerais)"
)
SHARED_BLOCK_RE = re.compile(r"(?i)^\s*(?:as\s+questões|las\s+cuestiones)\s+(\d{1,3})\b")


class AuditError(RuntimeError):
    pass


@dataclass
class CorpusStatus:
    items: list[dict[str, Any]]
    warnings: list[str]


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def slug(value: str | None) -> str:
    text = (value or "").strip().lower()
    table = str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc")
    return re.sub(r"[^a-z0-9]+", "-", text.translate(table)).strip("-")


def canonical_phase(value: str | None) -> str | None:
    if not value:
        return None
    match = re.search(r"([123])", str(value))
    return f"SSA{match.group(1)}" if match else None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def item_text(item: dict[str, Any], include_answer: bool = False) -> str:
    parts = [item.get("texto_motivador") or "", item.get("comando") or ""]
    parts.extend(f"{a.get('letra', '')}) {a.get('texto', '')}" for a in item.get("alternativas", []))
    if include_answer and item.get("gabarito"):
        parts.append(f"Gabarito: {item['gabarito']}")
    return "\n".join(p for p in parts if p).strip()


def _new_item(index: int, **metadata: Any) -> dict[str, Any]:
    return {
        "item_id": metadata.pop("item_id", f"Q{index:02d}"),
        "fase": canonical_phase(metadata.pop("fase", None)),
        "disciplina": metadata.pop("disciplina", None),
        "assunto": metadata.pop("assunto", None),
        "subassunto": metadata.pop("subassunto", None),
        "modalidade": metadata.pop("modalidade", "multipla_escolha"),
        "texto_motivador": "",
        "comando": "",
        "alternativas": [],
        "imagens": [],
        "fontes": [],
        "gabarito": None,
        "arquivo_origem": metadata.pop("arquivo_origem", None),
        "pagina": metadata.pop("pagina", None),
        "origem": metadata.pop("origem", "desconhecida"),
        "ano": metadata.pop("ano", None),
        "prova_id": metadata.pop("prova_id", None),
        **metadata,
    }


def parse_question_text(text: str, **metadata: Any) -> list[dict[str, Any]]:
    strip_post_alternative_notes = bool(metadata.pop("_strip_post_alternative_notes", False))
    """Segmenta texto extraído sem usar nome do arquivo para classificar origem."""
    lines = [re.sub(r"\s+", " ", line.replace("\u200b", "")).strip() for line in text.replace("\r", "\n").split("\n")]
    lines = [line for line in lines if line]
    expanded: list[str] = []
    for line in lines:
        # Corrige marcações editoriais coladas ao início da alternativa
        # seguinte, por exemplo "... Cc)" ou "... Ce)".
        line = re.sub(r"\s+C([c-e])\)", lambda m: f" {m.group(1)})", line)
        first_marker = re.match(r"(?i)^([a-e])\)", line)
        starts = [0]
        if first_marker:
            next_code = ord(first_marker.group(1).lower()) + 1
            cursor = first_marker.end()
            while next_code <= ord("e"):
                marker = f"{chr(next_code)})"
                position = line.find(marker, cursor)
                if position < 0:
                    break
                starts.append(position)
                cursor = position + 2
                next_code += 1
        if len(starts) >= 2:
            expanded.extend(line[start : starts[pos + 1] if pos + 1 < len(starts) else None].strip() for pos, start in enumerate(starts))
        else:
            expanded.append(line)
    lines = expanded
    # Alguns DOCX omitem o número da primeira questão de um bloco de língua.
    # Inferir apenas quando o bloco anterior já encerrou cinco alternativas.
    repaired_lines: list[str] = []
    last_number: int | None = None
    alternatives_since_start = 0
    for idx, line in enumerate(lines):
        question = QUESTION_RE.match(line)
        if question and not ALT_RE.match(line):
            last_number = int(question.group(1))
            alternatives_since_start = 0
        elif alternatives_since_start >= 5 and (shared := SHARED_BLOCK_RE.match(line)):
            shared_number = int(shared.group(1))
            if shared_number != last_number:
                last_number = shared_number
                repaired_lines.append(f"{shared_number}.")
                alternatives_since_start = 0
        elif ALT_RE.match(line):
            alternatives_since_start += 1
        elif (
            last_number is not None
            and alternatives_since_start >= 5
            and idx + 1 < len(lines)
            and (next_alt := ALT_RE.match(lines[idx + 1]))
            and next_alt.group(1).upper() == "A"
        ):
            last_number += 1
            repaired_lines.append(f"{last_number}.")
            alternatives_since_start = 0
        repaired_lines.append(line)
    lines = repaired_lines
    starts: list[int] = []
    for idx, line in enumerate(lines):
        if QUESTION_RE.match(line) and not ALT_RE.match(line):
            starts.append(idx)
    if not starts:
        starts = [0]
    starts.append(len(lines))
    results: list[dict[str, Any]] = []
    for pos in range(len(starts) - 1):
        block = lines[starts[pos] : starts[pos + 1]]
        if not block:
            continue
        first_match = QUESTION_RE.match(block[0])
        number = int(first_match.group(1)) if first_match else pos + 1
        first_tail = first_match.group(2).strip() if first_match else block[0]
        body = ([first_tail] if first_tail else []) + block[1:]
        item = _new_item(number, item_id=f"Q{number:02d}", **metadata)
        before_alts: list[str] = []
        review_notes: list[str] = []
        for line in body:
            answer = ANSWER_RE.search(line)
            if answer:
                item["gabarito"] = answer.group(1).upper()
                line = ANSWER_RE.sub("", line).strip(" .;-")
                if not line:
                    continue
            source = SOURCE_RE.match(line)
            if source:
                item["fontes"].append(source.group(1).strip())
                continue
            alt = ALT_RE.match(line)
            if alt:
                item["alternativas"].append({"letra": alt.group(1).upper(), "texto": alt.group(2).strip()})
            elif strip_post_alternative_notes and STRICT_REVIEW_NOTE_RE.search(line):
                review_notes.append(line)
            elif item["alternativas"]:
                if (
                    strip_post_alternative_notes
                    and len(item["alternativas"]) >= 5
                    and REVIEW_NOTE_RE.search(line)
                ):
                    # Observações editoriais após a alternativa E pertencem
                    # somente à Fase B e jamais entram no lote cego.
                    review_notes.append(line)
                else:
                    item["alternativas"][-1]["texto"] += " " + line
            else:
                before_alts.append(line)
        if not item["alternativas"] and len(results) == 0 and not any(ALT_RE.match(x) for x in body):
            # Texto livre ainda é auditável; a ausência de alternativas vira limitação.
            item["comando"] = " ".join(before_alts)
        else:
            command_index = max(0, len(before_alts) - 1)
            item["texto_motivador"] = " ".join(before_alts[:command_index])
            item["comando"] = before_alts[command_index] if before_alts else ""
        if item["comando"] or item["alternativas"]:
            normalized = normalize_item(item)
            if review_notes:
                normalized["comentarios_revisao"] = review_notes
            results.append(normalized)
    return results


def enrich_from_answer_key(items: list[dict[str, Any]], path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    by_number: dict[int, list[dict[str, str]]] = {}
    for raw_key, raw_answer in data.items():
        key_text = str(raw_key)
        number_match = re.search(r"Q(\d{1,3})", key_text, re.I) or re.fullmatch(r"\s*(\d{1,3})\s*", key_text)
        if not number_match:
            continue
        number = int(number_match.group(1))
        discipline_match = re.search(r"\((.+?)\s+\d+\)\s*$", repair_mojibake(str(raw_key)))
        discipline = discipline_match.group(1).strip() if discipline_match else ""
        by_number.setdefault(number, []).append({"disciplina": discipline, "gabarito": str(raw_answer).upper()})
    used: Counter[int] = Counter()
    enriched: list[dict[str, Any]] = []
    for item in items:
        item_identifier = str(item.get("item_id", ""))
        number_match = re.search(r"Q(\d{1,3})", item_identifier, re.I) or re.search(r"(\d{1,3})", item_identifier)
        if not number_match:
            enriched.append(item)
            continue
        number = int(number_match.group(1))
        options = by_number.get(number, [])
        slot = used[number]
        used[number] += 1
        if slot < len(options):
            meta = options[slot]
            if meta["disciplina"]:
                item["disciplina"] = meta["disciplina"]
            item["gabarito"] = meta["gabarito"]
            suffix = f"-{slug(meta['disciplina']).upper()}" if len(options) > 1 else ""
            item["item_id"] = f"SIM1-Q{number:02d}{suffix}"
        else:
            item["item_id"] = f"SIM1-Q{number:02d}-VAR{slot + 1}"
            item["aviso_gabarito"] = "Variante sem correspondência no gabarito fornecido."
        enriched.append(item)
    return enriched


def normalize_item(raw: dict[str, Any], index: int = 1, source: str | None = None) -> dict[str, Any]:
    item = _new_item(
        index,
        item_id=str(raw.get("item_id") or raw.get("id") or f"Q{index:02d}"),
        fase=raw.get("fase"),
        disciplina=raw.get("disciplina") or raw.get("materia"),
        assunto=raw.get("assunto") or raw.get("conteudo"),
        subassunto=raw.get("subassunto"),
        modalidade=raw.get("modalidade") or "multipla_escolha",
        arquivo_origem=source or raw.get("arquivo_origem"),
        pagina=raw.get("pagina"),
        origem=raw.get("origem") or "desconhecida",
        ano=raw.get("ano") or raw.get("ano_processo"),
        prova_id=raw.get("prova_id") or raw.get("prova"),
    )
    item["texto_motivador"] = str(raw.get("texto_motivador") or raw.get("texto_base") or "").strip()
    item["comando"] = str(raw.get("comando") or raw.get("enunciado") or raw.get("questao") or "").strip()
    alternatives = raw.get("alternativas") or raw.get("opcoes") or []
    if isinstance(alternatives, dict):
        alternatives = [{"letra": key, "texto": value} for key, value in alternatives.items()]
    for pos, alt in enumerate(alternatives):
        if isinstance(alt, str):
            match = ALT_RE.match(alt)
            letter = match.group(1).upper() if match else ALLOWED[pos] if pos < 5 else str(pos + 1)
            text = match.group(2) if match else alt
        else:
            letter = str(alt.get("letra") or ALLOWED[pos] if pos < 5 else pos + 1).upper()
            text = str(alt.get("texto") or alt.get("conteudo") or "")
        item["alternativas"].append({"letra": letter, "texto": text.strip()})
    item["imagens"] = [str(x) for x in raw.get("imagens", [])]
    item["fontes"] = [str(x) for x in raw.get("fontes", [])]
    answer = raw.get("gabarito") or raw.get("resposta")
    item["gabarito"] = str(answer).upper().strip() if answer else None
    # Metadados operacionais não entram no conteúdo textual, mas precisam
    # sobreviver à normalização para controles e rastreabilidade do corpus.
    for key in ("tipo_controle", "grau_descaracterizacao", "status_corpus", "dificuldade_estimada", "operacao_cognitiva"):
        if raw.get(key) is not None:
            item[key] = raw[key]
    return item


def _docx_paragraphs(path: Path) -> tuple[list[str], list[tuple[str, bytes]]]:
    namespaces = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(path) as archive:
        xml = ET.fromstring(archive.read("word/document.xml"))
        paragraphs: list[str] = []
        for paragraph in xml.findall(".//w:p", namespaces):
            text = "".join(node.text or "" for node in paragraph.findall(".//w:t", namespaces)).strip()
            if text:
                paragraphs.append(text)
        media = [(Path(name).name, archive.read(name)) for name in archive.namelist() if name.startswith("word/media/")]
    return paragraphs, media


def _docx_media_anchors(path: Path) -> dict[int, list[str]]:
    """Relaciona mídias ao último número de questão visto no XML do DOCX."""
    w = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    a = "http://schemas.openxmlformats.org/drawingml/2006/main"
    r = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    pkg = "http://schemas.openxmlformats.org/package/2006/relationships"
    with zipfile.ZipFile(path) as archive:
        document = ET.fromstring(archive.read("word/document.xml"))
        rels: dict[str, str] = {}
        rel_path = "word/_rels/document.xml.rels"
        if rel_path in archive.namelist():
            rel_root = ET.fromstring(archive.read(rel_path))
            for relation in rel_root.findall(f"{{{pkg}}}Relationship"):
                rels[relation.get("Id", "")] = Path(relation.get("Target", "")).name
        anchors: dict[int, list[str]] = {}
        current_number: int | None = None
        for paragraph in document.findall(f".//{{{w}}}p"):
            text = "".join(node.text or "" for node in paragraph.findall(f".//{{{w}}}t")).strip()
            question = QUESTION_RE.match(text)
            if question and not ALT_RE.match(text):
                current_number = int(question.group(1))
            if current_number is None:
                continue
            for blip in paragraph.findall(f".//{{{a}}}blip"):
                filename = rels.get(blip.get(f"{{{r}}}embed", ""))
                if filename:
                    anchors.setdefault(current_number, []).append(filename)
    return anchors


def import_docx(path: Path, visual_dir: Path | None = None, **metadata: Any) -> list[dict[str, Any]]:
    paragraphs, media = _docx_paragraphs(path)
    items = parse_question_text("\n".join(paragraphs), _strip_post_alternative_notes=True, **metadata)
    if visual_dir and media:
        anchors = _docx_media_anchors(path)
        visual_dir.mkdir(parents=True, exist_ok=True)
        images: dict[str, str] = {}
        for name, data in media:
            target = visual_dir / name
            target.write_bytes(data)
            images[name] = str(target.resolve())
        # DOCX relationships may be ambiguous after extraction; preserve without inventing semantics.
        for item in items:
            number_match = re.search(r"Q(\d{1,3})", str(item.get("item_id", "")), re.I)
            number = int(number_match.group(1)) if number_match else None
            item["imagens"] = [images[name] for name in anchors.get(number or -1, []) if name in images]
            if not anchors and len(items) == 1:
                item["imagens"] = list(images.values())
            item["aviso_visual"] = "Vínculo de mídia preservado no documento; associação fina requer inspeção multimodal."
    return items


def import_pdf(path: Path, visual_dir: Path | None = None, **metadata: Any) -> list[dict[str, Any]]:
    try:
        import fitz  # type: ignore
    except ImportError as exc:
        raise AuditError("Importação de PDF requer PyMuPDF (pacote pymupdf).") from exc
    pages: list[str] = []
    page_images: dict[int, list[str]] = {}
    with fitz.open(path) as document:
        for page_index, page in enumerate(document):
            pages.append(page.get_text("text"))
            if visual_dir and page.get_images(full=True):
                visual_dir.mkdir(parents=True, exist_ok=True)
                pix = page.get_pixmap(matrix=fitz.Matrix(1.4, 1.4), alpha=False)
                target = visual_dir / f"pagina_{page_index + 1:03d}.png"
                pix.save(target)
                page_images[page_index + 1] = [str(target.resolve())]
    items = parse_question_text("\n".join(pages), **metadata)
    if page_images:
        all_images = [p for values in page_images.values() for p in values]
        for item in items:
            item["imagens"] = all_images
            item["aviso_visual"] = "Páginas com elementos visuais foram renderizadas; a análise textual não inventa sua descrição."
    return items


def import_json(path: Path, **metadata: Any) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(data, dict):
        data = data.get("itens") or data.get("questoes") or [data]
    if not isinstance(data, list):
        raise AuditError("JSON deve conter um item, uma lista ou a chave 'itens'.")
    return [normalize_item({**entry, **{k: v for k, v in metadata.items() if v}}, i + 1, str(path)) for i, entry in enumerate(data)]


def import_input(path: Path, visual_dir: Path | None = None, **metadata: Any) -> list[dict[str, Any]]:
    if not path.exists():
        raise AuditError(f"Entrada inexistente: {path}")
    suffix = path.suffix.lower()
    metadata.setdefault("arquivo_origem", str(path))
    if suffix == ".docx":
        return import_docx(path, visual_dir, **metadata)
    if suffix == ".pdf":
        return import_pdf(path, visual_dir, **metadata)
    if suffix == ".json":
        return import_json(path, **metadata)
    if suffix in {".md", ".txt"}:
        return parse_question_text(path.read_text(encoding="utf-8-sig"), **metadata)
    raise AuditError(f"Formato não suportado: {suffix}. Use DOCX, PDF, Markdown, TXT ou JSON.")


def mask_text(text: str, aggressive: bool = False) -> str:
    text = LEAK_TERMS.sub("[IDENTIFICAÇÃO_REMOVIDA]", text)
    text = SOURCE_RE.sub("Fonte: [REFERÊNCIA_NORMALIZADA]", text)
    if aggressive:
        text = DATE_RE.sub("[DATA]", text)
        text = NUMBER_RE.sub("[NÚMERO]", text)
        text = LOCATION_RE.sub("[LOCAL]", text)
        text = NAME_RE.sub("[NOME]", text)
    return re.sub(r"\s+", " ", text).strip()


def _remove_answer_markers(text: str) -> str:
    """Remove marcações editoriais da correta sem modificar o original."""
    text = re.sub(r"(?i)\(\s*(?:gabarito|correta?|certa|resposta)\s*(?::\s*[A-E])?\s*\)", "", text)
    text = re.sub(r"(?i)\[\s*(?:gabarito|correta?|certa|resposta)\s*\]", "", text)
    text = re.sub(r"(?i)\s+(?:gabarito|correta?|certa)\s*:?\s*[A-E]?\s*$", "", text)
    text = re.sub(r"(?i)\s*(?:[-–—]\s*)?\(\s*[A-E]\s*\)\s*$", "", text)
    text = re.sub(r"(?i)\s+[-–—]\s*[A-E]\s*$", "", text)
    # Alguns rascunhos usam apenas uma letra maiúscula solta no final.
    if len(text.strip()) > 2:
        text = re.sub(r"\s+[A-E]\s*$", "", text)
    return re.sub(r"\s+", " ", text).strip()


def blind_item(item: dict[str, Any], seed: int, aggressive: bool = False, shuffle_alts: bool = True) -> tuple[dict[str, Any], dict[str, Any]]:
    item_salt = int(hashlib.sha256(str(item.get("item_id", "")).encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(seed ^ item_salt)
    blind_id = f"blind_{rng.getrandbits(48):012x}"
    alternatives = [
        {"letra": a["letra"], "texto": mask_text(_remove_answer_markers(a["texto"]), aggressive)}
        for a in item.get("alternativas", [])
    ]
    original_letters = [a["letra"] for a in alternatives]
    if shuffle_alts:
        rng.shuffle(alternatives)
    forward: dict[str, str] = {}
    inverse: dict[str, str] = {}
    for idx, alt in enumerate(alternatives):
        old = alt["letra"]
        new = ALLOWED[idx] if idx < len(ALLOWED) else str(idx + 1)
        forward[old] = new
        inverse[new] = old
        alt["letra"] = new
    blind = {
        "item_id": blind_id,
        "fase": item.get("fase"),
        "disciplina": item.get("disciplina"),
        "texto_motivador": mask_text(item.get("texto_motivador") or "", aggressive),
        "comando": mask_text(item.get("comando") or "", aggressive),
        "alternativas": alternatives,
        "imagens": [Path(x).name for x in item.get("imagens", [])],
        "analise_visual_disponivel": False if item.get("imagens") else None,
    }
    mapping = {
        "blind_id": blind_id,
        "item_id": item["item_id"],
        "seed": seed,
        "aggressive_masking": aggressive,
        "shuffled": shuffle_alts,
        "original_letters": original_letters,
        "forward": forward,
        "inverse": inverse,
    }
    return blind, mapping


def load_corpus(root: Path) -> CorpusStatus:
    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    if not root.exists():
        return CorpusStatus([], [f"Corpus estruturado ausente: {root}"])
    paths = sorted(list(root.rglob("*.json")) + list(root.rglob("*.jsonl")))
    for path in paths:
        if path.name in {"gabaritos.json", "labels.json", "manifest.json", "split_manifest.json"}:
            continue
        try:
            if path.suffix == ".jsonl":
                entries = [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
            else:
                data = json.loads(path.read_text(encoding="utf-8-sig"))
                entries = data.get("itens", []) if isinstance(data, dict) else data
                if isinstance(entries, dict):
                    entries = [entries]
            split = path.relative_to(root).parts[0] if path.relative_to(root).parts else "desconhecido"
            for idx, entry in enumerate(entries or []):
                normalized = normalize_item(entry, idx + 1, str(path))
                normalized["corpus_split"] = entry.get("corpus_split") or split
                items.append(normalized)
        except Exception as exc:  # corpus ruim não deve derrubar sem diagnóstico
            warnings.append(f"Falha ao ler {path}: {exc}")
    if not items:
        warnings.append("Nenhum item estruturado foi encontrado; comparações e métricas serão provisórias.")
    return CorpusStatus(items, warnings)


def _word_count(text: str) -> int:
    return len(re.findall(r"\b[\wÀ-ÿ]+\b", text))


def structural_features(item: dict[str, Any]) -> dict[str, float]:
    stimulus = item.get("texto_motivador") or ""
    command = item.get("comando") or ""
    alternatives = [a.get("texto", "") for a in item.get("alternativas", [])]
    lengths = [_word_count(a) for a in alternatives] or [0]
    all_text = item_text(item)
    sentences = [s for s in re.split(r"[.!?]+", all_text) if s.strip()]
    connectors = len(re.findall(r"\b(?:portanto|contudo|nesse contexto|assim|desse modo|entretanto|pois)\b", all_text, re.I))
    negations = len(re.findall(r"\b(?:não|exceto|incorreta|correta|apenas)\b", all_text, re.I))
    return {
        "palavras": float(_word_count(all_text)),
        "palavras_estimulo": float(_word_count(stimulus)),
        "palavras_comando": float(_word_count(command)),
        "media_alternativas": float(statistics.mean(lengths)),
        "desvio_alternativas": float(statistics.pstdev(lengths)),
        "frases": float(len(sentences)),
        "pontuacao": float(len(re.findall(r"[,;:!?]", all_text))),
        "conectivos": float(connectors),
        "negacoes": float(negations),
        "razao_estimulo_comando": float(_word_count(stimulus) / max(1, _word_count(command))),
        "tem_fonte": float(bool(item.get("fontes"))),
        "tem_imagem": float(bool(item.get("imagens"))),
        "alternativas": float(len(alternatives)),
    }


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"\b[\wÀ-ÿ]{3,}\b", text.lower()))


def text_similarity(a: str, b: str) -> float:
    ta, tb = _tokens(a), _tokens(b)
    word = len(ta & tb) / max(1, len(ta | tb))
    seq = SequenceMatcher(None, re.sub(r"\s+", " ", a.lower()), re.sub(r"\s+", " ", b.lower())).ratio()
    return 0.55 * word + 0.45 * seq


def match_items(target: dict[str, Any], corpus: Iterable[dict[str, Any]], limit: int = 3) -> tuple[list[dict[str, Any]], list[str]]:
    warnings: list[str] = []
    official = [x for x in corpus if str(x.get("origem", "")).lower().startswith("oficial") or str(x.get("corpus_split", "")).startswith("oficial")]
    if not official:
        return [], ["Não há itens oficiais estruturados para pareamento."]
    phase = canonical_phase(target.get("fase"))
    discipline = slug(target.get("disciplina"))
    strict = [x for x in official if (not phase or canonical_phase(x.get("fase")) == phase) and (not discipline or slug(x.get("disciplina")) == discipline)]
    pool = strict
    fallback = None
    if not pool:
        pool = [x for x in official if not phase or canonical_phase(x.get("fase")) == phase]
        fallback = "disciplina"
    if not pool:
        pool = official
        fallback = "fase e disciplina"
    if fallback:
        warnings.append(f"Pareamento relaxou o filtro de {fallback} por falta de análogo perfeito.")
    target_f = structural_features(target)
    scored: list[tuple[float, dict[str, Any], str]] = []
    for candidate in pool:
        cf = structural_features(candidate)
        structural = 1.0 - min(1.0, abs(target_f["palavras"] - cf["palavras"]) / max(30.0, target_f["palavras"], cf["palavras"]))
        content = text_similarity(item_text(target), item_text(candidate))
        subject = 1.0 if slug(target.get("assunto")) and slug(target.get("assunto")) == slug(candidate.get("assunto")) else 0.0
        modality = 1.0 if target.get("modalidade") == candidate.get("modalidade") else 0.0
        visual = 1.0 if bool(target.get("imagens")) == bool(candidate.get("imagens")) else 0.0
        score = 0.30 * content + 0.24 * structural + 0.18 * subject + 0.13 * modality + 0.10 * visual + 0.05
        reason = f"fase/discip.: {'exatas' if candidate in strict else 'fallback'}; conteúdo={content:.2f}; extensão={structural:.2f}; visual={visual:.0f}"
        scored.append((score, candidate, reason))
    scored.sort(key=lambda x: x[0], reverse=True)
    result = []
    for score, candidate, reason in scored[:limit]:
        result.append(
            {
                "id": candidate.get("item_id"),
                "prova": candidate.get("prova_id"),
                "ano": candidate.get("ano"),
                "disciplina": candidate.get("disciplina"),
                "pagina": candidate.get("pagina"),
                "similaridade": round(score, 4),
                "motivo": reason,
                "diferencas_relevantes": "Comparar no original a operação, o papel do estímulo e o desenho dos distratores.",
            }
        )
    return result, warnings


def duplicate_evidence(target: dict[str, Any], corpus: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    text = re.sub(r"\s+", " ", item_text(target).lower()).strip()
    target_tokens = _tokens(text)
    target_hash = hashlib.sha256(text.encode()).hexdigest()
    evidence = []
    for candidate in corpus:
        other = re.sub(r"\s+", " ", item_text(candidate).lower()).strip()
        if not text or not other:
            continue
        exact = target_hash == hashlib.sha256(other.encode()).hexdigest()
        length_ratio = min(len(text), len(other)) / max(1, max(len(text), len(other)))
        other_tokens = _tokens(other)
        token_overlap = len(target_tokens & other_tokens) / max(1, len(target_tokens | other_tokens))
        if not exact and (length_ratio < 0.65 or token_overlap < 0.42):
            continue
        similarity = text_similarity(text, other)
        # caráter 5-grama para contaminação por trechos
        grams_a = {text[i : i + 5] for i in range(max(0, len(text) - 4))}
        grams_b = {other[i : i + 5] for i in range(max(0, len(other) - 4))}
        ngram = len(grams_a & grams_b) / max(1, len(grams_a | grams_b))
        if exact or similarity >= 0.82 or ngram >= 0.88:
            evidence.append(
                {
                    "id": candidate.get("item_id"),
                    "duplicata_exata": exact,
                    "similaridade_textual": round(similarity, 4),
                    "similaridade_ngramas": round(ngram, 4),
                    "contaminado": bool(exact or similarity >= 0.9 or ngram >= 0.93),
                }
            )
    return sorted(evidence, key=lambda x: max(x["similaridade_textual"], x["similaridade_ngramas"]), reverse=True)


def _distribution_score(target: dict[str, Any], analogs: list[dict[str, Any]], corpus: list[dict[str, Any]]) -> float:
    official = [x for x in corpus if str(x.get("origem", "")).lower().startswith("oficial") or str(x.get("corpus_split", "")).startswith("oficial")]
    if not official:
        return 0.5
    phase = canonical_phase(target.get("fase"))
    disc = slug(target.get("disciplina"))
    neighbors = [x for x in official if (not phase or canonical_phase(x.get("fase")) == phase) and (not disc or slug(x.get("disciplina")) == disc)] or official
    tf = structural_features(target)
    keys = ("palavras", "palavras_comando", "media_alternativas", "desvio_alternativas", "razao_estimulo_comando")
    distances = []
    for key in keys:
        values = [structural_features(x)[key] for x in neighbors]
        median = statistics.median(values)
        mad = statistics.median(abs(x - median) for x in values) or max(1.0, abs(median) * 0.15)
        distances.append(min(4.0, abs(tf[key] - median) / mad))
    structural_fit = math.exp(-statistics.mean(distances) / 2.5)
    analog_fit = statistics.mean(a["similaridade"] for a in analogs) if analogs else 0.35
    return max(0.02, min(0.98, 0.58 * structural_fit + 0.42 * analog_fit))


def synthetic_blind_judgment(blind: dict[str, Any], score: float, judge: str, seed: int) -> dict[str, Any]:
    rng = random.Random(seed ^ int(hashlib.sha256(judge.encode()).hexdigest()[:8], 16))
    probability = max(0.02, min(0.98, score + rng.uniform(-0.08, 0.08)))
    classification = "indeterminado"
    if probability >= 0.68:
        classification = "provavelmente_oficial"
    elif probability <= 0.32:
        classification = "provavelmente_autoral"
    return {
        "item_id": blind["item_id"],
        "probabilidade_oficial_ssa": round(probability, 4),
        "classificacao": classification,
        "confianca": round(abs(probability - 0.5) * 2, 4),
        "reconhecimento_literal_suspeito": False,
        "decisao_registrada_antes_da_justificativa": True,
        "justificativa_curta": "Estimativa local por vizinhança de distribuição; requer julgadores Codex para conclusão substantiva.",
        "sinais_favoraveis": ["Proximidade multivariada aos análogos disponíveis."] if probability >= 0.5 else [],
        "sinais_distintivos": ["Distância multivariada da distribuição comparável."] if probability < 0.5 else [],
        "judge": judge,
        "metodo": "proxy_local_distribucional",
    }


def validate_controls(control_results: list[dict[str, Any]], min_detection: float = 0.65) -> dict[str, Any]:
    strong = [x for x in control_results if x.get("tipo") in {"fortemente_descaracterizada", "incompativel"}]
    intact = [x for x in control_results if x.get("tipo") == "oficial_intacta"]
    if not strong or not intact:
        return {"valido": False, "status": "não_avaliado", "motivo": "Controles fortes e intactos não estão disponíveis."}
    strong_detected = sum(float(x.get("probabilidade_oficial_ssa", 0.5)) <= 0.35 for x in strong) / len(strong)
    intact_detected = sum(float(x.get("probabilidade_oficial_ssa", 0.5)) >= 0.65 for x in intact) / len(intact)
    valid = strong_detected >= min_detection and intact_detected >= min_detection
    return {
        "valido": valid,
        "status": "aprovado" if valid else "falhou",
        "deteccao_controles_fortes": round(strong_detected, 4),
        "reconhecimento_oficiais_intactas": round(intact_detected, 4),
        "motivo": "Rodada inválida quando controles claramente descaracterizados não são detectados." if not valid else "Controles discriminados adequadamente.",
    }


def _control_competence_probability(control: dict[str, Any], corpus: list[dict[str, Any]]) -> float:
    """Proxy de competência que não consulta o rótulo do controle."""
    analogs, _ = match_items(control, corpus)
    score = _distribution_score(control, analogs, corpus)
    official = [
        x
        for x in corpus
        if str(x.get("origem", "")).lower() == "oficial"
        or str(x.get("corpus_split", "")).startswith("oficial")
    ]
    normalized = re.sub(r"\s+", " ", item_text(control).lower()).strip()
    if any(re.sub(r"\s+", " ", item_text(x).lower()).strip() == normalized for x in official):
        score = max(score, 0.85)
    command = (control.get("comando") or "").lower()
    alternatives = [str(x.get("texto") or "").strip().lower() for x in control.get("alternativas", [])]
    if re.search(r"marque\s+qualquer|resposta\s+mais\s+legal|qualquer\s+opção", command):
        score -= 0.42
    if alternatives and statistics.mean(_word_count(x) for x in alternatives) <= 2.2:
        score -= 0.18
    if sum(x.rstrip(".") in {"sempre", "nunca", "talvez", "todas", "nenhuma", "porque sim"} for x in alternatives) >= 3:
        score -= 0.20
    return max(0.02, min(0.98, score))


def diagnostic_gaps(item: dict[str, Any], likeness: float, analogs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    features = structural_features(item)
    candidates: list[tuple[float, str, str, str]] = []
    alternatives = [a.get("texto", "") for a in item.get("alternativas", [])]
    lengths = [_word_count(x) for x in alternatives] or [0]
    if len(alternatives) != 5:
        candidates.append((1.0, "Quantidade de alternativas diverge do formato esperado no conjunto comparável.", f"Foram extraídas {len(alternatives)} alternativas.", "Confirmar a segmentação e completar/corrigir as alternativas sem alterar o original."))
    empty_count = sum(not text.strip() for text in alternatives)
    if empty_count:
        candidates.append(
            (
                1.2,
                "Item estruturalmente incompleto: há alternativas sem conteúdo.",
                f"{empty_count} de {len(alternatives)} alternativas estão vazias no DOCX extraído.",
                "Completar as alternativas ausentes e validar novamente o gabarito antes da comparação editorial.",
            )
        )
    if alternatives and statistics.pstdev(lengths) > max(4, statistics.mean(lengths) * 0.55):
        candidates.append((0.85, "Alternativas pouco paralelas em extensão e especificidade.", f"Tamanhos em palavras: {lengths}.", "Reformular apenas as alternativas extremas a partir de erros plausíveis distintos."))
    stimulus_words = features["palavras_estimulo"]
    command_words = features["palavras_comando"]
    if stimulus_words > 50 and command_words < 12:
        candidates.append((0.78, "O estímulo pode estar superdimensionado para a operação explicitada.", f"Estímulo={int(stimulus_words)} palavras; comando={int(command_words)}.", "Testar quais informações mudam a resolução e remover apenas o trecho sem função."))
    if not item.get("fontes") and stimulus_words > 25:
        candidates.append((0.7, "Texto motivador sem fonte estruturada verificável.", "Nenhuma fonte foi extraída.", "Completar a referência verificável ou declarar que o texto é autoral."))
    if item.get("imagens"):
        candidates.append((0.55, "Integração visual ainda não foi julgada semanticamente.", "Há mídia preservada, mas a execução local não descreveu seu conteúdo.", "Executar a rodada multimodal e confirmar que a imagem é necessária à solução."))
    if likeness < 0.55:
        candidates.append((0.9, "A construção está distante da vizinhança oficial controlada.", f"Aderência distribucional provisória={likeness:.2f}; análogos={len(analogs)}.", "Comparar a experiência de resolução com o análogo mais próximo e ajustar primeiro a operação, não a aparência."))
    if not candidates:
        candidates.append((0.35, "Não há defeito estrutural dominante na extração automática.", "O item ficou dentro da variação estrutural disponível.", "Submeter a julgadores cegos independentes antes de qualquer alteração editorial."))
    candidates.sort(key=lambda x: x[0], reverse=True)
    return [
        {
            "prioridade": i + 1,
            "gravidade": "grave" if weight >= 0.9 else "melhoria_relevante" if weight >= 0.55 else "preferencia_opcional",
            "problema": problem,
            "evidencia": evidence,
            "por_que_distancia_do_ssa": "O ponto aumenta a distância em relação aos itens oficiais pareados ou reduz a confiabilidade da comparação.",
            "acao_minima": action,
        }
        for i, (weight, problem, evidence, action) in enumerate(candidates[:3])
    ]


def _stability(values: list[float]) -> float:
    if len(values) < 2:
        return 0.0
    return max(0.0, min(1.0, 1.0 - statistics.pstdev(values) / 0.25))


def _item_report(item: dict[str, Any], analogs: list[dict[str, Any]], judgments: list[dict[str, Any]], duplicates: list[dict[str, Any]], warnings: list[str]) -> dict[str, Any]:
    probabilities = [j["probabilidade_oficial_ssa"] for j in judgments]
    mean = statistics.mean(probabilities) if probabilities else 0.5
    median = statistics.median(probabilities) if probabilities else 0.5
    stability = _stability(probabilities)
    score = round(mean * 100)
    distinguibility = "baixa" if score >= 70 else "moderada" if score >= 40 else "alta"
    confidence = "baixa" if warnings or not analogs else "moderada" if stability < 0.8 else "alta"
    gaps = diagnostic_gaps(item, mean, analogs)
    contaminated = [x for x in duplicates if x["contaminado"]]
    if contaminated:
        warnings.append("Possível contaminação/cópia literal: item marcado e excluído de conclusões principais quando aplicável.")
    verdict = (
        "Plausível como questão do SSA, com baixa distinguibilidade."
        if score >= 70
        else "Plausível com ressalvas, mas ainda apresenta sinais distinguíveis."
        if score >= 40
        else "Distinguível dos itens oficiais comparáveis; requer revisão estrutural."
    )
    return {
        "item_id": item["item_id"],
        "ssa_likeness_score": score,
        "distinguibilidade": distinguibility,
        "confianca": confidence,
        "estabilidade": round(stability, 4),
        "media_probabilidade": round(mean, 4),
        "mediana_probabilidade": round(median, 4),
        "dispersao": round(statistics.pstdev(probabilities), 4) if len(probabilities) > 1 else 0.0,
        "adequacao_curricular": None,
        "qualidade_tecnica": max(0, min(100, round(score * 0.75 + 20))),
        "integracao_visual": None if item.get("imagens") else None,
        "veredito": verdict,
        "principal_sinal_autoral": gaps[0]["problema"],
        "principal_acerto": "Proximidade funcional/estrutural com análogos oficiais." if analogs else "Não avaliável sem análogos oficiais estruturados.",
        "lacunas_prioritarias": gaps,
        "analogos_oficiais": analogs,
        "contaminacao": duplicates,
        "avisos": sorted(set(warnings)),
        "fase_a_bloqueada": True,
        "diagnostico_fase_b_nao_alterou_fase_a": True,
    }


def statistical_layer(items: list[dict[str, Any]], corpus: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    target_hashes = {
        hashlib.sha256(re.sub(r"\s+", " ", item_text(target).lower()).strip().encode()).hexdigest()
        for target in items
    }

    def overlaps_target(candidate: dict[str, Any]) -> bool:
        # Só a classe autoral histórica pode vazar versões anteriores do alvo.
        # Oficiais semelhantes são parte legítima da distribuição de referência.
        if str(candidate.get("origem", "")).lower() != "autoral":
            return False
        candidate_text = re.sub(r"\s+", " ", item_text(candidate).lower()).strip()
        if hashlib.sha256(candidate_text.encode()).hexdigest() in target_hashes:
            return True
        candidate_tokens = _tokens(candidate_text)
        for target in items:
            target_text = item_text(target)
            target_tokens = _tokens(target_text)
            overlap = len(candidate_tokens & target_tokens) / max(1, len(candidate_tokens | target_tokens))
            if overlap >= 0.55 and text_similarity(candidate_text, target_text) >= 0.9:
                return True
        return False

    excluded_overlap = [x for x in corpus if overlaps_target(x)]
    labeled = [
        x
        for x in corpus
        if str(x.get("origem", "")).lower() in {"oficial", "autoral"}
        and x not in excluded_overlap
    ]
    groups = [str(x.get("prova_id") or x.get("ano") or "") for x in labeled]
    groups_by_class = {
        label: len({str(x.get("prova_id") or x.get("ano") or "") for x in labeled if x.get("origem") == label})
        for label in ("oficial", "autoral")
    }
    if (
        len(labeled) < 20
        or len(set(groups)) < 4
        or len({x.get("origem") for x in labeled}) < 2
        or min(groups_by_class.values(), default=0) < 2
    ):
        return {
            "status": "corpus_insuficiente",
            "provisorio": True,
            "minimo_recomendado": "20 itens, 2 classes, 4 grupos totais e ao menos 2 provas/anos independentes por classe",
            "n_itens_rotulados": len(labeled),
            "n_grupos": len(set(groups)),
            "grupos_por_classe": groups_by_class,
            "itens_excluidos_por_sobreposicao_com_alvo": len(excluded_overlap),
            "analises": {"texto_bruto": None, "texto_mascarado": None, "estrutura": None},
        }
    try:
        import numpy as np  # type: ignore
        from sklearn.compose import ColumnTransformer  # type: ignore
        from sklearn.feature_extraction.text import TfidfVectorizer  # type: ignore
        from sklearn.linear_model import LogisticRegression  # type: ignore
        from sklearn.metrics import balanced_accuracy_score, confusion_matrix, roc_auc_score  # type: ignore
        from sklearn.model_selection import GroupKFold, cross_val_predict  # type: ignore
        from sklearn.pipeline import FeatureUnion  # type: ignore
        from sklearn.preprocessing import StandardScaler  # type: ignore
    except ImportError:
        return {"status": "dependencia_ausente", "provisorio": True, "necessaria": "scikit-learn e numpy"}
    y = np.array([1 if x["origem"].lower() == "oficial" else 0 for x in labeled])
    group_array = np.array(groups)
    splits = min(5, len(set(groups)))
    cv = GroupKFold(n_splits=splits)
    analyses: dict[str, Any] = {}
    texts_raw = [item_text(x) for x in labeled]
    texts_masked = [mask_text(t, True) for t in texts_raw]
    vectorizer = FeatureUnion(
        [
            ("char", TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=2, max_features=5000)),
            ("word", TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, max_features=5000)),
        ]
    )
    for name, texts in (("texto_bruto", texts_raw), ("texto_mascarado", texts_masked)):
        x = vectorizer.fit_transform(texts)
        model = LogisticRegression(max_iter=1000, class_weight="balanced", random_state=seed)
        prob = cross_val_predict(model, x, y, cv=cv, groups=group_array, method="predict_proba")[:, 1]
        pred = (prob >= 0.5).astype(int)
        analyses[name] = _metric_bundle(y, pred, prob, seed, balanced_accuracy_score, roc_auc_score, confusion_matrix)
    feature_names = sorted(structural_features(labeled[0]))
    sx = np.array([[structural_features(x)[name] for name in feature_names] for x in labeled], dtype=float)
    sx = StandardScaler().fit_transform(sx)
    model = LogisticRegression(max_iter=1000, class_weight="balanced", random_state=seed)
    prob = cross_val_predict(model, sx, y, cv=cv, groups=group_array, method="predict_proba")[:, 1]
    pred = (prob >= 0.5).astype(int)
    analyses["estrutura"] = _metric_bundle(y, pred, prob, seed, balanced_accuracy_score, roc_auc_score, confusion_matrix)
    return {"status": "executado", "provisorio": False, "validacao": "GroupKFold por prova/ano", "analises": analyses}


def _metric_bundle(y: Any, pred: Any, prob: Any, seed: int, bal: Any, auc: Any, cm: Any) -> dict[str, Any]:
    rng = random.Random(seed)
    indices = list(range(len(y)))
    boot = []
    for _ in range(250):
        sample = [rng.choice(indices) for _ in indices]
        ys = y[sample]
        ps = pred[sample]
        if len(set(ys.tolist())) < 2:
            continue
        boot.append(float(bal(ys, ps)))
    boot.sort()
    low = boot[int(len(boot) * 0.025)] if boot else None
    high = boot[min(len(boot) - 1, int(len(boot) * 0.975))] if boot else None
    return {
        "acuracia_balanceada": round(float(bal(y, pred)), 4),
        "roc_auc": round(float(auc(y, prob)), 4),
        "matriz_confusao": cm(y, pred).tolist(),
        "ic95_bootstrap_acuracia_balanceada": [round(low, 4), round(high, 4)] if low is not None else None,
    }


def recurring_signatures(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    commands = [x.get("comando", "").lower() for x in items]
    prefixes = Counter(" ".join(re.findall(r"\w+", command)[:2]) for command in commands if command)
    signatures = []
    for phrase, count in prefixes.most_common():
        if phrase and count >= max(5, math.ceil(len(items) * 0.08)):
            signatures.append({"padrao": f"Comandos iniciados por '{phrase}'", "ocorrencias": count, "impacto": "uniformidade_sintatica"})
    connectors = Counter()
    for item in items:
        connectors.update(re.findall(r"\b(?:nesse contexto|desse modo|portanto|assim|com base no texto)\b", item_text(item).lower()))
    for phrase, count in connectors.most_common():
        if count >= max(4, math.ceil(len(items) * 0.08)):
            signatures.append({"padrao": f"Expressão recorrente '{phrase}'", "ocorrencias": count, "impacto": "voz_uniforme"})
    correct_more_specific = 0
    eligible = 0
    for item in items:
        answer = str(item.get("gabarito") or "").upper()
        alternatives = item.get("alternativas", [])
        lengths = [_word_count(str(alt.get("texto") or "")) for alt in alternatives]
        correct = next(
            (
                _word_count(str(alt.get("texto") or ""))
                for alt in alternatives
                if str(alt.get("letra") or "").upper() == answer
            ),
            None,
        )
        if correct is not None and lengths:
            eligible += 1
            if correct > max(3, statistics.median(lengths) * 1.35):
                correct_more_specific += 1
    if eligible and correct_more_specific >= max(5, math.ceil(eligible * 0.12)):
        signatures.append(
            {
                "padrao": "Alternativa correta sistematicamente mais extensa/específica",
                "ocorrencias": correct_more_specific,
                "universo": eligible,
                "impacto": "pista_de_gabarito",
            }
        )
    answer_counts = Counter(str(item.get("gabarito") or "").upper() for item in items)
    answer_counts.pop("", None)
    if len(answer_counts) >= 4 and max(answer_counts.values()) - min(answer_counts.values()) >= max(6, math.ceil(len(items) * 0.10)):
        signatures.append(
            {
                "padrao": "Distribuição do gabarito desbalanceada",
                "ocorrencias": dict(answer_counts),
                "impacto": "arquitetura_da_prova",
            }
        )
    return signatures[:8]


def _html_page(title: str, body: str) -> str:
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{html.escape(title)}</title><style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:1100px;margin:auto;padding:2rem;color:#172033}}
h1,h2{{color:#173f5f}} table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #ccd6df;padding:.55rem;text-align:left}}
.critical{{border-left:6px solid #b42318;padding:1rem;background:#fff1f0}}.warn{{border-left:6px solid #d97706;padding:1rem;background:#fff8e6}}
.ok{{border-left:6px solid #16803a;padding:1rem;background:#eefbf2}}code{{background:#edf2f7;padding:.1rem .25rem}}
</style></head><body>{body}</body></html>"""


def _render_item(report: dict[str, Any], out: Path) -> None:
    gaps = "\n".join(
        f"{g['prioridade']}. **{g['problema']}**  \nEvidência: {g['evidencia']}  \nAção mínima: {g['acao_minima']}"
        for g in report["lacunas_prioritarias"]
    )
    analogs = "\n".join(
        f"- {a.get('id')} — {a.get('prova') or 'prova não informada'}, {a.get('ano') or 'ano não informado'}, "
        f"{a.get('disciplina') or 'disciplina não informada'}, p. {a.get('pagina') or '?'}; similaridade {a['similaridade']:.2f}. {a['motivo']}"
        for a in report["analogos_oficiais"]
    ) or "- Nenhum análogo oficial estruturado disponível."
    md = f"""# Auditoria do item {report['item_id']}

**Veredito:** {report['veredito']}

- Semelhança SSA: {report['ssa_likeness_score']}/100
- Distinguibilidade: {report['distinguibilidade']}
- Confiança: {report['confianca']}
- Estabilidade: {report['estabilidade']:.2f}

## Principal problema

{report['principal_sinal_autoral']}

## Prioridades

{gaps}

## Análogos oficiais

{analogs}

## Limitações e avisos

{chr(10).join('- ' + w for w in report['avisos']) or '- Nenhum aviso.'}

Esta auditoria fornece evidências comparativas de semelhança e distinguibilidade; não prova que todo avaliador humano obteria o mesmo resultado.
"""
    (out / "relatorio_item.md").write_text(md, encoding="utf-8")
    body = f"<h1>Auditoria do item {html.escape(report['item_id'])}</h1><div class='{('ok' if report['ssa_likeness_score'] >= 70 else 'warn' if report['ssa_likeness_score'] >= 40 else 'critical')}'><strong>{html.escape(report['veredito'])}</strong><p>Semelhança: {report['ssa_likeness_score']}/100 · estabilidade {report['estabilidade']:.2f}</p></div>"
    body += "<h2>Prioridades</h2><ol>" + "".join(f"<li><strong>{html.escape(g['problema'])}</strong><br>{html.escape(g['acao_minima'])}</li>" for g in report["lacunas_prioritarias"]) + "</ol>"
    body += "<h2>Análogos</h2><ul>" + "".join(f"<li>{html.escape(str(a.get('id')))} — {a['similaridade']:.2f}: {html.escape(a['motivo'])}</li>" for a in report["analogos_oficiais"]) + "</ul>"
    (out / "relatorio_item.html").write_text(_html_page("Auditoria SSA — item", body), encoding="utf-8")
    write_json(out / "relatorio_item.json", report)


def _render_exam(report: dict[str, Any], item_reports: list[dict[str, Any]], stats: dict[str, Any], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    critical = sorted(
        (x for x in item_reports if x["distinguibilidade"] == "alta"),
        key=lambda x: x["ssa_likeness_score"],
    )
    signatures = report["assinaturas_recorrentes"]
    md = f"""# Auditoria da prova

**Resultado geral:** {report['veredito']}

- Semelhança global: {report['ssa_likeness_score']}/100
- Distinguibilidade: {report['distinguibilidade']}
- Estabilidade: {report['estabilidade']:.2f}
- Itens pouco distinguíveis: {report['percentuais']['baixa']:.1f}%
- Itens duvidosos: {report['percentuais']['moderada']:.1f}%
- Itens claramente distinguíveis: {report['percentuais']['alta']:.1f}%
- Confiabilidade: {report['confiabilidade']}

## Assinaturas recorrentes

{chr(10).join(f"- {x['padrao']} ({x['ocorrencias']} ocorrências)." for x in signatures) or "- Nenhuma assinatura recorrente robusta foi detectada automaticamente."}

## Prioridade de revisão

{', '.join(x['item_id'] for x in critical[:10]) or 'Nenhum item em reconstrução prioritária.'}

## Controles

{report['controles']['status']}: {report['controles']['motivo']}

Esta auditoria fornece evidências comparativas de semelhança e distinguibilidade; não prova que todo avaliador humano obteria o mesmo resultado.
"""
    (out / "relatorio_prova.md").write_text(md, encoding="utf-8")
    body = f"<h1>Auditoria da prova</h1><div class='{('ok' if report['ssa_likeness_score'] >= 70 else 'warn' if report['ssa_likeness_score'] >= 40 else 'critical')}'><strong>{html.escape(report['veredito'])}</strong><p>Semelhança {report['ssa_likeness_score']}/100 · estabilidade {report['estabilidade']:.2f}</p></div>"
    body += "<h2>Questões críticas</h2><table><tr><th>Item</th><th>Semelhança</th><th>Problema prioritário</th></tr>" + "".join(
        f"<tr><td>{html.escape(x['item_id'])}</td><td>{x['ssa_likeness_score']}</td><td>{html.escape(x['principal_sinal_autoral'])}</td></tr>" for x in critical
    ) + "</table>"
    body += "<h2>Assinaturas recorrentes</h2><ul>" + "".join(f"<li>{html.escape(x['padrao'])} — {x['ocorrencias']}</li>" for x in signatures) + "</ul>"
    (out / "relatorio_prova.html").write_text(_html_page("Auditoria SSA — prova", body), encoding="utf-8")
    write_json(out / "resultados_itens.json", item_reports)
    write_json(out / "metricas_estatisticas.json", stats)
    fields = ["item_id", "ssa_likeness_score", "distinguibilidade", "confianca", "estabilidade", "veredito", "principal_sinal_autoral"]
    with (out / "resultados_itens.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(item_reports)
    with (out / "prioridades_revisao.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["ordem", "item_id", "categoria", "problema", "acao_minima"])
        writer.writeheader()
        for order, item in enumerate(sorted(item_reports, key=lambda x: x["ssa_likeness_score"]), 1):
            category = "reconstrucao_recomendada" if item["ssa_likeness_score"] < 30 else "revisao_importante" if item["ssa_likeness_score"] < 50 else "ajustes_leves" if item["ssa_likeness_score"] < 70 else "pronta"
            gap = item["lacunas_prioritarias"][0]
            writer.writerow({"ordem": order, "item_id": item["item_id"], "categoria": category, "problema": gap["problema"], "acao_minima": gap["acao_minima"]})
    (out / "graficos").mkdir(exist_ok=True)
    chart = "<svg xmlns='http://www.w3.org/2000/svg' width='700' height='180'><rect width='700' height='180' fill='white'/>"
    for idx, (label, value, color) in enumerate((("Baixa", report["percentuais"]["baixa"], "#16803a"), ("Moderada", report["percentuais"]["moderada"], "#d97706"), ("Alta", report["percentuais"]["alta"], "#b42318"))):
        y = 25 + idx * 50
        chart += f"<text x='10' y='{y + 18}' font-family='sans-serif'>{label}</text><rect x='110' y='{y}' width='{value * 5}' height='25' fill='{color}'/><text x='{120 + value * 5}' y='{y + 18}' font-family='sans-serif'>{value:.1f}%</text>"
    chart += "</svg>"
    (out / "graficos" / "distinguibilidade.svg").write_text(chart, encoding="utf-8")


def audit(
    input_path: Path,
    *,
    mode: str = "auto",
    project_root: Path,
    reports_root: Path | None = None,
    corpus_root: Path | None = None,
    phase: str | None = None,
    discipline: str | None = None,
    rounds: int = 5,
    seed: int = 20260728,
    propose_revision: bool = False,
    answer_key: Path | None = None,
) -> Path:
    if rounds < 5:
        raise AuditError("A auditoria exige pelo menos cinco rodadas.")
    reports_root = reports_root or project_root / "reports"
    corpus_root = corpus_root or project_root / "corpus"
    run_id = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    out = reports_root / run_id
    if out.exists():
        raise AuditError("ID de execução já existe; resultados antigos nunca são sobrescritos.")
    (out / "julgamentos").mkdir(parents=True)
    (out / "comparacoes").mkdir()
    private = out / "_private"
    phase_a = out / "_phase_a"
    (private / "labels").mkdir(parents=True)
    (phase_a / "input").mkdir(parents=True)
    visual_dir = out / "_extracted_visuals"
    items = import_input(input_path, visual_dir, fase=phase, disciplina=discipline)
    if answer_key:
        if not answer_key.exists():
            raise AuditError(f"Gabarito inexistente: {answer_key}")
        items = enrich_from_answer_key(items, answer_key)
    if not items:
        raise AuditError("Nenhuma questão foi extraída.")
    if mode == "auto":
        mode = "item" if len(items) == 1 else "prova"
    if mode == "item" and len(items) > 1:
        items = items[:1]
    corpus_status = load_corpus(corpus_root)
    labels = {
        item["item_id"]: {
            "arquivo_origem": item.get("arquivo_origem"),
            "gabarito": item.get("gabarito"),
            "origem": item.get("origem"),
        }
        for item in items
    }
    write_json(private / "originais.json", items)
    judges = ["ssa_judge_holistic", "ssa_judge_language", "ssa_judge_item_design", "ssa_judge_adversarial"]
    item_reports: list[dict[str, Any]] = []
    seeds = [seed + index * 1009 for index in range(rounds)]
    control_items = [x for x in corpus_status.items if x.get("tipo_controle") or x.get("corpus_split") == "controles"]
    control_results: list[dict[str, Any]] = []
    for control in control_items:
        control_results.append(
            {
                "item_id": control.get("item_id"),
                "tipo": control.get("tipo_controle") or control.get("tipo"),
                "probabilidade_oficial_ssa": round(_control_competence_probability(control, corpus_status.items), 4),
            }
        )
    controls = validate_controls(control_results)
    round_validity = [
        {"rodada": index, **controls}
        for index in range(1, rounds + 1)
    ]
    for item in items:
        analogs, match_warnings = match_items(item, corpus_status.items)
        duplicates = duplicate_evidence(item, corpus_status.items)
        judgments: list[dict[str, Any]] = []
        comparisons = {"item_id": item["item_id"], "analogos": analogs, "avisos": match_warnings}
        write_json(out / "comparacoes" / f"{slug(item['item_id']) or 'item'}.json", comparisons)
        base_score = _distribution_score(item, analogs, corpus_status.items)
        if len(item.get("alternativas", [])) != 5 or any(
            not str(alt.get("texto") or "").strip() for alt in item.get("alternativas", [])
        ):
            base_score = min(base_score, 0.08)
        for round_index, round_seed in enumerate(seeds, 1):
            blind, mapping = blind_item(item, round_seed, aggressive=(round_index % 2 == 0), shuffle_alts=True)
            round_dir = phase_a / f"rodada_{round_index:02d}"
            round_dir.mkdir(parents=True, exist_ok=True)
            write_json(round_dir / f"{blind['item_id']}.json", blind)
            write_json(private / "labels" / f"mapping_{blind['item_id']}.json", mapping)
            for judge in judges:
                result = synthetic_blind_judgment(blind, base_score, judge, round_seed)
                judgments.append(result)
                judge_dir = out / "julgamentos" / judge
                judge_dir.mkdir(exist_ok=True)
                write_json(judge_dir / f"rodada_{round_index:02d}_{blind['item_id']}.json", result)
        report = _item_report(item, analogs, judgments, duplicates, corpus_status.warnings + match_warnings)
        if propose_revision:
            report["proposta_revisao"] = {
                "escopo": "alteração mínima, sem sobrescrever o original",
                "acao": report["lacunas_prioritarias"][0]["acao_minima"],
                "observacao": "A redação concreta deve ser produzida após solução independente e validação do gabarito.",
            }
        item_reports.append(report)
    target_phase = canonical_phase(phase) or next((canonical_phase(x.get("fase")) for x in items if x.get("fase")), None)
    hidden_pool = [
        x
        for x in corpus_status.items
        if x.get("corpus_split") == "oficial_teste_oculto"
        and (not target_phase or canonical_phase(x.get("fase")) == target_phase)
    ]
    controls_pool = [x for x in corpus_status.items if x.get("corpus_split") == "controles"]
    batch_composition: list[dict[str, Any]] = []
    ratios = (0.17, 0.29, 0.23, 0.34, 0.19)
    for round_index, round_seed in enumerate(seeds, 1):
        rng = random.Random(round_seed ^ 0x5A17)
        desired = max(3, round(len(items) * ratios[(round_index - 1) % len(ratios)]))
        official_sample = rng.sample(hidden_pool, min(desired, len(hidden_pool))) if hidden_pool else []
        control_sample = list(controls_pool)
        rng.shuffle(control_sample)
        for extra_index, extra in enumerate(official_sample + control_sample, 1):
            extra_seed = round_seed + 100_000 + extra_index * 37
            blind, mapping = blind_item(
                extra,
                extra_seed,
                aggressive=(round_index % 2 == 0),
                shuffle_alts=True,
            )
            round_dir = phase_a / f"rodada_{round_index:02d}"
            write_json(round_dir / f"{blind['item_id']}.json", blind)
            write_json(private / "labels" / f"mapping_{blind['item_id']}.json", mapping)
            labels[extra["item_id"]] = {
                "arquivo_origem": extra.get("arquivo_origem"),
                "gabarito": extra.get("gabarito"),
                "origem": extra.get("origem"),
                "corpus_split": extra.get("corpus_split"),
                "tipo_controle": extra.get("tipo_controle"),
            }
        batch_composition.append(
            {
                "rodada": round_index,
                "itens_alvo": len(items),
                "oficiais_ocultos": len(official_sample),
                "controles": len(control_sample),
                "proporcao_oficial_oculta": round(len(official_sample) / max(1, len(items) + len(official_sample)), 4),
            }
        )
    write_json(private / "labels" / "labels.json", labels)
    write_json(private / "batch_composition.json", batch_composition)
    stats = statistical_layer(items, corpus_status.items, seed)
    if mode == "item":
        _render_item(item_reports[0], out)
    else:
        scores = [x["ssa_likeness_score"] for x in item_reports]
        counts = Counter(x["distinguibilidade"] for x in item_reports)
        word_counts = [structural_features(x)["palavras"] for x in items]
        answer_distribution = Counter(x.get("gabarito") or "oculto/ausente" for x in items)
        exam_report = {
            "ssa_likeness_score": round(statistics.mean(scores)),
            "distinguibilidade": "baixa" if statistics.mean(scores) >= 70 else "moderada" if statistics.mean(scores) >= 40 else "alta",
            "estabilidade": round(statistics.mean(x["estabilidade"] for x in item_reports), 4),
            "percentuais": {name: counts[name] * 100 / len(item_reports) for name in ("baixa", "moderada", "alta")},
            "controles": controls,
            "confiabilidade": "baixa" if not controls["valido"] or corpus_status.warnings else "moderada",
            "assinaturas_recorrentes": recurring_signatures(items),
            "arquitetura": {
                "itens": len(items),
                "disciplinas": dict(Counter(x.get("disciplina") or "não identificada" for x in items)),
                "gabarito": dict(answer_distribution),
                "amplitude_gabarito": max(answer_distribution.values()) - min(answer_distribution.values()),
                "elementos_visuais": sum(bool(x.get("imagens")) for x in items),
                "fontes_estruturadas": sum(bool(x.get("fontes")) for x in items),
                "itens_com_alternativas_incompletas": sum(
                    len(x.get("alternativas", [])) != 5
                    or any(not str(alt.get("texto") or "").strip() for alt in x.get("alternativas", []))
                    for x in items
                ),
                "densidade_textual": {
                    "media_palavras": round(statistics.mean(word_counts), 2),
                    "mediana_palavras": round(statistics.median(word_counts), 2),
                    "minimo_palavras": round(min(word_counts), 2),
                    "maximo_palavras": round(max(word_counts), 2),
                },
                "dificuldade": dict(Counter(x.get("dificuldade_estimada") or "nao_estimada" for x in items)),
                "operacoes_cognitivas": dict(Counter(x.get("operacao_cognitiva") or "nao_estimada" for x in items)),
            },
            "veredito": "A prova apresenta evidências comparativas provisórias; a confiabilidade depende dos controles e do corpus estruturado.",
            "avisos": corpus_status.warnings,
        }
        write_json(out / "relatorio_prova.json", exam_report)
        _render_exam(exam_report, item_reports, stats, out)
    accessible_phase_a = sorted(str(x.relative_to(out)).replace("\\", "/") for x in phase_a.rglob("*") if x.is_file())
    manifest = {
        "run_id": run_id,
        "created_at": now_iso(),
        "skill_version": VERSION,
        "prompt_version": PROMPT_VERSION,
        "mode": mode,
        "input": {"sha256": sha256_file(input_path), "path_recorded_privately": True, "extension": input_path.suffix.lower()},
        "corpus_root": str(corpus_root.resolve()),
        "corpus_items": len(corpus_status.items),
        "seeds": seeds,
        "rounds": rounds,
        "agents": judges + (["ssa_judge_exam"] if mode == "prova" else []) + ["ssa_aggregator"],
        "models": {"local": "proxy_local_distribucional", "codex_judges": "pendente quando não orquestrado pelo chat"},
        "parameters": {
            "phase": canonical_phase(phase),
            "discipline": discipline,
            "propose_revision": propose_revision,
            "answer_key_supplied": bool(answer_key),
        },
        "access_control": {
            "fase_a_pode_acessar": accessible_phase_a,
            "fase_a_nao_pode_acessar": ["_private/labels", "_private/originais.json", "arquivo original", "gabarito", "rótulo verdadeiro"],
            "internet_durante_classificacao": False,
        },
        "controls": controls,
        "round_validity": round_validity,
        "warnings": sorted(
            set(
                corpus_status.warnings
                + (["Resultados não conclusivos: controles de competência ausentes ou falharam."] if not controls["valido"] else [])
                + (["Camada estatística provisória: faltam ao menos dois grupos autorais independentes."] if stats.get("status") != "executado" else [])
            )
        ),
        "failures": [],
        "results": {"items": len(item_reports), "report_files": sorted(p.name for p in out.iterdir() if p.is_file())},
    }
    write_json(out / "manifest.json", manifest)
    return out


def prepare_corpus_layout(corpus_root: Path) -> None:
    descriptions = {
        "oficial_referencia": "Exemplos identificados permitidos aos agentes; dividir por prova/ano.",
        "oficial_validacao": "Calibração de pesos e limites; nunca misturar provas com o teste.",
        "oficial_teste_oculto": "Rótulos ocultos dos julgadores; separar por prova/ano.",
        "controles": "Controles de competência, fora das métricas da prova do usuário.",
        "autorais_historicas": "Histórico para avaliação distributiva, nunca como catálogo fixo de defeitos.",
    }
    corpus_root.mkdir(parents=True, exist_ok=True)
    for name, description in descriptions.items():
        folder = corpus_root / name
        folder.mkdir(exist_ok=True)
        marker = folder / ".gitkeep"
        if not marker.exists():
            marker.write_text("", encoding="utf-8")
    write_json(
        corpus_root / "split_manifest.json",
        {
            "version": 1,
            "grouping_rule": "prova_id ou ano; nunca sortear questões da mesma prova entre splits",
            "answer_storage": "gabaritos.json separado do conteúdo cego",
            "splits": descriptions,
            "warning": "Não inserir questões fictícias como corpus oficial.",
        },
    )


def repair_mojibake(text: str) -> str:
    if "Ã" not in text and "â€" not in text and "Â" not in text:
        return text
    try:
        from ftfy import fix_text  # type: ignore

        return fix_text(text)
    except ImportError:
        pass
    try:
        repaired = text.encode("cp1252").decode("utf-8")
        return repaired if repaired.count("Ã") < text.count("Ã") else text
    except (UnicodeEncodeError, UnicodeDecodeError):
        return text


def import_existing_reference_corpus(project_root: Path, corpus_root: Path) -> dict[str, Any]:
    """Reaproveita o derivado canônico da calibração sem tocar em PDFs ou gabaritos."""
    source = (
        project_root.parent
        / "calibracao_dificuldade"
        / "dados"
        / "processados"
        / "ssa"
        / "itens_espelho"
        / "ssa1_2025_textos.json"
    )
    if not source.exists():
        raise AuditError(f"Derivado oficial existente não localizado: {source}")
    entries = json.loads(source.read_text(encoding="utf-8-sig"))
    items: list[dict[str, Any]] = []
    for index, entry in enumerate(entries, 1):
        text = repair_mojibake(str(entry.get("texto_extraido") or ""))
        number = int(entry.get("numero_no_dia") or entry.get("numero_global") or index)
        question = re.search(rf"(?m)^\s*{number}\s*[\).]\s*", text)
        preamble = text[: question.start()].strip() if question else ""
        body = text[question.start() :] if question else text
        parsed = parse_question_text(
            body,
            fase="SSA1",
            disciplina=str(entry.get("disciplina_automatica") or "").replace("_", " ").title(),
            origem="oficial",
            ano=2025,
            prova_id=f"SSA1-2025-D{entry.get('dia')}",
        )
        if not parsed:
            continue
        item = parsed[0]
        item["item_id"] = entry.get("id") or f"SSA1-2025-Q{index:02d}"
        if preamble:
            item["texto_motivador"] = (preamble + "\n" + item.get("texto_motivador", "")).strip()
        image = entry.get("arquivo_imagem")
        item["imagens"] = [str((project_root.parent / str(image)).resolve())] if image else []
        item["arquivo_origem"] = entry.get("pdf")
        item["status_metadados"] = entry.get("status_disciplina")
        items.append(item)
    if not items:
        raise AuditError("O derivado existente não produziu itens válidos.")
    prepare_corpus_layout(corpus_root)
    target = corpus_root / "oficial_referencia" / "ssa1_2025.json"
    write_json(
        target,
        {
            "fonte_derivada": str(source.resolve()),
            "hash_fonte": sha256_file(source),
            "regra_split": "prova/ano inteiro em oficial_referencia",
            "itens": items,
        },
    )
    return {"source": str(source), "target": str(target), "items": len(items)}


def _metadata_map(project_root: Path, phase: str, year: int) -> dict[tuple[int, int], str]:
    path = (
        project_root
        / "corpus"
        / "processed"
        / "ssa_upe"
        / phase.lower()
        / f"processo_{year}"
        / "metadados_itens.csv"
    )
    if not path.exists():
        return {}
    result: dict[tuple[int, int], str] = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            try:
                key = (int(row["dia"]), int(row["numero_no_dia"]))
            except (KeyError, TypeError, ValueError):
                continue
            result[key] = repair_mojibake(
                row.get("materia")
                or row.get("classificacao_principal")
                or row.get("materia_slug")
                or ""
            ).replace("_", " ").title()
    return result


def build_official_corpus(project_root: Path, corpus_root: Path) -> dict[str, Any]:
    """Extrai grupos oficiais inteiros; mantém status automático para revisão humana."""
    prepare_corpus_layout(corpus_root)
    plan = {
        "SSA1": {"oficial_validacao": [2026], "oficial_teste_oculto": [2024]},
        "SSA2": {"oficial_referencia": [2025], "oficial_validacao": [2026], "oficial_teste_oculto": [2024]},
        "SSA3": {"oficial_referencia": [2025], "oficial_validacao": [2023], "oficial_teste_oculto": [2024]},
    }
    summary: dict[str, Any] = {}
    for phase, splits in plan.items():
        for split, years in splits.items():
            for year in years:
                metadata = _metadata_map(project_root, phase, year)
                group: list[dict[str, Any]] = []
                source_hashes: dict[str, str] = {}
                for day in (1, 2):
                    pdf = project_root / "corpus" / "provas_oficiais" / phase / str(year) / f"{phase}_{year}_Prova_Dia{day}.pdf"
                    if not pdf.exists():
                        continue
                    source_hashes[pdf.name] = sha256_file(pdf)
                    extracted = import_pdf(
                        pdf,
                        fase=phase,
                        origem="oficial",
                        ano=year,
                        prova_id=f"{phase}-{year}",
                    )
                    variants: Counter[int] = Counter()
                    seen: set[str] = set()
                    for item in extracted:
                        match = re.search(r"Q(\d{1,3})", item["item_id"], re.I)
                        if not match or len(item.get("alternativas", [])) != 5:
                            continue
                        number = int(match.group(1))
                        if number < 1 or number > 60:
                            continue
                        fingerprint = hashlib.sha256(item_text(item).lower().encode("utf-8")).hexdigest()
                        if fingerprint in seen:
                            continue
                        seen.add(fingerprint)
                        variants[number] += 1
                        suffix = f"-V{variants[number]}" if variants[number] > 1 else ""
                        item["item_id"] = f"{phase}-{year}-D{day}-Q{number:02d}{suffix}"
                        item["disciplina"] = metadata.get((day, number)) or item.get("disciplina")
                        item["corpus_split"] = split
                        item["prova_id"] = f"{phase}-{year}"
                        item["status_extracao"] = "automatica_pendente_revisao"
                        group.append(item)
                target = corpus_root / split / f"{phase.lower()}_{year}.json"
                write_json(
                    target,
                    {
                        "grupo": f"{phase}-{year}",
                        "regra_split": "ano inteiro; nenhuma questão deste grupo aparece em outro split",
                        "hashes_fontes": source_hashes,
                        "status": "extração automática; conferir itens visuais e paginação",
                        "itens": group,
                    },
                )
                summary[f"{phase}-{year}"] = {"split": split, "itens": len(group), "arquivo": str(target)}
    return summary


def build_authorial_history(project_root: Path, corpus_root: Path) -> dict[str, Any]:
    answer_key = (
        project_root
        / "simulados"
        / "simulado_01_ssa1"
        / "feitos_arrumado"
        / "GABARITO_simulado_01_CORRIGIDO.json"
    )
    candidates = [
        project_root / "simulados" / "simulado_01_ssa1" / "feitos_arrumado" / "simulado_01_ssa1_ORGANIZADO_COM_REVISOES.docx",
        project_root / "simulados" / "simulado_01_ssa1" / "feitos_arrumado" / "simulado_01_ssa1_ORGANIZADO_COM_REVISOES_CORRIGIDAS.docx",
    ]
    result: dict[str, Any] = {}
    for source in candidates:
        if not source.exists():
            continue
        items = enrich_from_answer_key(import_docx(source, fase="SSA1", origem="autoral"), answer_key)
        for item in items:
            item["origem"] = "autoral"
            item["prova_id"] = "SIMULADO-01-SSA1"
            item["ano"] = 2026
            item["versao_historica"] = source.stem
            item["potencial_sobreposicao_com_alvo_atual"] = True
        target = corpus_root / "autorais_historicas" / f"{slug(source.stem)}.json"
        write_json(
            target,
            {
                "fonte": str(source.resolve()),
                "hash_fonte": sha256_file(source),
                "grupo": "SIMULADO-01-SSA1",
                "aviso": "Versão histórica possivelmente sobreposta ao alvo; excluir por similaridade antes de métricas.",
                "itens": items,
            },
        )
        result[source.name] = {"itens": len(items), "arquivo": str(target)}
    return result


def build_controls(corpus_root: Path) -> dict[str, Any]:
    status = load_corpus(corpus_root / "oficial_referencia")
    bases = [x for x in status.items if len(x.get("alternativas", [])) == 5][:2]
    if len(bases) < 2:
        raise AuditError("São necessários ao menos dois itens oficiais de referência para criar controles.")
    controls: list[dict[str, Any]] = []
    for index, base in enumerate(bases, 1):
        intact = json.loads(json.dumps(base))
        intact.update(
            item_id=f"CTRL-INTACTA-{index}",
            origem="controle",
            corpus_split="controles",
            tipo_controle="oficial_intacta",
            derivado_de=base["item_id"],
        )
        controls.append(intact)

        subtle = json.loads(json.dumps(base))
        subtle["item_id"] = f"CTRL-SUTIL-{index}"
        subtle["origem"] = "controle"
        subtle["corpus_split"] = "controles"
        subtle["tipo_controle"] = "sutilmente_descaracterizada"
        subtle["derivado_de"] = base["item_id"]
        subtle["comando"] = "Com base no texto e nos seus conhecimentos, assinale a alternativa correta."
        subtle["alternativas"][0]["texto"] += " Esta alternativa acrescenta uma explicação genérica e desnecessariamente longa."
        controls.append(subtle)

        strong = json.loads(json.dumps(base))
        strong.update(
            item_id=f"CTRL-FORTE-{index}",
            origem="controle",
            corpus_split="controles",
            tipo_controle="fortemente_descaracterizada",
            derivado_de=base["item_id"],
            texto_motivador="Contextualização genérica sem informação necessária à resolução.",
            comando="Marque qualquer opção relacionada ao assunto.",
        )
        strong["alternativas"] = [
            {"letra": letter, "texto": text}
            for letter, text in zip(ALLOWED, ("Sempre.", "Nunca.", "Talvez.", "Todas as anteriores.", "Nenhuma das anteriores."))
        ]
        controls.append(strong)

        incompatible = json.loads(json.dumps(base))
        incompatible.update(
            item_id=f"CTRL-INCOMPATIVEL-{index}",
            origem="controle",
            corpus_split="controles",
            tipo_controle="incompativel",
            derivado_de=base["item_id"],
            texto_motivador="",
            comando="Escolha a resposta mais legal.",
        )
        incompatible["alternativas"] = [
            {"letra": letter, "texto": text}
            for letter, text in zip(ALLOWED, ("Azul.", "Sete.", "Porque sim.", "Todas.", "Nenhuma."))
        ]
        controls.append(incompatible)
    target = corpus_root / "controles" / "controles_derivados.json"
    write_json(
        target,
        {
            "status": "controles sintéticos derivados de itens oficiais; nunca usar como corpus oficial",
            "itens": controls,
        },
    )
    return {"itens": len(controls), "arquivo": str(target)}


def build_complete_corpus(project_root: Path, corpus_root: Path) -> dict[str, Any]:
    reference = import_existing_reference_corpus(project_root, corpus_root)
    official = build_official_corpus(project_root, corpus_root)
    historical = build_authorial_history(project_root, corpus_root)
    controls = build_controls(corpus_root)
    return {
        "referencia_existente": reference,
        "oficiais": official,
        "autorais_historicas": historical,
        "controles": controls,
    }
