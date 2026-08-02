#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import itertools
import math
from collections import Counter, defaultdict
from pathlib import Path

try:
    from .comum import gravar_json, normalizar_texto
except ImportError:
    from comum import gravar_json, normalizar_texto


COLUNAS = {"aplicacao_id", "usuario_anonimo_id", "item_id", "resposta", "status"}
STATUS = {"respondida", "omitida", "ausente", "anulada"}
IDENTIFICADORES_PROIBIDOS = {
    "nome",
    "nomecompleto",
    "email",
    "e_mail",
    "cpf",
    "rg",
    "telefone",
    "celular",
    "endereco",
    "matricula",
    "ip",
    "ipaddress",
    "useragent",
    "data_nascimento",
    "datanascimento",
}


def _wilson(sucessos: int, total: int, z: float = 1.96) -> list[float] | None:
    if total == 0:
        return None
    p = sucessos / total
    denominador = 1 + z * z / total
    centro = (p + z * z / (2 * total)) / denominador
    margem = z * math.sqrt((p * (1 - p) + z * z / (4 * total)) / total) / denominador
    return [round(max(0.0, centro - margem), 8), round(min(1.0, centro + margem), 8)]


def _correlacao(x: list[float], y: list[float]) -> float | None:
    if len(x) < 3:
        return None
    media_x, media_y = sum(x) / len(x), sum(y) / len(y)
    numerador = sum((a - media_x) * (b - media_y) for a, b in zip(x, y))
    denominador = math.sqrt(
        sum((a - media_x) ** 2 for a in x) * sum((b - media_y) ** 2 for b in y)
    )
    return round(numerador / denominador, 8) if denominador else None


def carregar_gabarito(caminho: Path) -> dict[str, str]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        if not {"item_id", "gabarito"} <= set(leitor.fieldnames or []):
            raise ValueError("Gabarito requer item_id,gabarito")
        gabarito = {}
        for linha in leitor:
            item = linha["item_id"].strip()
            resposta = linha["gabarito"].strip().upper()
            if item in gabarito and gabarito[item] != resposta:
                raise ValueError(f"Gabarito duplicado e conflitante: {item}")
            gabarito[item] = resposta
    return gabarito


def carregar_respostas(caminho: Path, gabarito: dict[str, str]) -> list[dict]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        cabecalho = set(leitor.fieldnames or [])
        ausentes = COLUNAS - cabecalho
        if ausentes:
            raise ValueError(f"Respostas sem colunas: {', '.join(sorted(ausentes))}")
        proibidos = [campo for campo in cabecalho if normalizar_texto(campo) in IDENTIFICADORES_PROIBIDOS]
        if proibidos:
            raise ValueError(f"Campos de identificação pessoal proibidos: {', '.join(sorted(proibidos))}")
        registros = []
        vistos = set()
        for numero, linha in enumerate(leitor, start=2):
            chave = (
                linha["aplicacao_id"].strip(),
                linha["usuario_anonimo_id"].strip(),
                linha["item_id"].strip(),
            )
            if not all(chave):
                raise ValueError(f"Linha {numero}: IDs obrigatórios vazios")
            if chave in vistos:
                raise ValueError(f"Linha {numero}: resposta duplicada para aplicação, usuário e item")
            vistos.add(chave)
            status = linha["status"].strip().lower()
            if status not in STATUS:
                raise ValueError(f"Linha {numero}: status inválido {status!r}")
            if chave[2] not in gabarito and status not in {"anulada"}:
                raise ValueError(f"Linha {numero}: item sem gabarito {chave[2]}")
            resposta = linha["resposta"].strip().upper()
            if status == "respondida" and not resposta:
                raise ValueError(f"Linha {numero}: resposta vazia com status respondida")
            registros.append(
                {
                    "aplicacao": chave[0],
                    "usuario": chave[1],
                    "item": chave[2],
                    "resposta": resposta,
                    "status": status,
                    "correta": int(status == "respondida" and resposta == gabarito.get(chave[2])),
                }
            )
    return registros


