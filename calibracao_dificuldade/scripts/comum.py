from __future__ import annotations

import json
import math
import unicodedata
from pathlib import Path
from typing import Iterable, Sequence


def ler_json(caminho: str | Path):
    with Path(caminho).open("r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def gravar_json(caminho: str | Path, dados) -> None:
    destino = Path(caminho)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", encoding="utf-8", newline="\n") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2, sort_keys=False)
        arquivo.write("\n")


def limitar(valor: float, minimo: float = 0.0, maximo: float = 1.0) -> float:
    return max(minimo, min(maximo, valor))


def quantil(valores: Sequence[float], proporcao: float) -> float | None:
    if not valores:
        return None
    ordenados = sorted(valores)
    posicao = (len(ordenados) - 1) * proporcao
    inferior = math.floor(posicao)
    superior = math.ceil(posicao)
    if inferior == superior:
        return ordenados[inferior]
    fracao = posicao - inferior
    return ordenados[inferior] * (1 - fracao) + ordenados[superior] * fracao


def normalizar_texto(texto: str) -> str:
    sem_acentos = "".join(
        caractere
        for caractere in unicodedata.normalize("NFKD", texto)
        if not unicodedata.combining(caractere)
    )
    return "".join(caractere.lower() for caractere in sem_acentos if caractere.isalnum() or caractere == "_")


def media(valores: Iterable[float]) -> float | None:
    lista = list(valores)
    return sum(lista) / len(lista) if lista else None
