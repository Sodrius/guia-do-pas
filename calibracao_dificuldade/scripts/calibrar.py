#!/usr/bin/env python3
from __future__ import annotations

import argparse
import copy
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

try:
    from .comum import gravar_json, ler_json, limitar
except ImportError:
    from comum import gravar_json, ler_json, limitar


RAIZ = Path(__file__).resolve().parents[1]
MODELO_PADRAO = RAIZ / "modelos" / "proxy_ssa_v0.1.0.json"
DIMENSOES = (
    "dominio_conteudo",
    "operacao_cognitiva",
    "etapas_dependentes",
    "informacao_representacao",
    "discriminacao_distratores",
)
NIVEIS_CONFIANCA = ("baixa", "media", "alta")


def faixa_por_acerto(acerto: float) -> str:
    if acerto >= 0.80:
        return "muito facil"
    if acerto >= 0.65:
        return "facil"
    if acerto >= 0.40:
        return "media"
    if acerto >= 0.20:
        return "dificil"
    return "muito dificil"


def validar_dimensoes(dimensoes: dict[str, Any]) -> int:
    ausentes = [nome for nome in DIMENSOES if nome not in dimensoes]
    if ausentes:
        raise ValueError(f"Dimensões ausentes: {', '.join(ausentes)}")
    extras = sorted(set(dimensoes) - set(DIMENSOES))
    if extras:
        raise ValueError(f"Dimensões desconhecidas: {', '.join(extras)}")
    for nome in DIMENSOES:
        valor = dimensoes[nome]
        if not isinstance(valor, int) or isinstance(valor, bool) or valor not in (0, 1, 2):
            raise ValueError(f"{nome} deve ser inteiro 0, 1 ou 2")
    return sum(dimensoes[nome] for nome in DIMENSOES)


def _curva_da_area(modelo: dict, area: str) -> tuple[dict, bool]:
    areas = modelo.get("areas", {})
    if area in areas:
        return areas[area], True
    return areas["_default"], False


def _interpolar(points: list[list[float]], x: float) -> float:
    ordenados = sorted(points, key=lambda ponto: ponto[0])
    if x <= ordenados[0][0]:
        return float(ordenados[0][1])
    if x >= ordenados[-1][0]:
        return float(ordenados[-1][1])
    for (x0, y0), (x1, y1) in zip(ordenados, ordenados[1:]):
        if x0 <= x <= x1:
            proporcao = (x - x0) / (x1 - x0)
            return float(y0 + proporcao * (y1 - y0))
    raise RuntimeError("Curva de calibração inválida")


def _confianca_inicial(modelo: dict, tem_area: bool, comparadores: int, espelho: bool) -> str:
    validado = modelo.get("validation", {}).get("status") == "validada"
    if not validado:
        return "baixa"
    if tem_area and 3 <= comparadores <= 6 and espelho:
        return "alta"
    return "media" if tem_area or comparadores >= 3 else "baixa"


def reduzir_confianca(nivel: str) -> str:
    if nivel not in NIVEIS_CONFIANCA:
        return nivel
    indice = NIVEIS_CONFIANCA.index(nivel)
    return NIVEIS_CONFIANCA[max(0, indice - 1)]