def agregar(registros: list[dict], gabarito: dict[str, str]) -> dict:
    por_item = defaultdict(lambda: {"presentes": 0, "respondidas": 0, "omitidas": 0, "corretas": 0, "alt": Counter()})
    totais = defaultdict(int)
    quantidades_presentes = defaultdict(int)
    aplicacoes_usuario = defaultdict(set)
    participantes_aplicacao = defaultdict(set)

    for registro in registros:
        aplicacoes_usuario[registro["usuario"]].add(registro["aplicacao"])
        participantes_aplicacao[registro["aplicacao"]].add(registro["usuario"])
        if registro["status"] in {"ausente", "anulada"}:
            continue
        chave_item = (registro["aplicacao"], registro["item"])
        por_item[chave_item]["presentes"] += 1
        if registro["status"] == "omitida":
            por_item[chave_item]["omitidas"] += 1
        else:
            por_item[chave_item]["respondidas"] += 1
            por_item[chave_item]["corretas"] += registro["correta"]
            por_item[chave_item]["alt"][registro["resposta"]] += 1
        totais[(registro["aplicacao"], registro["usuario"])] += registro["correta"]
        quantidades_presentes[(registro["aplicacao"], registro["usuario"])] += 1

    correlacoes = defaultdict(lambda: ([], []))
    for registro in registros:
        if registro["status"] not in {"respondida", "omitida"}:
            continue
        chave_item = (registro["aplicacao"], registro["item"])
        x, y = correlacoes[chave_item]
        x.append(float(registro["correta"]))
        y.append(float(totais[(registro["aplicacao"], registro["usuario"])] - registro["correta"]))

    itens = []
    for (aplicacao, item), metrica in sorted(por_item.items()):
        n = metrica["presentes"]
        alternativas = {alternativa: round(contagem / n, 8) for alternativa, contagem in sorted(metrica["alt"].items())}
        x, y = correlacoes[(aplicacao, item)]
        itens.append(
            {
                "aplicacao_id": aplicacao,
                "item_id": item,
                "gabarito": gabarito[item],
                "n_presentes": n,
                "n_respondidas": metrica["respondidas"],
                "n_omitidas": metrica["omitidas"],
                "taxa_acerto": round(metrica["corretas"] / n, 8),
                "intervalo_acerto_wilson_95": _wilson(metrica["corretas"], n),
                "taxa_omissao": round(metrica["omitidas"] / n, 8),
                "distribuicao_alternativas": alternativas,
                "correlacao_item_total_corrigida": _correlacao(x, y),
            }
        )

    sobreposicoes = []
    for primeira, segunda in itertools.combinations(sorted(participantes_aplicacao), 2):
        comuns = participantes_aplicacao[primeira] & participantes_aplicacao[segunda]
        pares_validos = [
            usuario
            for usuario in comuns
            if quantidades_presentes[(primeira, usuario)] and quantidades_presentes[(segunda, usuario)]
        ]
        percentuais_a = [
            totais[(primeira, usuario)] / quantidades_presentes[(primeira, usuario)]
            for usuario in pares_validos
        ]
        percentuais_b = [
            totais[(segunda, usuario)] / quantidades_presentes[(segunda, usuario)]
            for usuario in pares_validos
        ]
        media_a = sum(percentuais_a) / len(percentuais_a) if percentuais_a else None
        media_b = sum(percentuais_b) / len(percentuais_b) if percentuais_b else None
        sobreposicoes.append(
            {
                "aplicacao_a": primeira,
                "aplicacao_b": segunda,
                "participantes_comuns": len(pares_validos),
                "media_percentual_a": None if media_a is None else round(media_a, 8),
                "media_percentual_b": None if media_b is None else round(media_b, 8),
                "diferenca_b_menos_a": None if media_a is None else round(media_b - media_a, 8),
                "uso": "camada comparativa; não substitui as métricas clássicas",
            }
        )
    usuarios_recorrentes = sum(1 for aplicacoes in aplicacoes_usuario.values() if len(aplicacoes) > 1)
    return {
        "privacidade": "somente agregados; nenhum código anônimo individual conservado",
        "n_usuarios_anonimos": len(aplicacoes_usuario),
        "n_usuarios_em_mais_de_uma_aplicacao": usuarios_recorrentes,
        "participantes_por_aplicacao": {
            aplicacao: len(usuarios) for aplicacao, usuarios in sorted(participantes_aplicacao.items())
        },
        "sobreposicao_para_equalizacao": sobreposicoes,
        "itens": itens,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Agrega respostas anônimas e descarta linhas individuais.")
    parser.add_argument("--respostas", required=True, type=Path)
    parser.add_argument("--gabarito", required=True, type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--fonte", required=True)
    parser.add_argument("--data-acesso", required=True)
    parser.add_argument("--formula-pontuacao", default="1 para acerto; 0 para erro ou omissão; ausente/anulada fora do denominador")
    argumentos = parser.parse_args()
    gabarito = carregar_gabarito(argumentos.gabarito)
    registros = carregar_respostas(argumentos.respostas, gabarito)
    resultado = agregar(registros, gabarito)
    resultado.update(
        {
            "instituicao": "Guia do PAS",
            "edicao": sorted({registro["aplicacao"] for registro in registros}),
            "fase": "SSA1",
            "aplicacao": "simulados_autorais",
            "area": "por_item",
            "fonte": argumentos.fonte,
            "data_acesso": argumentos.data_acesso,
            "formula_pontuacao": argumentos.formula_pontuacao,
            "confiabilidade": "observada_anonima",
        }
    )
    gravar_json(argumentos.saida, resultado)
    print(f"{len(resultado['itens'])} métricas de item gravadas sem identificação")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
