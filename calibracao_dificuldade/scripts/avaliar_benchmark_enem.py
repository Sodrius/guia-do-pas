#!/usr/bin/env python3
"""Compara previsões de dificuldade contra a taxa de acerto observada no ENEM.

Diferente de `avaliar_previsoes.py`, que julga uma aplicação real do Guia do PAS
e decide o selo operacional, este script existe para desenvolvimento do
estimador: mede ordenação (Spearman), erro (MAE/RMSE) e calibração por faixa,
sempre contra baselines explícitos. Nenhum resultado daqui promove modelo.
"""
from __future__ import annotations

import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

try:
    from .comum import gravar_json, media
except ImportError:
    from comum import gravar_json, media


COLUNAS_PREVISOES = {"edicao", "area", "item_id", "acerto_previsto"}
COLUNAS_ITENS = {"edicao", "area", "item_id", "taxa_acerto"}


def _ler_csv(caminho: Path) -> list[dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def _chave(linha: dict) -> tuple[str, str, str]:
    return (linha["edicao"].strip(), linha["area"].strip(), linha["item_id"].strip())


def carregar_itens(caminho: Path, n_minimo: int = 0, incluir_anulados: bool = False) -> dict[tuple[str, str, str], dict]:
    linhas = _ler_csv(caminho)
    if linhas and COLUNAS_ITENS - set(linhas[0]):
        ausentes = COLUNAS_ITENS - set(linhas[0])
        raise ValueError(f"Itens sem colunas: {', '.join(sorted(ausentes))}")
    itens = {}
    for numero, linha in enumerate(linhas, start=2):
        # A taxa de acerto de um item anulado não descreve dificuldade.
        if not incluir_anulados and (linha.get("aplicacao") or "").strip() == "anulado":
            continue
        n_respostas = int(linha.get("n_respostas") or 0)
        if n_respostas < n_minimo:
            continue
        taxa = float(linha["taxa_acerto"])
        if not 0 <= taxa <= 1:
            raise ValueError(f"Itens, linha {numero}: taxa_acerto fora de 0 a 1")
        itens[_chave(linha)] = {
            "taxa_acerto": taxa,
            "n_respostas": n_respostas,
            "area": linha["area"].strip(),
        }
    return itens


def carregar_previsoes(caminho: Path) -> list[dict]:
    linhas = _ler_csv(caminho)
    if not linhas:
        raise ValueError("Arquivo de previsões vazio")
    ausentes = COLUNAS_PREVISOES - set(linhas[0])
    if ausentes:
        raise ValueError(f"Previsões sem colunas: {', '.join(sorted(ausentes))}")
    previsoes = []
    for numero, linha in enumerate(linhas, start=2):
        previsto = float(linha["acerto_previsto"])
        if not 0 <= previsto <= 1:
            raise ValueError(f"Previsões, linha {numero}: acerto_previsto fora de 0 a 1")
        previsoes.append(
            {
                "chave": _chave(linha),
                "edicao": linha["edicao"].strip(),
                "area": linha["area"].strip(),
                "item_id": linha["item_id"].strip(),
                "acerto_previsto": previsto,
                "versao_modelo": (linha.get("versao_modelo") or "").strip(),
            }
        )
    return previsoes


def _postos(valores: list[float]) -> list[float]:
    """Postos médios, com empates resolvidos pela média das posições."""
    indexados = sorted(range(len(valores)), key=lambda i: valores[i])
    postos = [0.0] * len(valores)
    inicio = 0
    while inicio < len(indexados):
        fim = inicio
        while fim + 1 < len(indexados) and valores[indexados[fim + 1]] == valores[indexados[inicio]]:
            fim += 1
        posto_medio = (inicio + fim) / 2 + 1
        for posicao in range(inicio, fim + 1):
            postos[indexados[posicao]] = posto_medio
        inicio = fim + 1
    return postos


def pearson(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) < 3:
        return None
    media_x = statistics.fmean(xs)
    media_y = statistics.fmean(ys)
    numerador = sum((x - media_x) * (y - media_y) for x, y in zip(xs, ys))
    denom_x = math.sqrt(sum((x - media_x) ** 2 for x in xs))
    denom_y = math.sqrt(sum((y - media_y) ** 2 for y in ys))
    if denom_x == 0 or denom_y == 0:
        return None
    return numerador / (denom_x * denom_y)


def spearman(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) < 3:
        return None
    return pearson(_postos(xs), _postos(ys))


def _erros(pares: list[tuple[float, float]]) -> dict:
    mae = statistics.fmean(abs(previsto - observado) for previsto, observado in pares)
    rmse = math.sqrt(statistics.fmean((previsto - observado) ** 2 for previsto, observado in pares))
    vies = statistics.fmean(previsto - observado for previsto, observado in pares)
    return {"mae": round(mae, 6), "rmse": round(rmse, 6), "vies": round(vies, 6)}


def _metricas(pareados: list[dict], chave_previsao: str) -> dict:
    pares = [(item[chave_previsao], item["acerto_observado"]) for item in pareados]
    previstos = [par[0] for par in pares]
    observados = [par[1] for par in pares]
    resultado = _erros(pares)
    correlacao_pearson = pearson(previstos, observados)
    correlacao_spearman = spearman(previstos, observados)
    resultado["pearson"] = round(correlacao_pearson, 6) if correlacao_pearson is not None else None
    resultado["spearman"] = round(correlacao_spearman, 6) if correlacao_spearman is not None else None
    return resultado


def spearman_dentro_da_area(pareados: list[dict]) -> float | None:
    """Correlação depois de descontar a média de cada área.

    A correlação global engana: ela recebe crédito só por saber que matemática é
    mais difícil que linguagens, o que qualquer tabela de médias já diz. O que
    interessa é ordenar itens dentro da mesma área, e é isso que sobra aqui.
    """
    medias_previsto = defaultdict(list)
    medias_observado = defaultdict(list)
    for item in pareados:
        medias_previsto[item["area"]].append(item["acerto_previsto"])
        medias_observado[item["area"]].append(item["acerto_observado"])
    centro_previsto = {area: statistics.fmean(valores) for area, valores in medias_previsto.items()}
    centro_observado = {area: statistics.fmean(valores) for area, valores in medias_observado.items()}
    desvios_previsto = [item["acerto_previsto"] - centro_previsto[item["area"]] for item in pareados]
    desvios_observado = [item["acerto_observado"] - centro_observado[item["area"]] for item in pareados]
    return spearman(desvios_previsto, desvios_observado)


def _calibracao_por_faixa(pareados: list[dict], n_faixas: int = 10) -> list[dict]:
    """Agrupa por previsão ordenada e compara média prevista x média observada."""
    if len(pareados) < n_faixas:
        return []
    ordenados = sorted(pareados, key=lambda item: item["acerto_previsto"])
    tamanho = len(ordenados) / n_faixas
    faixas = []
    for indice in range(n_faixas):
        inicio = int(round(indice * tamanho))
        fim = int(round((indice + 1) * tamanho))
        grupo = ordenados[inicio:fim]
        if not grupo:
            continue
        faixas.append(
            {
                "faixa": indice + 1,
                "n_itens": len(grupo),
                "previsto_medio": round(media(item["acerto_previsto"] for item in grupo), 6),
                "observado_medio": round(media(item["acerto_observado"] for item in grupo), 6),
            }
        )
    return faixas


def avaliar(
    previsoes: list[dict],
    itens: dict[tuple[str, str, str], dict],
    baselines_area: dict[str, float] | None = None,
) -> dict:
    pareados = []
    sem_observacao = []
    for previsao in previsoes:
        observado = itens.get(previsao["chave"])
        if observado is None:
            sem_observacao.append(
                {"edicao": previsao["edicao"], "area": previsao["area"], "item_id": previsao["item_id"]}
            )
            continue
        pareados.append({**previsao, "acerto_observado": observado["taxa_acerto"]})
    if len(pareados) < 3:
        raise ValueError("Menos de três previsões puderam ser pareadas com itens observados")

    # Baseline: a média da área. Quando não vier de fora, é calculada sobre os
    # próprios itens avaliados e fica marcada como otimista, porque usa a
    # resposta que o modelo deveria prever.
    if baselines_area is None:
        origem_baseline = "media_da_area_no_proprio_conjunto_avaliado (otimista)"
        por_area_observada = defaultdict(list)
        for item in pareados:
            por_area_observada[item["area"]].append(item["acerto_observado"])
        baselines_area = {area: media(valores) for area, valores in por_area_observada.items()}
    else:
        origem_baseline = "fornecido_externamente"

    media_geral = statistics.fmean(item["acerto_observado"] for item in pareados)
    for item in pareados:
        item["baseline_area"] = baselines_area.get(item["area"], media_geral)

    grupos = defaultdict(list)
    for item in pareados:
        grupos[item["area"]].append(item)

    por_area = {}
    for area, itens_area in sorted(grupos.items()):
        modelo = _metricas(itens_area, "acerto_previsto")
        baseline = _erros([(item["baseline_area"], item["acerto_observado"]) for item in itens_area])
        por_area[area] = {
            "n_itens": len(itens_area),
            "modelo": modelo,
            "baseline_area": baseline,
            "ganho_rmse_pp": round((baseline["rmse"] - modelo["rmse"]) * 100, 4),
            "superou_baseline": modelo["rmse"] < baseline["rmse"],
        }

    geral_modelo = _metricas(pareados, "acerto_previsto")
    geral_baseline = _erros([(item["baseline_area"], item["acerto_observado"]) for item in pareados])
    dentro = spearman_dentro_da_area(pareados)
    return {
        "aviso": "diagnóstico de desenvolvimento; não altera selo operacional nem promove modelo",
        "n_previsoes": len(previsoes),
        "n_pareadas": len(pareados),
        "n_sem_observacao": len(sem_observacao),
        "edicoes": sorted({item["edicao"] for item in pareados}),
        "versoes_modelo": sorted({item["versao_modelo"] for item in pareados if item["versao_modelo"]}),
        "origem_baseline": origem_baseline,
        "baselines_area": {area: round(valor, 6) for area, valor in sorted(baselines_area.items())},
        "metrica_principal": {
            "spearman_dentro_da_area": round(dentro, 6) if dentro is not None else None,
            "leitura": (
                "é esta que conta. A correlação global sobe sozinha só por acertar que uma área "
                "é mais difícil que outra, o que a tabela de médias já resolve"
            ),
        },
        "geral": {
            "modelo": geral_modelo,
            "baseline_area": geral_baseline,
            "ganho_rmse_pp": round((geral_baseline["rmse"] - geral_modelo["rmse"]) * 100, 4),
            "superou_baseline": geral_modelo["rmse"] < geral_baseline["rmse"],
        },
        "por_area": por_area,
        "calibracao_por_faixa": _calibracao_por_faixa(pareados),
        "sem_observacao": sem_observacao[:50],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Mede previsões de dificuldade contra taxas de acerto observadas do ENEM."
    )
    parser.add_argument("--previsoes", required=True, type=Path)
    parser.add_argument("--itens", required=True, type=Path, help="CSV gerado por processar_enem_normalizado.py")
    parser.add_argument(
        "--baselines",
        type=Path,
        help="JSON {area: taxa_media} vindo de outra edição; sem isso o baseline é otimista",
    )
    parser.add_argument("--n-minimo", type=int, default=0, help="descarta itens com menos respostas que isso")
    parser.add_argument("--incluir-anulados", action="store_true", help="mantém itens marcados como anulados")
    parser.add_argument("--saida", required=True, type=Path)
    argumentos = parser.parse_args()

    baselines = None
    if argumentos.baselines:
        try:
            from .comum import ler_json
        except ImportError:
            from comum import ler_json
        baselines = {area: float(valor) for area, valor in ler_json(argumentos.baselines).items()}

    resultado = avaliar(
        carregar_previsoes(argumentos.previsoes),
        carregar_itens(argumentos.itens, argumentos.n_minimo, argumentos.incluir_anulados),
        baselines,
    )
    gravar_json(argumentos.saida, resultado)
    geral = resultado["geral"]
    print(
        f"n={resultado['n_pareadas']} "
        f"spearman_dentro_da_area={resultado['metrica_principal']['spearman_dentro_da_area']} "
        f"(global {geral['modelo']['spearman']}) "
        f"rmse={geral['modelo']['rmse']} "
        f"(baseline {geral['baseline_area']['rmse']}) "
        f"ganho={geral['ganho_rmse_pp']}pp"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
