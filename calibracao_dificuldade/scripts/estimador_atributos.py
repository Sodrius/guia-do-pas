#!/usr/bin/env python3
"""Estimador de dificuldade a partir de atributos do texto do item.

É o estimador de referência: roda inteiro na máquina, sem chamar modelo nenhum,
e por isso define o piso que qualquer abordagem mais cara precisa superar para
justificar o custo. No shared task do BEA de 2024, modelos simples desse tipo
venceram arquiteturas bem mais complexas, então ele não é um espantalho.

A separação é por edição inteira, nunca por item sorteado: itens da mesma prova
compartilham contexto, tema e população, e sortear item a item vazaria isso para
o teste, inflando o resultado.

O baseline comparado é a média da área calculada **no treino**, que é o que
estaria disponível de verdade na hora de prever uma prova nova.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path

try:
    from .alvos_de_dificuldade import ALVOS
    from .comum import gravar_json, ler_json
except ImportError:
    from alvos_de_dificuldade import ALVOS
    from comum import gravar_json, ler_json


PALAVRAS_DE_COMANDO = (
    "calcule",
    "determine",
    "estime",
    "quantos",
    "qual",
    "assinale",
    "conclui",
    "infere",
    "justifica",
    "compara",
)


def carregar_corpus(caminhos: list[Path], incluir_dependentes_de_imagem: bool) -> list[dict]:
    itens = []
    for caminho in caminhos:
        for item in ler_json(caminho)["itens"]:
            if not incluir_dependentes_de_imagem and item["provavel_dependencia_de_imagem"]:
                continue
            itens.append(item)
    return itens


def atributos(item: dict) -> dict[str, float]:
    """Atributos legíveis do enunciado.

    Todos são deliberadamente simples e interpretáveis: se este estimador ganhar
    do baseline, dá para dizer por quê, e se perder, dá para saber o que faltou.
    """
    enunciado = item["enunciado"]
    alternativas = item["alternativas"]
    palavras = re.findall(r"\b[\wÀ-ÿ]+\b", enunciado)
    frases = [parte for parte in re.split(r"[.!?]+", enunciado) if parte.strip()]
    numeros = re.findall(r"\d+(?:[.,]\d+)?", enunciado)
    minusculo = enunciado.lower()

    n_palavras = len(palavras) or 1
    tamanhos = [len(palavra) for palavra in palavras] or [0]
    unicas = len({palavra.lower() for palavra in palavras})

    return {
        "n_caracteres_enunciado": float(item["n_caracteres_enunciado"]),
        "n_palavras": float(n_palavras),
        "n_frases": float(len(frases)),
        "palavras_por_frase": n_palavras / max(len(frases), 1),
        "tamanho_medio_palavra": statistics.fmean(tamanhos),
        "riqueza_vocabular": unicas / n_palavras,
        "palavras_longas": sum(1 for tamanho in tamanhos if tamanho >= 10) / n_palavras,
        "densidade_numerica": len(numeros) / n_palavras,
        "tem_formula": float(bool(re.search(r"[=<>±×÷√∫∑]|\^|\d\s*[a-z]\s*\d", enunciado))),
        "n_textos_de_apoio": float(len(re.findall(r"(?m)^TEXTO\s+[IVX]+", enunciado))),
        "tem_citacao_de_fonte": float(bool(re.search(r"Dispon[íi]vel em|Acesso em|Adaptado", enunciado))),
        "n_caracteres_alternativas": float(len(alternativas)),
        "alternativas_por_enunciado": len(alternativas) / max(item["n_caracteres_enunciado"], 1),
        "palavras_de_comando": float(sum(1 for palavra in PALAVRAS_DE_COMANDO if palavra in minusculo)),
        "posicao_na_area": float(item["posicao_na_area"]),
        "posicao_relativa": item["posicao_na_area"] / 45.0,
        "e_lingua_estrangeira": float(item["lingua"] is not None),
    }


def montar_matriz(itens: list[dict]) -> tuple[list[list[float]], list[str]]:
    nomes_areas = sorted({item["area"] for item in itens})
    nomes = list(atributos(itens[0])) + [f"area_{area}" for area in nomes_areas]
    linhas = []
    for item in itens:
        valores = list(atributos(item).values())
        valores += [1.0 if item["area"] == area else 0.0 for area in nomes_areas]
        linhas.append(valores)
    return linhas, nomes


def _alvo(item: dict, nome: str) -> float | None:
    valor = item.get(nome)
    return float(valor) if valor is not None else None


def treinar_e_prever(treino: list[dict], teste: list[dict], alvo: str) -> tuple[list[float], dict]:
    import numpy as np
    from sklearn.ensemble import GradientBoostingRegressor
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import RidgeCV
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    treino = [item for item in treino if _alvo(item, alvo) is not None]
    if len(treino) < 30:
        raise ValueError(f"Treino pequeno demais para o alvo {alvo}: {len(treino)} itens")

    matriz_treino, nomes = montar_matriz(treino)
    matriz_teste, _ = montar_matriz(teste)
    y = np.array([_alvo(item, alvo) for item in treino])

    # O vocabulário entra por TF-IDF do enunciado: é o que captura assunto, que
    # os atributos numéricos não alcançam. O limite de traços é baixo de
    # propósito, porque são poucas centenas de itens.
    vetorizador = TfidfVectorizer(max_features=300, ngram_range=(1, 2), min_df=5, sublinear_tf=True)
    texto_treino = vetorizador.fit_transform(item["enunciado"] for item in treino).toarray()
    texto_teste = vetorizador.transform(item["enunciado"] for item in teste).toarray()

    X_treino = np.hstack([np.array(matriz_treino), texto_treino])
    X_teste = np.hstack([np.array(matriz_teste), texto_teste])

    # Duas famílias diferentes, com a média das duas como previsão final: a
    # linear regularizada é estável com pouco dado, a de árvores captura
    # interação. Combinar reduz a chance de o resultado depender da escolha.
    linear = make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-2, 3, 30)))
    arvores = GradientBoostingRegressor(random_state=0, n_estimators=250, max_depth=2, learning_rate=0.05)
    linear.fit(X_treino, y)
    arvores.fit(X_treino, y)

    previsto = (linear.predict(X_teste) + arvores.predict(X_teste)) / 2
    minimo, maximo = ALVOS[alvo]["faixa"]
    previsto = np.clip(previsto, minimo, maximo)

    importancias = sorted(
        zip(nomes, arvores.feature_importances_[: len(nomes)]),
        key=lambda par: -par[1],
    )[:12]
    detalhes = {
        "n_treino": len(treino),
        "n_atributos_numericos": len(nomes),
        "n_tracos_de_texto": texto_treino.shape[1],
        "atributos_mais_usados": [{"atributo": nome, "peso": round(float(peso), 4)} for nome, peso in importancias],
    }
    return [float(valor) for valor in previsto], detalhes


def baselines_do_treino(treino: list[dict], alvo: str) -> dict[str, float]:
    por_area = defaultdict(list)
    for item in treino:
        valor = _alvo(item, alvo)
        if valor is not None:
            por_area[item["area"]].append(valor)
    return {area: statistics.fmean(valores) for area, valores in por_area.items()}


def main() -> int:
    parser = argparse.ArgumentParser(description="Estima dificuldade a partir de atributos do texto.")
    parser.add_argument("--treino", required=True, nargs="+", type=Path)
    parser.add_argument("--teste", required=True, nargs="+", type=Path)
    parser.add_argument("--alvos", nargs="+", default=list(ALVOS))
    parser.add_argument("--incluir-dependentes-de-imagem", action="store_true")
    parser.add_argument("--saida-previsoes", required=True, type=Path)
    parser.add_argument("--saida-baselines", required=True, type=Path)
    parser.add_argument("--saida-detalhes", type=Path)
    parser.add_argument("--versao", default="atributos_v1")
    argumentos = parser.parse_args()

    treino = carregar_corpus(argumentos.treino, argumentos.incluir_dependentes_de_imagem)
    teste = carregar_corpus(argumentos.teste, argumentos.incluir_dependentes_de_imagem)
    if not treino or not teste:
        raise ValueError("Treino ou teste vazio")

    previsoes: dict[str, list[float]] = {}
    detalhes = {}
    for alvo in argumentos.alvos:
        previsoes[alvo], detalhes[alvo] = treinar_e_prever(treino, teste, alvo)

    argumentos.saida_previsoes.parent.mkdir(parents=True, exist_ok=True)
    with argumentos.saida_previsoes.open("w", encoding="utf-8", newline="") as arquivo:
        colunas = ["edicao", "area", "item_id", "acerto_previsto", "versao_modelo"] + [
            f"previsto_{alvo}" for alvo in argumentos.alvos
        ]
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        for indice, item in enumerate(teste):
            linha = [
                item["edicao"],
                item["area"],
                item["item_id"],
                round(previsoes.get("taxa_acerto", [0.0] * len(teste))[indice], 6),
                argumentos.versao,
            ]
            linha += [round(previsoes[alvo][indice], 6) for alvo in argumentos.alvos]
            escritor.writerow(linha)

    gravar_json(argumentos.saida_baselines, baselines_do_treino(treino, "taxa_acerto"))
    if argumentos.saida_detalhes:
        gravar_json(
            argumentos.saida_detalhes,
            {
                "n_treino": len(treino),
                "n_teste": len(teste),
                "edicoes_treino": sorted({item["edicao"] for item in treino}),
                "edicoes_teste": sorted({item["edicao"] for item in teste}),
                "por_alvo": detalhes,
            },
        )
    print(f"treino={len(treino)} teste={len(teste)} alvos={','.join(argumentos.alvos)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
