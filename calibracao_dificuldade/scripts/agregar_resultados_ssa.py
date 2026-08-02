#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import statistics
from pathlib import Path

try:
    from .comum import gravar_json, quantil
except ImportError:
    from comum import gravar_json, quantil


def _numero(texto: str) -> float:
    limpo = texto.strip().replace(" ", "")
    if "," in limpo and "." in limpo:
        limpo = limpo.replace(".", "").replace(",", ".")
    elif "," in limpo:
        limpo = limpo.replace(",", ".")
    return float(limpo)


def agregar(
    entrada: Path,
    coluna_nota: str,
    coluna_status: str | None,
    status_ausente: set[str],
    excluir_zero: bool,
) -> dict:
    valores = []
    ausentes = 0
    zeros = 0
    invalidos = 0
    with entrada.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        campos = set(leitor.fieldnames or [])
        if coluna_nota not in campos:
            raise ValueError(f"Coluna de nota não encontrada: {coluna_nota}")
        if coluna_status and coluna_status not in campos:
            raise ValueError(f"Coluna de status não encontrada: {coluna_status}")
        for linha in leitor:
            status = linha.get(coluna_status, "").strip().lower() if coluna_status else ""
            texto_nota = linha[coluna_nota].strip()
            if status in status_ausente or not texto_nota:
                ausentes += 1
                continue
            try:
                nota = _numero(texto_nota)
            except ValueError:
                invalidos += 1
                continue
            if nota == 0:
                zeros += 1
                if excluir_zero:
                    continue
            valores.append(nota)
    if not valores:
        raise ValueError("Nenhuma nota válida restou após as regras de inclusão")
    return {
        "n_validos": len(valores),
        "media": round(statistics.fmean(valores), 8),
        "mediana": round(statistics.median(valores), 8),
        "desvio_populacional": round(statistics.pstdev(valores), 8),
        "minimo": min(valores),
        "p05": round(quantil(valores, 0.05), 8),
        "p25": round(quantil(valores, 0.25), 8),
        "p75": round(quantil(valores, 0.75), 8),
        "p95": round(quantil(valores, 0.95), 8),
        "maximo": max(valores),
        "n_zeros_encontrados": zeros,
        "n_ausentes": ausentes,
        "n_notas_invalidas": invalidos,
        "zeros_incluidos": not excluir_zero,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Descarta identificação e publica somente agregados SSA.")
    parser.add_argument("--entrada", required=True, type=Path)
    parser.add_argument("--coluna-nota", required=True)
    parser.add_argument("--coluna-status")
    parser.add_argument("--status-ausente", default="ausente,faltou")
    parser.add_argument("--excluir-zero", action="store_true")
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--instituicao", default="UPE")
    parser.add_argument("--edicao", required=True)
    parser.add_argument("--fase", default="SSA1")
    parser.add_argument("--aplicacao", default="regular")
    parser.add_argument("--area", default="geral")
    parser.add_argument("--fonte", required=True)
    parser.add_argument("--data-acesso", required=True)
    parser.add_argument("--formula-pontuacao", required=True)
    parser.add_argument("--confiabilidade", default="oficial_agregada")
    argumentos = parser.parse_args()
    status_ausente = {valor.strip().lower() for valor in argumentos.status_ausente.split(",")}
    estatisticas = agregar(
        argumentos.entrada,
        argumentos.coluna_nota,
        argumentos.coluna_status,
        status_ausente,
        argumentos.excluir_zero,
    )
    resultado = {
        "instituicao": argumentos.instituicao,
        "edicao": argumentos.edicao,
        "fase": argumentos.fase,
        "aplicacao": argumentos.aplicacao,
        "area": argumentos.area,
        "fonte": argumentos.fonte,
        "data_acesso": argumentos.data_acesso,
        "formula_pontuacao": argumentos.formula_pontuacao,
        "confiabilidade": argumentos.confiabilidade,
        "privacidade": "somente agregados; nenhuma linha ou identificação conservada",
        "estatisticas": estatisticas,
    }
    gravar_json(argumentos.saida, resultado)
    print(f"Agregado sem identificação gravado em {argumentos.saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
