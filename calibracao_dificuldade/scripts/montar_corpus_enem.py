#!/usr/bin/env python3
"""Junta enunciado e dificuldade observada num corpus único de aferição.

Entradas: o CSV de itens processados (taxa de acerto, TRI oficial) e um ou mais
JSONs de texto vinculado. Saída: um registro por item contendo tudo que um
estimador precisa ver e tudo contra o que ele será medido.

O corte por `--n-minimo` existe porque os microdados incluem aplicações com
poucos respondentes, cuja taxa de acerto tem ruído grande demais para servir de
alvo.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

try:
    from .comum import gravar_json, ler_json
except ImportError:
    from comum import gravar_json, ler_json


def carregar_metricas(caminho: Path, n_minimo: int, incluir_anulados: bool) -> dict[str, dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    metricas = {}
    for linha in linhas:
        if not incluir_anulados and (linha.get("aplicacao") or "").strip() == "anulado":
            continue
        if int(linha.get("n_respostas") or 0) < n_minimo:
            continue
        registro = {
            "edicao": linha["edicao"],
            "area": linha["area"],
            "item_id": linha["item_id"],
            "gabarito": linha["gabarito"],
            "taxa_acerto": float(linha["taxa_acerto"]),
            "taxa_omissao": float(linha["taxa_omissao"]),
            "n_respostas": int(linha["n_respostas"]),
        }
        try:
            registro["distribuicao_alternativas"] = json.loads(linha.get("distribuicao_alternativas") or "{}")
        except json.JSONDecodeError:
            registro["distribuicao_alternativas"] = {}
        for chave in ("tri_a", "tri_b", "tri_c"):
            bruto = (linha.get(chave) or "").strip()
            registro[chave] = float(bruto) if bruto else None
        metricas[linha["item_id"]] = registro
    return metricas


def montar(metricas: dict[str, dict], textos: list[dict]) -> tuple[list[dict], dict]:
    por_item = {}
    for item in textos:
        # Um mesmo item pode vir de mais de um caderno; o texto é o mesmo.
        por_item.setdefault(item["item_id"], item)

    corpus = []
    sem_texto = []
    for item_id, metrica in sorted(metricas.items()):
        texto = por_item.get(item_id)
        if texto is None:
            sem_texto.append({"item_id": item_id, "area": metrica["area"]})
            continue
        corpus.append(
            {
                **metrica,
                "lingua": texto["lingua"],
                "posicao_na_area": texto["posicao_na_area"],
                "provavel_dependencia_de_imagem": texto["provavel_dependencia_de_imagem"],
                "n_caracteres_enunciado": texto["n_caracteres_enunciado"],
                "enunciado": texto["enunciado"],
                "alternativas": texto["alternativas"],
            }
        )

    texto_sem_metrica = sorted(set(por_item) - set(metricas))
    por_area = {}
    for item in corpus:
        por_area.setdefault(item["area"], 0)
        por_area[item["area"]] += 1
    auditoria = {
        "itens_no_corpus": len(corpus),
        "por_area": dict(sorted(por_area.items())),
        "com_metrica_sem_texto": sem_texto,
        "com_texto_sem_metrica": texto_sem_metrica,
        "provavel_dependencia_de_imagem": sum(1 for item in corpus if item["provavel_dependencia_de_imagem"]),
        "com_parametro_tri": sum(1 for item in corpus if item["tri_b"] is not None),
    }
    return corpus, auditoria


def main() -> int:
    parser = argparse.ArgumentParser(description="Monta o corpus de aferição unindo texto e dificuldade.")
    parser.add_argument("--itens", required=True, type=Path)
    parser.add_argument("--textos", required=True, nargs="+", type=Path)
    parser.add_argument("--n-minimo", type=int, default=1000)
    parser.add_argument("--incluir-anulados", action="store_true")
    parser.add_argument("--saida", required=True, type=Path)
    argumentos = parser.parse_args()

    textos = []
    for caminho in argumentos.textos:
        textos.extend(ler_json(caminho)["itens"])
    metricas = carregar_metricas(argumentos.itens, argumentos.n_minimo, argumentos.incluir_anulados)
    corpus, auditoria = montar(metricas, textos)
    gravar_json(argumentos.saida, {"auditoria": auditoria, "itens": corpus})
    print(
        f"{auditoria['itens_no_corpus']} itens no corpus "
        f"({auditoria['por_area']}); "
        f"{len(auditoria['com_metrica_sem_texto'])} sem texto; "
        f"{auditoria['com_parametro_tri']} com TRI oficial"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
