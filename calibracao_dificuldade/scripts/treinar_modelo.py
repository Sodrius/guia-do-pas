#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

try:
    from .comum import gravar_json, limitar
except ImportError:
    from comum import gravar_json, limitar


VERDADEIROS = {"1", "true", "sim", "yes", "y"}


def _verdadeiro(valor: str) -> bool:
    return valor.strip().lower() in VERDADEIROS


def ler_itens(caminho: Path) -> list[dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        exigidas = {"edicao", "area", "rubric_score", "taxa_acerto", "comparavel_ssa1"}
        ausentes = exigidas - set(leitor.fieldnames or [])
        if ausentes:
            raise ValueError(f"Colunas ausentes: {', '.join(sorted(ausentes))}")
        saida = []
        for numero, linha in enumerate(leitor, start=2):
            if not _verdadeiro(linha["comparavel_ssa1"]):
                continue
            try:
                nota = int(linha["rubric_score"])
                acerto = float(linha["taxa_acerto"])
            except ValueError as erro:
                raise ValueError(f"Linha {numero}: nota ou taxa inválida") from erro
            if not 0 <= nota <= 10 or not 0 <= acerto <= 1:
                raise ValueError(f"Linha {numero}: valores fora do intervalo")
            saida.append(
                {
                    "edicao": linha["edicao"].strip(),
                    "area": linha["area"].strip(),
                    "score": nota,
                    "accuracy": acerto,
                }
            )
    return saida


def ajustar_isotonica_decrescente(registros: list[dict]) -> list[list[float]]:
    por_nota: dict[int, list[float]] = defaultdict(list)
    for registro in registros:
        por_nota[registro["score"]].append(registro["accuracy"])
    blocos = []
    for nota in sorted(por_nota):
        valores = por_nota[nota]
        blocos.append(
            {
                "min": nota,
                "max": nota,
                "weight": len(valores),
                "mean": statistics.fmean(valores),
            }
        )
        while len(blocos) >= 2 and blocos[-2]["mean"] < blocos[-1]["mean"]:
            direita = blocos.pop()
            esquerda = blocos.pop()
            peso = esquerda["weight"] + direita["weight"]
            blocos.append(
                {
                    "min": esquerda["min"],
                    "max": direita["max"],
                    "weight": peso,
                    "mean": (
                        esquerda["mean"] * esquerda["weight"] + direita["mean"] * direita["weight"]
                    )
                    / peso,
                }
            )

    ancoras = []
    for bloco in blocos:
        centro = (bloco["min"] + bloco["max"]) / 2
        ancoras.append((centro, bloco["mean"]))

    def prever(nota: int) -> float:
        if nota <= ancoras[0][0]:
            return ancoras[0][1]
        if nota >= ancoras[-1][0]:
            return ancoras[-1][1]
        for (x0, y0), (x1, y1) in zip(ancoras, ancoras[1:]):
            if x0 <= nota <= x1:
                fracao = (nota - x0) / (x1 - x0)
                return y0 + fracao * (y1 - y0)
        raise RuntimeError("Falha de interpolação")

    return [[nota, round(limitar(prever(nota)), 8)] for nota in range(11)]


def _prever(points: list[list[float]], nota: int) -> float:
    return float(points[nota][1])


def _ranks(valores: list[float]) -> list[float]:
    ordem = sorted(range(len(valores)), key=lambda indice: valores[indice])
    ranks = [0.0] * len(valores)
    inicio = 0
    while inicio < len(ordem):
        fim = inicio + 1
        while fim < len(ordem) and valores[ordem[fim]] == valores[ordem[inicio]]:
            fim += 1
        rank_medio = ((inicio + 1) + fim) / 2
        for posicao in range(inicio, fim):
            ranks[ordem[posicao]] = rank_medio
        inicio = fim
    return ranks


def spearman(x: list[float], y: list[float]) -> float | None:
    if len(x) < 2:
        return None
    rx, ry = _ranks(x), _ranks(y)
    media_x, media_y = statistics.fmean(rx), statistics.fmean(ry)
    numerador = sum((a - media_x) * (b - media_y) for a, b in zip(rx, ry))
    denominador = math.sqrt(
        sum((a - media_x) ** 2 for a in rx) * sum((b - media_y) ** 2 for b in ry)
    )
    return numerador / denominador if denominador else None


def treinar_modelo(
    registros: list[dict],
    edicao_teste: str,
    versao: str,
    versao_fontes: str,
) -> dict:
    treino = [registro for registro in registros if registro["edicao"] != edicao_teste]
    teste = [registro for registro in registros if registro["edicao"] == edicao_teste]
    if not treino:
        raise ValueError("O conjunto de treino ficou vazio")

    areas = {}
    agrupados = defaultdict(list)
    for registro in treino:
        agrupados[registro["area"]].append(registro)
    agrupados["_default"] = treino
    for area, itens in sorted(agrupados.items()):
        if len(itens) < 3:
            continue
        points = ajustar_isotonica_decrescente(itens)
        erros_treino = [abs(_prever(points, item["score"]) - item["accuracy"]) for item in itens]
        areas[area] = {
            "origin": "isotonica_enem_comparavel_ssa1",
            "n": len(itens),
            "mae": round(statistics.fmean(erros_treino), 8),
            "points": points,
        }
    if "_default" not in areas:
        raise ValueError("São necessários pelo menos três itens comparáveis no treino")

    observados, previstos = [], []
    por_area_teste = defaultdict(list)
    for item in teste:
        curva = areas.get(item["area"], areas["_default"])
        previsto = _prever(curva["points"], item["score"])
        previstos.append(previsto)
        observados.append(item["accuracy"])
        por_area_teste[item["area"]].append((previsto, item["accuracy"]))

    mae = statistics.fmean(abs(p - o) for p, o in zip(previstos, observados)) if teste else None
    rho = spearman(previstos, observados) if teste else None
    validada = mae is not None and rho is not None and mae <= 0.15 and rho >= 0.50
    metricas_area = {}
    for area, pares in sorted(por_area_teste.items()):
        p = [par[0] for par in pares]
        o = [par[1] for par in pares]
        metricas_area[area] = {
            "n": len(pares),
            "mae": round(statistics.fmean(abs(a - b) for a, b in pares), 8),
            "spearman": None if len(pares) < 2 else spearman(p, o),
        }

    return {
        "model_version": versao,
        "source_version": versao_fontes,
        "seal": "proxy SSA",
        "prediction_label": "estimativa provisória",
        "validation": {
            "status": "validada" if validada else "nao_validada",
            "label": "calibração ENEM validada" if validada else "calibração ENEM não validada",
            "holdout_edition": edicao_teste,
            "n_train": len(treino),
            "n_holdout": len(teste),
            "mae": None if mae is None else round(mae, 8),
            "spearman": None if rho is None else round(rho, 8),
            "by_area": metricas_area,
            "criteria": {"max_mae": 0.15, "min_spearman": 0.50},
        },
        "areas": areas,
        "sources": [
            {
                "institution": "Inep",
                "edition": sorted({item["edicao"] for item in registros}),
                "phase": "ENEM",
                "application": "normalizada",
                "area": sorted({item["area"] for item in registros}),
                "source": "tabela de itens informada na linha de comando",
                "score_formula": "taxa clássica de acerto; curva isotônica decrescente por área",
                "confidence": "depende da validação retida",
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Treina curva monotônica com uma edição ENEM retida.")
    parser.add_argument("--itens", required=True, type=Path)
    parser.add_argument("--edicao-teste", required=True)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--versao", default="0.2.0-enem")
    parser.add_argument("--versao-fontes", default="fontes-nao-informada")
    argumentos = parser.parse_args()
    registros = ler_itens(argumentos.itens)
    modelo = treinar_modelo(registros, argumentos.edicao_teste, argumentos.versao, argumentos.versao_fontes)
    gravar_json(argumentos.saida, modelo)
    validacao = modelo["validation"]
    print(
        f"{validacao['label']}: n_teste={validacao['n_holdout']}, "
        f"MAE={validacao['mae']}, Spearman={validacao['spearman']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
