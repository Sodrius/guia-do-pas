# -*- coding: utf-8 -*-
"""Extrai o caderno corrigido para uma estrutura auditável, sem alterar o DOCX."""

from __future__ import annotations

import json
import re
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


ROOT = Path(
    r"C:\davi_sousa_o_mestre\guia_do_pas\simulados_ssa_upe"
)
SIM = ROOT / "simulados" / "simulado_01_ssa1"
DOCX = SIM / "feitos_arrumado" / "simulado_01_ssa1_ORGANIZADO_CORRIGIDO.docx"
PLAN = SIM / "planilha_mestra_sim1.json"
GAB = SIM / "feitos_arrumado" / "GABARITO_simulado_01_CORRIGIDO.json"
OUT = ROOT / "analysis" / "AUDITORIA_SIM1_CADERNO_EXTRAIDO.json"

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"w": W, "r": R}

MARKERS = [
    re.compile(r"\(\s*(?:C|Correta|Correto|Gabarito)\b[^)]*\)", re.I),
    re.compile(r"\s*[-–]\s*GABARITO\b", re.I),
]


def element_text(el: etree._Element) -> str:
    return " ".join(
        " ".join(el.xpath(".//w:t/text()", namespaces=NS)).split()
    ).strip()


def clean_markers(text: str) -> str:
    for pattern in MARKERS:
        text = pattern.sub("", text)
    return " ".join(text.split()).strip()


def main() -> None:
    rows = json.loads(PLAN.read_text(encoding="utf-8"))
    answers = json.loads(GAB.read_text(encoding="utf-8"))

    with ZipFile(DOCX) as package:
        document = etree.fromstring(package.read("word/document.xml"))
        rels = etree.fromstring(package.read("word/_rels/document.xml.rels"))
        targets = {
            rel.get("Id"): rel.get("Target")
            for rel in rels.findall(f"{{{REL}}}Relationship")
        }

        groups: list[dict] = []
        current: dict | None = None
        language = None

        for el in document.xpath("//w:body/*", namespaces=NS):
            text = element_text(el)
            if "LÍNGUA INGLESA" in text:
                language = "Inglês"
                continue
            if "LÍNGUA ESPANHOLA" in text:
                language = "Espanhol"
                continue
            if "QUESTÕES COMUNS" in text:
                language = None
                continue
            if text.startswith("Responda às questões") or text.startswith(
                "A numeração da prova"
            ):
                continue

            if el.tag == f"{{{W}}}p" and re.fullmatch(r"\d{1,3}\.", text):
                if current:
                    groups.append(current)
                current = {
                    "numero": int(text[:-1]),
                    "idioma": language,
                    "blocos": [],
                    "imagens": [],
                }
                continue

            if current is None:
                continue
            if text:
                current["blocos"].append(
                    {
                        "tipo": "tabela" if el.tag == f"{{{W}}}tbl" else "paragrafo",
                        "texto": clean_markers(text),
                    }
                )
            for rid in el.xpath(".//@r:embed", namespaces=NS):
                current["imagens"].append(targets.get(rid, rid))

        if current:
            groups.append(current)

    if len(groups) != 94:
        raise RuntimeError(f"Esperados 94 blocos físicos; extraídos {len(groups)}")

    row_index = {
        (int(row[2]), row[4]): row
        for row in rows
    }
    output = []
    for group in groups:
        n = group["numero"]
        if 20 <= n <= 23:
            materia = group["idioma"]
        else:
            candidates = [row for row in rows if int(row[2]) == n]
            if len(candidates) != 1:
                raise RuntimeError((n, len(candidates)))
            materia = candidates[0][4]
        row = row_index[(n, materia)]
        answer_key = f"{row[0]} ({materia} {n})"
        text = "\n".join(block["texto"] for block in group["blocos"] if block["texto"])
        output.append(
            {
                "id": row[0],
                "id_variante": (
                    f"{row[0]}-{materia.upper()}" if 20 <= n <= 23 else row[0]
                ),
                "numero": n,
                "idioma": group["idioma"],
                "materia_planejada": materia,
                "conteudo_planejado": row[5],
                "ideia_planejada": row[6],
                "elaborador": row[11],
                "gabarito_declarado": answers[answer_key],
                "palavras": len(re.findall(r"\b[\wÀ-ÿ]+\b", text)),
                "imagens": group["imagens"],
                "blocos": group["blocos"],
                "texto": text,
            }
        )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {
                "fonte": str(DOCX),
                "posicoes_logicas": 90,
                "blocos_fisicos": len(output),
                "itens": output,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(OUT)


if __name__ == "__main__":
    main()
