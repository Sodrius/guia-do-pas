#!/usr/bin/env python3
"""Gera a classificação de matéria por posição dos espelhos SSA3 2025/2026.

A fonte é o raio-x exportado em ``scratch_raiox.csv``. A numeração local de cada
bloco é convertida na numeração global do formato vigente (45 itens no Dia 1 e
50 no Dia 2). O raio-x omite Matemática 23 de 2026; essa posição é recuperada
como Matemática, conforme o cabeçalho do caderno/gabarito, e permanece marcada
explicitamente no CSV.
"""
from __future__ import annotations

import csv
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scratch_raiox.csv"
OUTPUT = ROOT / "corpus/processed/ssa_upe/ssa3/classificacao_raiox_ssa3.csv"

YEARS = ("2025", "2026")


def slug(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", ascii_value).strip("_")


def normalize_year(raw: str) -> str:
    return str(int(float(raw)))


def normalize_number(raw: str) -> int:
    return int(float(raw))


def block_for(proof_name: str) -> tuple[str, int, int] | None:
    """Retorna (área, dia, deslocamento global) para o nome do raio-x."""
    folded = slug(proof_name)
    if "linguagens" in folded:
        return "Linguagens", 1, 0
    if "ingles" in folded or "espanhol" in folded:
        return "Língua estrangeira", 1, 17
    if "humanas" in folded:
        return "Humanas", 1, 23
    if "matematica" in folded:
        return "Matemática", 2, 45
    if "natureza" in folded:
        return "Natureza", 2, 68
    return None


def display_materia(raw: str, area: str) -> tuple[str, str]:
    if area == "Língua estrangeira":
        return "Língua estrangeira", "lingua_estrangeira"
    if raw in {"Gramática", "Literatura", "Obras textuais"}:
        return "Português", "portugues"
    return raw, slug(raw)


def load_source() -> list[dict[str, str]]:
    with SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def build_rows() -> list[dict[str, object]]:
    selected: dict[tuple[str, int], dict[str, object]] = {}
    for source_row in load_source():
        if source_row["nome_processo_seletivo"].strip() != "SSA 3":
            continue
        year = normalize_year(source_row["ano"])
        if year not in YEARS:
            continue
        block = block_for(source_row["nome_prova"])
        if block is None:
            continue
        area, day, offset = block
        local_number = normalize_number(source_row["numero_item"])

        # A impressão da posição bilíngue reúne Inglês + Espanhol. Para manter
        # uma única linha por posição, a linha de Espanhol é a representante,
        # como no derivado equivalente do SSA2.
        if area == "Língua estrangeira":
            if "espanhol" not in slug(source_row["nome_prova"]):
                continue
            if local_number >= 18:  # 2026 já usa a numeração global 18..23.
                global_number = local_number
            else:                   # 2025 usa 1..6 no bloco exportado.
                global_number = offset + local_number
        else:
            global_number = offset + local_number

        materia, materia_slug = display_materia(source_row["materia"], area)
        selected[(year, global_number)] = {
            "ano": year,
            "numero_global": global_number,
            "dia": day,
            "area": area,
            "materia_raiox": source_row["materia"],
            "materia": materia,
            "materia_slug": materia_slug,
            "frente": source_row["frente"],
            "conteudo": source_row["conteudo"],
            "origem_classificacao": "raio-x",
            "status_validacao": "curado_area_conferida_no_gabarito",
            "observacao": "",
        }

    # Lacuna conhecida e documentada no plano: o raio-x tem só 22 das 23
    # posições de Matemática do processo 2026.
    selected[("2026", 68)] = {
        "ano": "2026",
        "numero_global": 68,
        "dia": 2,
        "area": "Matemática",
        "materia_raiox": "Matemática",
        "materia": "Matemática",
        "materia_slug": "matematica",
        "frente": "",
        "conteudo": "",
        "origem_classificacao": "posição do caderno/gabarito",
        "status_validacao": "materia_recuperada_conteudo_pendente",
        "observacao": "Matemática 23 de 2026 ausente no raio-x; matéria recuperada pela posição.",
    }

    expected = {(year, number) for year in YEARS for number in range(1, 96)}
    missing = sorted(expected - set(selected))
    extra = sorted(set(selected) - expected)
    if missing or extra:
        raise RuntimeError(f"classificação incompleta: faltam={missing}, sobram={extra}")
    return [selected[key] for key in sorted(selected, key=lambda item: (item[0], item[1]))]


def main() -> None:
    rows = build_rows()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"classificação: {OUTPUT}")
    print(f"linhas: {len(rows)} (95 por processo)")


if __name__ == "__main__":
    main()
