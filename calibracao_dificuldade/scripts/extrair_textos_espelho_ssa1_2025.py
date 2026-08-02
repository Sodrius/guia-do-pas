#!/usr/bin/env python3
"""Extrai texto indexável dos recortes canônicos do SSA 1 / processo 2025.

O texto serve para busca e auditoria. Imagens, fórmulas, mapas, gráficos e
tabelas continuam exigindo conferência no PNG/PDF original.
"""

from __future__ import annotations

import csv
import importlib.util
import json
from collections import defaultdict
from pathlib import Path

import fitz


RAIZ_GUIA = Path(__file__).resolve().parents[2]
SSA = RAIZ_GUIA / "simulados_ssa_upe"
BASE = SSA / "corpus" / "provas_oficiais" / "SSA1" / "2025"
METADADOS = SSA / "corpus" / "processed" / "ssa_upe" / "ssa1" / "processo_2025" / "metadados_itens.csv"
SEGMENTADOR = SSA / "scripts" / "segmentar_ssa1_2025.py"
SAIDA = (
    Path(__file__).resolve().parents[1]
    / "dados"
    / "processados"
    / "ssa"
    / "itens_espelho"
    / "ssa1_2025_textos.json"
)


def carregar_segmentador():
    spec = importlib.util.spec_from_file_location("segmentar_ssa1_2025", SEGMENTADOR)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Não foi possível carregar {SEGMENTADOR}")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def extrair_intervalo(doc: fitz.Document, inicio: tuple[int, float], fim: tuple[int, float], segmentador) -> str:
    partes = []
    for pagina_indice in range(inicio[0], fim[0] + 1):
        pagina = doc[pagina_indice]
        topo_conteudo, base_conteudo = segmentador.page_content_bounds(pagina)
        topo = inicio[1] if pagina_indice == inicio[0] else topo_conteudo
        base = fim[1] if pagina_indice == fim[0] else base_conteudo
        clip = fitz.Rect(34, max(0, topo), pagina.rect.width - 34, min(pagina.rect.height - 1, base))
        if clip.y1 > clip.y0:
            texto = pagina.get_text("text", clip=clip, sort=True).strip()
            if texto:
                partes.append(texto)
    return "\n".join(partes)


def carregar_metadados() -> dict[int, dict]:
    with METADADOS.open("r", encoding="utf-8-sig", newline="") as arquivo:
        return {int(linha["numero_global"]): linha for linha in csv.DictReader(arquivo)}


def extrair() -> list[dict]:
    segmentador = carregar_segmentador()
    metadados = carregar_metadados()
    saida = []
    for dia in (1, 2):
        pdf = BASE / f"SSA1_2025_Prova_Dia{dia}.pdf"
        doc = fitz.open(pdf)
        ocorrencias = segmentador.occurrences(doc)
        finais = segmentador.alternative_ends(doc, ocorrencias)
        inicio_anterior = (2, segmentador.page_content_bounds(doc[2])[0])
        textos = defaultdict(list)
        for ocorrencia, fim in zip(ocorrencias, finais):
            textos[ocorrencia["n"]].append(extrair_intervalo(doc, inicio_anterior, fim, segmentador))
            inicio_anterior = fim
        if set(textos) != set(range(1, 46)):
            raise RuntimeError(f"Dia {dia}: posições divergentes: {sorted(textos)}")
        for numero_dia in range(1, 46):
            numero_global = numero_dia if dia == 1 else numero_dia + 45
            meta = metadados[numero_global]
            variantes = textos[numero_dia]
            rotulos = ["ingles", "espanhol"] if dia == 1 and numero_dia in range(20, 24) else ["unica"]
            if len(variantes) != len(rotulos):
                raise RuntimeError(f"Dia {dia}, questão {numero_dia}: variantes inesperadas")
            for rotulo, texto in zip(rotulos, variantes):
                saida.append(
                    {
                        "id": f"SSA1-2025-D{dia}-Q{numero_dia:02d}" + (f"-{rotulo.upper()}" if rotulo != "unica" else ""),
                        "dia": dia,
                        "numero_no_dia": numero_dia,
                        "numero_global": numero_global,
                        "variante": rotulo,
                        "disciplina_automatica": meta["classificacao_principal"],
                        "status_disciplina": meta["status_classificacao"],
                        "arquivo_imagem": str(
                            (
                                METADADOS.parent
                                / meta["arquivo_imagem"]
                            ).relative_to(RAIZ_GUIA)
                        ).replace("\\", "/"),
                        "pdf": str(pdf.relative_to(RAIZ_GUIA)).replace("\\", "/"),
                        "texto_extraido": texto,
                        "aviso": "Conferir visualmente fórmulas, tabelas, mapas, gráficos e imagens.",
                    }
                )
    return saida


def main() -> int:
    registros = extrair()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(registros, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"registros={len(registros)} saida={SAIDA}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
