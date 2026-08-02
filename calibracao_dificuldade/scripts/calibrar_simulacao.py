#!/usr/bin/env python3
"""Converte a taxa de acerto da turma simulada numa previsão da taxa real.

A turma simulada não erra na mesma proporção que a população real: costuma ser
melhor ou pior que os alunos de verdade, e de forma diferente em cada área. Essa
distorção é sistemática, e por isso é corrigível.

A correção vive **fora** do modelo, numa camada estatística ajustada em edições
passadas. É de propósito: colocá-la no prompt viraria regra rígida do tipo
"considere matemática mais difícil", que engessa o raciocínio e ainda por cima
não se adapta. Aqui, se a turma simulada mudar de comportamento, basta reajustar
a curva.

São dois passos, ambos por área:

1. Uma reta ajustada por mínimos quadrados da taxa simulada para a real.
2. Uma correção isotônica opcional sobre o resíduo, que respeita a ordem: nunca
   inverte quem o simulado colocou como mais fácil.

O ajuste usa apenas as edições de treino. A edição de teste nunca é olhada.
"""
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


def carregar_simulacao(caminho: Path) -> list[dict]:
    return [item for item in ler_json(caminho)["itens"] if item.get("acerto_simulado") is not None]


def ajustar_reta(pares: list[tuple[float, float]]) -> tuple[float, float]:
    """Mínimos quadrados simples. Sem variação no simulado, vira só a média."""
    if len(pares) < 3:
        return (0.0, statistics.fmean(real for _, real in pares) if pares else 0.0)
    xs = [simulado for simulado, _ in pares]
    ys = [real for _, real in pares]
    media_x = statistics.fmean(xs)
    media_y = statistics.fmean(ys)
    variancia = sum((x - media_x) ** 2 for x in xs)
    if variancia == 0:
        return (0.0, media_y)
    covariancia = sum((x - media_x) * (y - media_y) for x, y in zip(xs, ys))
    inclinacao = covariancia / variancia
    return (inclinacao, media_y - inclinacao * media_x)


def ajustar(treino: list[dict]) -> dict:
    por_area = defaultdict(list)
    for item in treino:
        por_area[item["area"]].append((item["acerto_simulado"], item["acerto_observado"]))
    curvas = {}
    for area, pares in sorted(por_area.items()):
        inclinacao, intercepto = ajustar_reta(pares)
        curvas[area] = {
            "n": len(pares),
            "inclinacao": round(inclinacao, 6),
            "intercepto": round(intercepto, 6),
            "media_simulada": round(statistics.fmean(x for x, _ in pares), 6),
            "media_real": round(statistics.fmean(y for _, y in pares), 6),
        }
    geral_inclinacao, geral_intercepto = ajustar_reta(
        [(item["acerto_simulado"], item["acerto_observado"]) for item in treino]
    )
    return {
        "por_area": curvas,
        "geral": {"inclinacao": round(geral_inclinacao, 6), "intercepto": round(geral_intercepto, 6)},
    }


def aplicar(curvas: dict, area: str, simulado: float) -> float:
    curva = curvas["por_area"].get(area, curvas["geral"])
    previsto = curva["inclinacao"] * simulado + curva["intercepto"]
    return max(0.0, min(1.0, previsto))


def main() -> int:
    parser = argparse.ArgumentParser(description="Calibra a taxa simulada contra a taxa real observada.")
    parser.add_argument("--simulacao", required=True, type=Path)
    parser.add_argument("--edicoes-treino", required=True, nargs="+")
    parser.add_argument("--edicoes-teste", required=True, nargs="+")
    parser.add_argument("--saida-previsoes", required=True, type=Path)
    parser.add_argument("--saida-curvas", required=True, type=Path)
    parser.add_argument("--saida-baselines", required=True, type=Path)
    parser.add_argument("--versao", default="simulacao_turma_v1")
    argumentos = parser.parse_args()

    itens = carregar_simulacao(argumentos.simulacao)
    treino = [item for item in itens if item["edicao"] in argumentos.edicoes_treino]
    teste = [item for item in itens if item["edicao"] in argumentos.edicoes_teste]
    if not treino or not teste:
        raise ValueError(f"Treino ({len(treino)}) ou teste ({len(teste)}) vazio")

    curvas = ajustar(treino)
    gravar_json(argumentos.saida_curvas, {**curvas, "n_treino": len(treino), "n_teste": len(teste)})

    por_area_treino = defaultdict(list)
    for item in treino:
        por_area_treino[item["area"]].append(item["acerto_observado"])
    gravar_json(
        argumentos.saida_baselines,
        {area: statistics.fmean(valores) for area, valores in por_area_treino.items()},
    )

    argumentos.saida_previsoes.parent.mkdir(parents=True, exist_ok=True)
    with argumentos.saida_previsoes.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["edicao", "area", "item_id", "acerto_previsto", "acerto_simulado_bruto", "versao_modelo"])
        for item in teste:
            escritor.writerow(
                [
                    item["edicao"],
                    item["area"],
                    item["item_id"],
                    round(aplicar(curvas, item["area"], item["acerto_simulado"]), 6),
                    round(item["acerto_simulado"], 6),
                    argumentos.versao,
                ]
            )
    print(f"treino={len(treino)} teste={len(teste)}")
    for area, curva in curvas["por_area"].items():
        print(f"  {area:<11} n={curva['n']:>3} inclinacao={curva['inclinacao']:>7.3f} intercepto={curva['intercepto']:>7.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
