#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import statistics
from collections import defaultdict
from pathlib import Path

try:
    from .comum import gravar_json, ler_json
except ImportError:
    from comum import gravar_json, ler_json


COLUNAS = {
    "aplicacao_id",
    "item_id",
    "area",
    "acerto_previsto",
    "baseline_area",
    "versao_modelo",
    "congelada_em",
}


def carregar_previsoes(caminho: Path) -> list[dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        ausentes = COLUNAS - set(leitor.fieldnames or [])
        if ausentes:
            raise ValueError(f"Previsões sem colunas: {', '.join(sorted(ausentes))}")
        registros = []
        for numero, linha in enumerate(leitor, start=2):
            if not linha["versao_modelo"].strip() or not linha["congelada_em"].strip():
                raise ValueError(f"Linha {numero}: previsão não está versionada e congelada")
            previsto = float(linha["acerto_previsto"])
            baseline = float(linha["baseline_area"])
            if not 0 <= previsto <= 1 or not 0 <= baseline <= 1:
                raise ValueError(f"Linha {numero}: percentual fora de 0 a 1")
            registros.append(
                {
                    "aplicacao_id": linha["aplicacao_id"].strip(),
                    "item_id": linha["item_id"].strip(),
                    "area": linha["area"].strip(),
                    "acerto_previsto": previsto,
                    "baseline_area": baseline,
                    "versao_modelo": linha["versao_modelo"].strip(),
                    "congelada_em": linha["congelada_em"].strip(),
                }
            )
    return registros


def avaliar(previsoes: list[dict], observado: dict) -> dict:
    taxas = {
        (item["aplicacao_id"], item["item_id"]): float(item["taxa_acerto"])
        for item in observado.get("itens", [])
    }
    pareados = []
    sem_observacao = []
    for previsao in previsoes:
        chave = (previsao["aplicacao_id"], previsao["item_id"])
        if chave not in taxas:
            sem_observacao.append({"aplicacao_id": chave[0], "item_id": chave[1]})
            continue
        pareados.append(
            {
                **previsao,
                "acerto_observado": taxas[chave],
                "erro_absoluto": abs(previsao["acerto_previsto"] - taxas[chave]),
                "erro_baseline": abs(previsao["baseline_area"] - taxas[chave]),
            }
        )
    if not pareados:
        raise ValueError("Nenhuma previsão pôde ser pareada com resultados observados")

    por_area = {}
    grupos = defaultdict(list)
    for item in pareados:
        grupos[item["area"]].append(item)
    for area, itens in sorted(grupos.items()):
        mae_modelo = statistics.fmean(item["erro_absoluto"] for item in itens)
        mae_baseline = statistics.fmean(item["erro_baseline"] for item in itens)
        por_area[area] = {
            "n_itens": len(itens),
            "mae_modelo": round(mae_modelo, 8),
            "mae_baseline": round(mae_baseline, 8),
            "superou_baseline": mae_modelo < mae_baseline,
        }

    mae = statistics.fmean(item["erro_absoluto"] for item in pareados)
    respondentes = int(observado.get("n_usuarios_anonimos", 0))
    supera_todas = all(metrica["superou_baseline"] for metrica in por_area.values())
    elegivel = respondentes > 200 and mae <= 0.12 and supera_todas
    return {
        "selo_resultante": "calibrado no Guia do PAS" if elegivel else "proxy SSA",
        "criterios": {
            "mais_de_200_respondentes": respondentes > 200,
            "mae_ate_12pp": mae <= 0.12,
            "superou_baselines_em_todas_as_areas": supera_todas,
        },
        "n_respondentes_anonimos": respondentes,
        "n_previsoes": len(previsoes),
        "n_pareadas": len(pareados),
        "mae_geral": round(mae, 8),
        "por_area": por_area,
        "sem_observacao": sem_observacao,
        "versoes_avaliadas": sorted({item["versao_modelo"] for item in pareados}),
        "previsoes_congeladas_em": sorted({item["congelada_em"] for item in pareados}),
        "historico": "as previsões de entrada foram somente lidas e não foram reescritas",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Avalia previsões congeladas contra respostas anônimas agregadas.")
    parser.add_argument("--previsoes", required=True, type=Path)
    parser.add_argument("--observado", required=True, type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    argumentos = parser.parse_args()
    resultado = avaliar(carregar_previsoes(argumentos.previsoes), ler_json(argumentos.observado))
    gravar_json(argumentos.saida, resultado)
    print(f"{resultado['selo_resultante']}: MAE={resultado['mae_geral']}, n={resultado['n_respondentes_anonimos']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