def calibrar_item(item: dict, modelo: dict) -> dict:
    obrigatorios = ("item_id", "localizacao", "fase", "area", "valido", "dimensoes")
    faltantes = [campo for campo in obrigatorios if campo not in item]
    if faltantes:
        raise ValueError(f"Campos obrigatórios ausentes: {', '.join(faltantes)}")

    total = validar_dimensoes(item["dimensoes"])
    base = {
        "item_id": item["item_id"],
        "localizacao": item["localizacao"],
        "fase": item["fase"],
        "area": item["area"],
        "validade": "valido" if item["valido"] else "nao_classificavel",
        "dimensoes": copy.deepcopy(item["dimensoes"]),
        "dificuldade_legitima": {
            "total_bruto": total,
            "evidencia": item.get("justificativa", ""),
        },
        "ruidos": copy.deepcopy(item.get("ruidos", [])),
        "comparadores": copy.deepcopy(item.get("comparadores", [])),
        "espelho": copy.deepcopy(item.get("espelho")),
        "selo": modelo["seal"],
        "versao_modelo": modelo["model_version"],
        "versao_fontes": modelo["source_version"],
    }
    if not item["valido"]:
        base.update(
            {
                "motivos_invalidade": item.get("motivos_invalidade", []),
                "nota_editorial": None,
                "acerto_previsto": None,
                "intervalo_acerto": None,
                "rotulo_acerto": None,
                "faixa": None,
                "confianca": "nao_aplicavel",
                "diferenca_espelho": None,
                "alinhamento_espelho": None,
            }
        )
        return base

    comparadores = item.get("comparadores", [])
    if len(comparadores) > 6:
        raise ValueError("Use no máximo seis comparadores por item")
    curva, tem_area = _curva_da_area(modelo, item["area"])
    previsto = limitar(_interpolar(curva["points"], total))
    confianca = _confianca_inicial(modelo, tem_area, len(comparadores), bool(item.get("espelho")))
    erro_base = float(curva.get("mae") or 0.18)
    largura = limitar(1.645 * erro_base + (0.05 if confianca == "baixa" else 0), 0.10, 0.35)
    espelho = item.get("espelho")
    diferenca = total - espelho["nota_editorial"] if espelho else None
    distancia = abs(diferenca) if diferenca is not None else None
    alinhamento = (
        "alinhada"
        if distancia is not None and distancia <= 1
        else "atencao"
        if distancia == 2
        else "desalinhada"
        if distancia is not None
        else None
    )
    base.update(
        {
            "nota_editorial": total,
            "acerto_previsto": round(previsto, 6),
            "intervalo_acerto": [round(limitar(previsto - largura), 6), round(limitar(previsto + largura), 6)],
            "rotulo_acerto": modelo["prediction_label"],
            "faixa": faixa_por_acerto(previsto),
            "confianca": confianca,
            "diferenca_espelho": diferenca,
            "alinhamento_espelho": alinhamento,
        }
    )
    return base


def _logito(probabilidade: float) -> float:
    p = limitar(probabilidade, 1e-6, 1 - 1e-6)
    return math.log(p / (1 - p))


def _logistica(valor: float) -> float:
    if valor >= 0:
        expoente = math.exp(-valor)
        return 1 / (1 + expoente)
    expoente = math.exp(valor)
    return expoente / (1 + expoente)


def ajustar_media_monotonicamente(probabilidades: list[float], alvo: float) -> list[float]:
    if not probabilidades:
        return []
    if not 0 <= alvo <= 1:
        raise ValueError("Resultado SSA agregado deve estar entre 0 e 1")
    if alvo == 0:
        return [0.0 for _ in probabilidades]
    if alvo == 1:
        return [1.0 for _ in probabilidades]
    logits = [_logito(valor) for valor in probabilidades]
    inferior, superior = -30.0, 30.0
    for _ in range(100):
        meio = (inferior + superior) / 2
        media_atual = sum(_logistica(logit + meio) for logit in logits) / len(logits)
        if media_atual < alvo:
            inferior = meio
        else:
            superior = meio
    deslocamento = (inferior + superior) / 2
    return [_logistica(logit + deslocamento) for logit in logits]


def _aplicar_restricao(resultados: list[dict], indices: list[int], alvo: float, nome: str) -> dict:
    validos = [indice for indice in indices if resultados[indice]["acerto_previsto"] is not None]
    if not validos:
        return {"grupo": nome, "aplicada": False, "motivo": "sem itens válidos"}
    antes = [resultados[indice]["acerto_previsto"] for indice in validos]
    media_antes = statistics.fmean(antes)
    ajustados = ajustar_media_monotonicamente(antes, alvo)
    discrepancia = abs(media_antes - alvo)
    for indice, novo in zip(validos, ajustados):
        resultado = resultados[indice]
        metade = (resultado["intervalo_acerto"][1] - resultado["intervalo_acerto"][0]) / 2
        resultado["acerto_previsto_pre_ajuste"] = resultado["acerto_previsto"]
        resultado["acerto_previsto"] = round(novo, 6)
        resultado["intervalo_acerto"] = [
            round(limitar(novo - metade), 6),
            round(limitar(novo + metade), 6),
        ]
        resultado["faixa"] = faixa_por_acerto(novo)
        resultado["ajuste_ssa"] = nome
        if discrepancia > 0.10:
            resultado["confianca"] = reduzir_confianca(resultado["confianca"])
    return {
        "grupo": nome,
        "aplicada": True,
        "n_itens": len(validos),
        "media_pre_ajuste": round(media_antes, 6),
        "alvo": round(alvo, 6),
        "discrepancia": round(discrepancia, 6),
        "reduziu_confianca": discrepancia > 0.10,
    }


