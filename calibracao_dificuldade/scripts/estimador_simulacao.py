#!/usr/bin/env python3
"""Estima dificuldade simulando uma turma respondendo o item.

Perguntar ao modelo "que porcentagem acerta este item?" não funciona: a
literatura mede correlação perto de zero para isso, e a razão é estrutural, o
modelo sabe a resposta e não sente a dificuldade. O que funciona é pedir que ele
responda como aluno, em vários níveis de proficiência, e medir a taxa de acerto
da turma sintética.

Decisões que vêm da literatura e ficam explícitas aqui:

- A turma tem níveis com pesos que imitam a população real, e não alunos
  genéricos, porque a mistura de níveis é o que produz variação entre itens.
- Os alunos simulados têm nomes concretos, que nos experimentos publicados
  saíram melhor que "aluno 1", provavelmente por ancorarem num personagem.
- O aluno responde sem ver o gabarito e é instruído a errar quando o item está
  acima do nível dele.

Compromisso registrado: a turma inteira é simulada numa chamada só, não uma
chamada por aluno. Uma chamada por aluno seria mais fiel, porque cada um
responderia sem ver os demais, mas custa o número de alunos vezes mais tempo, o
que inviabiliza rodar o corpus completo. Ver todos os colegas de uma vez pode
suavizar as respostas em direção a um gradiente arrumado por nível; `--por-aluno`
existe para medir esse efeito num subconjunto.

Cada item é gravado em cache, então a execução é retomável e uma interrupção não
perde o que já foi gasto.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import shutil
import statistics
import subprocess
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    from .comum import gravar_json, ler_json
except ImportError:
    from comum import gravar_json, ler_json


# Distribuição de proficiência aproximando a população que presta a prova.
NIVEIS = (
    ("muito fraco", 0.25, "tem dificuldade com o básico da matéria e se perde em textos longos"),
    ("fraco", 0.35, "domina o básico mas erra quando o item exige dois passos ou pegadinha de leitura"),
    ("mediano", 0.25, "resolve o que é direto e erra o que exige relacionar duas ideias"),
    ("forte", 0.15, "domina bem o conteúdo e só erra item realmente sofisticado"),
)

NOMES = (
    "Ana", "Bruno", "Carla", "Diego", "Elaine", "Fábio", "Gabriela", "Heitor",
    "Isabela", "João", "Karina", "Lucas", "Mariana", "Nathan", "Olívia", "Pedro",
    "Rafaela", "Samuel", "Tainá", "Vitor", "Yasmin", "Wesley", "Camila", "Douglas",
)

ALTERNATIVAS = "ABCDE"
_TRAVA = threading.Lock()


def montar_turma(tamanho: int, semente: int) -> list[dict]:
    aleatorio = random.Random(semente)
    turma = []
    for indice in range(tamanho):
        sorteio = aleatorio.random()
        acumulado = 0.0
        for nivel, peso, descricao in NIVEIS:
            acumulado += peso
            if sorteio <= acumulado:
                turma.append(
                    {
                        "nome": f"{NOMES[indice % len(NOMES)]} {indice + 1}",
                        "nivel": nivel,
                        "descricao": descricao,
                    }
                )
                break
    return turma


def _chave_cache(item_id: str, turma: list[dict], modelo: str, por_aluno: bool) -> str:
    assinatura = json.dumps(turma, ensure_ascii=False, sort_keys=True)
    bruto = f"{modelo}|{item_id}|{por_aluno}|{assinatura}"
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()[:24]


def _cabecalho(item: dict) -> str:
    return f"Área: {item['area']}\n\n{item['enunciado']}\n\n{item['alternativas']}"


def montar_prompt_turma(item: dict, turma: list[dict]) -> str:
    alunos = "\n".join(
        f"{indice}. {aluno['nome']} — nível {aluno['nivel']}: {aluno['descricao']}"
        for indice, aluno in enumerate(turma, start=1)
    )
    return f"""Uma turma de estudantes brasileiros do ensino médio está fazendo o ENEM. Estes são os alunos:

{alunos}

Esqueça que você é um modelo de linguagem. Simule honestamente o que CADA UM destes alunos marcaria nesta questão, sob pressão de tempo. Alunos de nível mais baixo vão errar e chutar com frequência; não faça todos acertarem. Não explique nada.

