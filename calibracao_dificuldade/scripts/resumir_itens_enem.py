#!/usr/bin/env python3
"""Descreve um conjunto de itens ENEM processados e checa sua coerência interna.

Serve a dois propósitos: conhecer o banco de aferição antes de prever qualquer
coisa (quanto varia a taxa de acerto, qual é o baseline a bater) e confirmar que
o processamento não se desalinhou, comparando a taxa de acerto empírica com o
parâmetro `b` oficial da TRI, que vem do Inep e é estimado por outro caminho.

Correlação fortemente negativa entre `taxa_acerto` e `tri_b` é o esperado: quanto
maior o `b`, mais difícil o item. Correlação fraca indica mapeamento errado.
"""
from __future__ import annotations

import argparse
import csv
import statistics
from collections import defaultdict
from pathlib import Path

try:
    from .avaliar_benchmark_enem import pearson, spearman
    from .comum import gravar_json, quantil
except ImportError:
    from avaliar_benchmark_enem import pearson, spearman
    from comum import gravar_json, quantil


def carregar(caminho: Path, n_minimo: int, incluir_anulados: bool) -> list[dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    itens = []
    for linha in linhas:
        if not incluir_anulados and (linha.get("aplicacao") or "").strip() == "anulado":
            continue
        if int(linha.get("n_respostas") or 0) < n_minimo:
            continue
        registro = {
            "area": linha["area"],
            "item_id": linha["item_id"],
            "taxa_acerto": float(linha["taxa_acerto"]),
            "taxa_omissao": float(linha["taxa_omissao"]),
            "n_respostas": int(linha["n_respostas"]),
        }
        bruto = (linha.get("tri_b") or "").strip()
        registro["tri_b"] = float(bruto) if bruto else None
        itens.append(registro)
    return itens


def _distribuicao(valores: list[float]) -> dict:
    return {
        "n": len(valores),
        "media": round(statistics.fmean(valores), 4),
        "desvio_padrao": round(statistics.pstdev(valores), 4) if len(valores) > 1 else 0.0,
        "minimo": round(min(valores), 4),
        "p10": round(quantil(valores, 0.10), 4),
        "mediana": round(quantil(valores, 0.50), 4),
        "p90": round(quantil(valores, 0.90), 4),
        "maximo": round(max(valores), 4),
    }


def resumir(itens: list[dict]) -> dict:
    if not itens:
        raise ValueError("Nenhum item restou depois dos filtros")
    taxas = [item["taxa_acerto"] for item in itens]

    por_area = {}
    grupos = defaultdict(list)
    for item in itens:
        grupos[item["area"]].append(item)
    for area, itens_area in sorted(grupos.items()):
        valores = [item["taxa_acerto"] for item in itens_area]
        # O erro absoluto médio de quem chuta a média da área: é este o número
        # que qualquer estimador precisa bater para ter alguma utilidade.
        media_area = statistics.fmean(valores)
        por_area[area] = {
            **_distribuicao(valores),
            "mae_de_prever_a_media": round(statistics.fmean(abs(valor - media_area) for valor in valores), 4),
            "omissao_media": round(statistics.fmean(item["taxa_omissao"] for item in itens_area), 4),
        }

    com_b = [item for item in itens if item["tri_b"] is not None]
    coerencia = {"itens_com_parametro_b": len(com_b)}
    if len(com_b) >= 3:
        taxas_b = [item["taxa_acerto"] for item in com_b]
        bes = [item["tri_b"] for item in com_b]
        correlacao = spearman(taxas_b, bes)
        coerencia["spearman_taxa_acerto_x_tri_b"] = round(correlacao, 4) if correlacao is not None else None
        correlacao_linear = pearson(taxas_b, bes)
        coerencia["pearson_taxa_acerto_x_tri_b"] = round(correlacao_linear, 4) if correlacao_linear is not None else None
        coerencia["leitura"] = (
            "esperado fortemente negativo; valor fraco ou positivo indica desalinhamento "
            "entre posição, item e gabarito"
        )
        coerencia["coerente"] = correlacao is not None and correlacao <= -0.5

    return {
        "n_itens": len(itens),
        "n_respostas_total": sum(item["n_respostas"] for item in itens),
        "taxa_acerto_geral": _distribuicao(taxas),
        "por_area": por_area,
        "coerencia_com_tri_oficial": coerencia,
        "itens_mais_faceis": [
            {"item_id": item["item_id"], "area": item["area"], "taxa_acerto": round(item["taxa_acerto"], 4)}
            for item in sorted(itens, key=lambda item: -item["taxa_acerto"])[:10]
        ],
        "itens_mais_dificeis": [
            {"item_id": item["item_id"], "area": item["area"], "taxa_acerto": round(item["taxa_acerto"], 4)}
            for item in sorted(itens, key=lambda item: item["taxa_acerto"])[:10]
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Resume itens ENEM processados e checa coerência com a TRI oficial.")
    parser.add_argument("--itens", required=True, type=Path)
    parser.add_argument("--n-minimo", type=int, default=1000)
    parser.add_argument("--incluir-anulados", action="store_true")
    parser.add_argument("--saida", type=Path)
    argumentos = parser.parse_args()

    resumo = resumir(carregar(argumentos.itens, argumentos.n_minimo, argumentos.incluir_anulados))
    if argumentos.saida:
        gravar_json(argumentos.saida, resumo)
    coerencia = resumo["coerencia_com_tri_oficial"]
    print(f"{resumo['n_itens']} itens, taxa de acerto média {resumo['taxa_acerto_geral']['media']}")
    if "spearman_taxa_acerto_x_tri_b" in coerencia:
        print(
            f"coerência com a TRI oficial: spearman={coerencia['spearman_taxa_acerto_x_tri_b']} "
            f"({'ok' if coerencia['coerente'] else 'SUSPEITO'})"
        )
    for area, metricas in resumo["por_area"].items():
        print(
            f"  {area:<11} n={metricas['n']:>4} media={metricas['media']:.3f} "
            f"dp={metricas['desvio_padrao']:.3f} mae_da_media={metricas['mae_de_prever_a_media']:.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