def _resumo_grupo(resultados: list[dict]) -> dict:
    validos = [item for item in resultados if item["nota_editorial"] is not None]
    notas = [item["nota_editorial"] for item in validos]
    acertos = [item["acerto_previsto"] for item in validos]
    return {
        "n_itens": len(resultados),
        "n_validos": len(validos),
        "media_nota_editorial": round(statistics.fmean(notas), 6) if notas else None,
        "mediana_nota_editorial": statistics.median(notas) if notas else None,
        "media_acerto_previsto": round(statistics.fmean(acertos), 6) if acertos else None,
        "distribuicao_faixas": dict(sorted(Counter(item["faixa"] for item in validos).items())),
    }


def _sequencias(resultados: list[dict]) -> list[dict]:
    sequencias = []
    inicio = 0
    while inicio < len(resultados):
        faixa = resultados[inicio]["faixa"]
        fim = inicio + 1
        while fim < len(resultados) and resultados[fim]["faixa"] == faixa:
            fim += 1
        if faixa is not None and fim - inicio >= 3:
            sequencias.append(
                {
                    "faixa": faixa,
                    "inicio": resultados[inicio]["item_id"],
                    "fim": resultados[fim - 1]["item_id"],
                    "comprimento": fim - inicio,
                }
            )
        inicio = fim
    return sequencias


def calibrar_prova(prova: dict, modelo: dict) -> dict:
    if "prova_id" not in prova or not isinstance(prova.get("itens"), list):
        raise ValueError("A prova requer prova_id e uma lista itens")
    resultados = [calibrar_item(item, modelo) for item in prova["itens"]]
    restricoes = prova.get("resultados_ssa") or {}
    por_area = restricoes.get("por_area") or {}
    ajustes = []
    if por_area:
        indices_area = defaultdict(list)
        for indice, resultado in enumerate(resultados):
            indices_area[resultado["area"]].append(indice)
        for area, alvo in sorted(por_area.items()):
            ajustes.append(_aplicar_restricao(resultados, indices_area.get(area, []), float(alvo), f"area:{area}"))
    elif restricoes.get("geral") is not None:
        ajustes.append(_aplicar_restricao(resultados, list(range(len(resultados))), float(restricoes["geral"]), "geral"))

    validos = [item for item in resultados if item["acerto_previsto"] is not None]
    diagnostico_geral = None
    if restricoes.get("geral") is not None and validos:
        media_final = statistics.fmean(item["acerto_previsto"] for item in validos)
        diagnostico_geral = {
            "media_prevista_final": round(media_final, 6),
            "resultado_ssa": float(restricoes["geral"]),
            "discrepancia": round(abs(media_final - float(restricoes["geral"])), 6),
            "natureza": "diagnostico" if por_area else "restricao_aplicada",
        }

    por_area_saida = {}
    grupos = defaultdict(list)
    for resultado in resultados:
        grupos[resultado["area"]].append(resultado)
    for area, itens in sorted(grupos.items()):
        por_area_saida[area] = _resumo_grupo(itens)

    return {
        "prova_id": prova["prova_id"],
        "selo": modelo["seal"],
        "rotulo_acerto": modelo["prediction_label"],
        "versao_modelo": modelo["model_version"],
        "versao_fontes": modelo["source_version"],
        "perfil_geral": _resumo_grupo(resultados),
        "perfil_por_area": por_area_saida,
        "ajustes_ssa": ajustes,
        "diagnostico_resultado_geral": diagnostico_geral,
        "sequencias_de_tres_ou_mais": _sequencias(resultados),
        "itens": resultados,
    }


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Calibra dificuldade editorial e acerto previsto.")
    parser.add_argument("modo", choices=("item", "prova"))
    parser.add_argument("--entrada", required=True, type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--modelo", type=Path, default=MODELO_PADRAO)
    return parser


def main() -> int:
    argumentos = construir_parser().parse_args()
    modelo = ler_json(argumentos.modelo)
    entrada = ler_json(argumentos.entrada)
    resultado = calibrar_item(entrada, modelo) if argumentos.modo == "item" else calibrar_prova(entrada, modelo)
    gravar_json(argumentos.saida, resultado)
    print(f"Resultado gravado em {argumentos.saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