{_cabecalho(item)}

Responda apenas com uma linha por aluno, no formato `número:letra`, por exemplo `1:C`. Nada além disso."""


def montar_prompt_aluno(item: dict, aluno: dict) -> str:
    return f"""Você é {aluno['nome']}, estudante brasileiro do ensino médio prestando o ENEM.

Seu nível nesta matéria é {aluno['nivel']}: você {aluno['descricao']}.

Esqueça completamente que você é um modelo de linguagem. Responda como ESTE estudante responderia de verdade, sob pressão de tempo. Se o item está acima do seu nível, você vai errar ou chutar, e tudo bem.

{_cabecalho(item)}

Responda com uma única letra de A a E, e nada mais."""


def localizar_executavel(nome: str = "claude") -> str:
    """No Windows o `claude` é um wrapper .cmd; sem resolver a extensão o
    subprocess não o encontra."""
    caminho = shutil.which(nome)
    if caminho is None:
        raise RuntimeError(f"Executável {nome} não encontrado no PATH")
    return caminho


def perguntar(prompt: str, modelo: str, tempo_limite: int, executavel: str, diretorio: Path) -> str:
    """Chama o modelo com o prompt por stdin, a partir de um diretório neutro.

    Duas armadilhas que custaram uma rodada inteira de simulação vazia:

    - Passar um prompt multilinha como argumento faz o wrapper do Windows cortar
      tudo depois da primeira linha, e o modelo responde a um prompt truncado sem
      que nada acuse erro. Por stdin o texto chega inteiro.
    - Executado dentro do repositório, o CLI carrega o CLAUDE.md do projeto e
      passa a responder como assistente do projeto de calibração, não como o
      aluno simulado. O diretório neutro isola a simulação disso.
    """
    resultado = subprocess.run(
        [executavel, "-p", "--model", modelo],
        input=prompt,
        capture_output=True,
        text=True,
        timeout=tempo_limite,
        encoding="utf-8",
        errors="replace",
        cwd=str(diretorio),
    )
    if resultado.returncode != 0:
        raise RuntimeError(f"claude falhou: {resultado.stderr.strip()[:200]}")
    return resultado.stdout


def extrair_respostas_da_turma(saida: str, tamanho: int) -> list[str | None]:
    """Lê as linhas `número:letra`, tolerando ruído em volta."""
    respostas: list[str | None] = [None] * tamanho
    for encontro in re.finditer(r"(\d+)\s*[:.\-)]\s*([A-Ea-e])\b", saida):
        indice = int(encontro.group(1)) - 1
        if 0 <= indice < tamanho:
            respostas[indice] = encontro.group(2).upper()
    return respostas


def extrair_letra(saida: str) -> str | None:
    encontro = re.search(r"\b([A-E])\b", saida.strip().upper())
    return encontro.group(1) if encontro else None


def simular_item(item: dict, turma: list[dict], config: dict) -> dict:
    if config["por_aluno"]:
        respostas = []
        for aluno in turma:
            try:
                bruto = perguntar(
                    montar_prompt_aluno(item, aluno),
                    config["modelo"],
                    config["tempo_limite"],
                    config["executavel"],
                    config["diretorio"],
                )
                respostas.append(extrair_letra(bruto))
            except (subprocess.TimeoutExpired, RuntimeError):
                respostas.append(None)
    else:
        try:
            bruto = perguntar(
                montar_prompt_turma(item, turma),
                config["modelo"],
                config["tempo_limite"],
                config["executavel"],
                config["diretorio"],
            )
            respostas = extrair_respostas_da_turma(bruto, len(turma))
        except (subprocess.TimeoutExpired, RuntimeError) as erro:
            print(f"  falha em {item['item_id']}: {erro}", file=sys.stderr)
            respostas = [None] * len(turma)

    validas = [letra for letra in respostas if letra and letra in ALTERNATIVAS]
    base = {
        "item_id": item["item_id"],
        "area": item["area"],
        "edicao": item["edicao"],
        "n_respostas": len(validas),
        "n_sem_resposta": len(respostas) - len(validas),
        "acerto_observado": item["taxa_acerto"],
    }
    if not validas:
        return {**base, "acerto_simulado": None}
    acertos = sum(1 for letra in validas if letra == item["gabarito"])
    # Também guardamos quanto a turma se concentrou numa alternativa: item que
    # divide a turma tende a ser o que confunde de verdade.
    contagem = Counter(validas)
    concentracao = max(contagem.values()) / len(validas)
    return {
        **base,
        "acerto_simulado": acertos / len(validas),
        "concentracao_simulada": round(concentracao, 4),
        "distribuicao": dict(sorted(contagem.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Simula uma turma respondendo itens para estimar dificuldade.")
    parser.add_argument("--corpus", required=True, nargs="+", type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--tamanho-turma", type=int, default=16)
    parser.add_argument("--modelo", default="claude-haiku-4-5-20251001")
    parser.add_argument("--limite-itens", type=int, help="simula só os N primeiros, para sondar custo")
    parser.add_argument("--areas", nargs="+")
    parser.add_argument("--edicoes", nargs="+", help="restringe a estas edições")
    parser.add_argument("--semente", type=int, default=7)
    parser.add_argument("--tempo-limite", type=int, default=180)
    parser.add_argument("--paralelismo", type=int, default=8)
    parser.add_argument(
        "--diretorio-neutro",
        type=Path,
        required=True,
        help="pasta vazia de onde chamar o modelo, para não herdar o contexto do repositório",
    )
    parser.add_argument(
        "--por-aluno",
        action="store_true",
        help="uma chamada por aluno; mais fiel e muito mais lento",
    )
    argumentos = parser.parse_args()

    itens = []
    for caminho in argumentos.corpus:
        for item in ler_json(caminho)["itens"]:
            if item["provavel_dependencia_de_imagem"]:
                continue
            if argumentos.areas and item["area"] not in argumentos.areas:
                continue
            if argumentos.edicoes and item["edicao"] not in argumentos.edicoes:
                continue
            itens.append(item)
    itens.sort(key=lambda item: (item["edicao"], item["area"], item["item_id"]))
    if argumentos.limite_itens:
        itens = itens[: argumentos.limite_itens]
    if not itens:
        raise ValueError("Nenhum item selecionado")

    config = {
        "modelo": argumentos.modelo,
        "tempo_limite": argumentos.tempo_limite,
        "executavel": localizar_executavel(),
        "diretorio": argumentos.diretorio_neutro,
        "por_aluno": argumentos.por_aluno,
    }
    argumentos.diretorio_neutro.mkdir(parents=True, exist_ok=True)
    turma = montar_turma(argumentos.tamanho_turma, argumentos.semente)
    cache = ler_json(argumentos.cache) if argumentos.cache.exists() else {}
    resultados: dict[str, dict] = {}
    concluidos = 0

    def processar(item: dict) -> None:
        nonlocal concluidos
        chave = _chave_cache(item["item_id"], turma, argumentos.modelo, argumentos.por_aluno)
        with _TRAVA:
            guardado = cache.get(chave)
        resultado = guardado if guardado else simular_item(item, turma, config)
        with _TRAVA:
            cache[chave] = resultado
            resultados[item["item_id"]] = resultado
            concluidos += 1
            if concluidos % 10 == 0 or concluidos == len(itens):
                gravar_json(argumentos.cache, cache)
                print(f"  {concluidos}/{len(itens)} itens", flush=True)

    with ThreadPoolExecutor(max_workers=argumentos.paralelismo) as executor:
        list(executor.map(processar, itens))

    gravar_json(argumentos.cache, cache)
    ordenados = [resultados[item["item_id"]] for item in itens if item["item_id"] in resultados]
    gravar_json(
        argumentos.saida,
        {
            "modelo": argumentos.modelo,
            "tamanho_turma": len(turma),
            "por_aluno": argumentos.por_aluno,
            "turma": turma,
            "itens": ordenados,
        },
    )
    validos = [r for r in ordenados if r["acerto_simulado"] is not None]
    if validos:
        print(
            f"{len(validos)} itens simulados; "
            f"média simulada {statistics.fmean(r['acerto_simulado'] for r in validos):.3f} "
            f"contra real {statistics.fmean(r['acerto_observado'] for r in validos):.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
