#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


COLUNAS_MAPA = {"edicao", "area", "caderno", "posicao", "item_id", "gabarito"}
COLUNAS_RESPOSTAS = {"participante_id", "edicao", "area", "caderno", "respostas", "status"}
PRESENTES = {"presente", "valido", "válido", "1", "sim"}
OMISSOES = {"", ".", "*", "-", "0"}


def _ler_csv(caminho: Path) -> tuple[list[str], list[dict]]:
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor.fieldnames or []), list(leitor)


def carregar_mapa(caminho: Path) -> tuple[dict, dict]:
    cabecalho, linhas = _ler_csv(caminho)
    ausentes = COLUNAS_MAPA - set(cabecalho)
    if ausentes:
        raise ValueError(f"Mapa sem colunas: {', '.join(sorted(ausentes))}")
    mapa = {}
    por_item = defaultdict(list)
    chaves_item = {}
    posicoes_por_caderno = defaultdict(list)
    for numero, linha in enumerate(linhas, start=2):
        try:
            posicao = int(linha["posicao"])
        except ValueError as erro:
            raise ValueError(f"Mapa, linha {numero}: posição inválida") from erro
        if posicao < 1:
            raise ValueError(f"Mapa, linha {numero}: posição deve começar em 1")
        chave = (linha["edicao"].strip(), linha["area"].strip(), linha["caderno"].strip(), posicao)
        if chave in mapa:
            raise ValueError(f"Mapeamento duplicado: {chave}")
        registro = {
            "edicao": chave[0],
            "area": chave[1],
            "caderno": chave[2],
            "posicao": posicao,
            "item_id": linha["item_id"].strip(),
            "gabarito": linha["gabarito"].strip().upper(),
        }
        if not registro["item_id"] or not registro["gabarito"]:
            raise ValueError(f"Mapa, linha {numero}: item ou gabarito vazio")
        mapa[chave] = registro
        item_chave = (registro["edicao"], registro["area"], registro["item_id"])
        if item_chave in chaves_item and chaves_item[item_chave] != registro["gabarito"]:
            raise ValueError(f"Gabarito inconsistente entre cadernos para {item_chave}")
        chaves_item[item_chave] = registro["gabarito"]
        por_item[item_chave].append(registro)
        posicoes_por_caderno[chave[:3]].append(posicao)
    for caderno, posicoes in posicoes_por_caderno.items():
        esperadas = list(range(1, max(posicoes) + 1))
        if sorted(posicoes) != esperadas:
            raise ValueError(f"Posições não contíguas no caderno {caderno}")
    return mapa, por_item


def verificar_amostras(caminho: Path | None, mapa: dict) -> int:
    if caminho is None:
        return 0
    cabecalho, linhas = _ler_csv(caminho)
    ausentes = COLUNAS_MAPA - set(cabecalho)
    if ausentes:
        raise ValueError(f"Amostra sem colunas: {', '.join(sorted(ausentes))}")
    areas = set()
    for numero, linha in enumerate(linhas, start=2):
        chave = (
            linha["edicao"].strip(),
            linha["area"].strip(),
            linha["caderno"].strip(),
            int(linha["posicao"]),
        )
        esperado = mapa.get(chave)
        if esperado is None:
            raise ValueError(f"Amostra, linha {numero}: posição não existe no mapa")
        if esperado["item_id"] != linha["item_id"].strip() or esperado["gabarito"] != linha["gabarito"].strip().upper():
            raise ValueError(f"Amostra, linha {numero}: item ou gabarito diverge do mapa")
        areas.add(chave[1])
    areas_mapa = {chave[1] for chave in mapa}
    faltantes = areas_mapa - areas
    if faltantes:
        raise ValueError(f"A amostra não cobre todas as áreas do mapa: {', '.join(sorted(faltantes))}")
    return len(linhas)


def carregar_metadados(caminho: Path | None) -> dict:
    if caminho is None:
        return {}
    cabecalho, linhas = _ler_csv(caminho)
    exigidas = {"edicao", "item_id"}
    if exigidas - set(cabecalho):
        raise ValueError("Metadados requerem edicao e item_id")
    return {(linha["edicao"].strip(), linha["item_id"].strip()): linha for linha in linhas}


def processar(
    respostas: Path,
    mapa_cadernos: Path,
    metadados: Path | None = None,
    amostras: Path | None = None,
    fonte: str = "",
    data_acesso: str = "",
) -> tuple[list[dict], dict]:
    mapa, por_item = carregar_mapa(mapa_cadernos)
    n_amostras = verificar_amostras(amostras, mapa)
    metadata = carregar_metadados(metadados)

    # Índice por caderno, montado uma única vez. Sem ele, cada participante
    # varreria o mapa inteiro, o que inviabiliza edições completas do ENEM.
    colocacoes_por_caderno: dict[tuple[str, str, str], list[tuple[int, dict]]] = defaultdict(list)
    for chave, registro in mapa.items():
        colocacoes_por_caderno[chave[:3]].append((chave[3], registro))
    for colocacoes in colocacoes_por_caderno.values():
        colocacoes.sort()

    contagens = defaultdict(lambda: {"valid": 0, "correct": 0, "omitted": 0, "alternatives": Counter()})
    participantes_presentes = 0
    linhas_ignoradas = 0
    # As respostas são lidas em fluxo: o arquivo de uma edição inteira não cabe
    # confortavelmente em memória.
    with respostas.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        ausentes = COLUNAS_RESPOSTAS - set(leitor.fieldnames or [])
        if ausentes:
            raise ValueError(f"Respostas sem colunas: {', '.join(sorted(ausentes))}")
        for numero, linha in enumerate(leitor, start=2):
            if linha["status"].strip().lower() not in PRESENTES:
                linhas_ignoradas += 1
                continue
            participantes_presentes += 1
            chave_caderno = (
                linha["edicao"].strip(),
                linha["area"].strip(),
                linha["caderno"].strip(),
            )
            colocacoes = colocacoes_por_caderno.get(chave_caderno)
            if not colocacoes:
                raise ValueError(f"Respostas, linha {numero}: caderno não encontrado {chave_caderno}")
            vetor = linha["respostas"].strip().upper()
            if len(vetor) < colocacoes[-1][0]:
                raise ValueError(f"Respostas, linha {numero}: vetor menor que o caderno")
            for posicao, mapeamento in colocacoes:
                item_chave = (mapeamento["edicao"], mapeamento["area"], mapeamento["item_id"])
                resposta = vetor[posicao - 1]
                metricas = contagens[item_chave]
                metricas["valid"] += 1
                if resposta in OMISSOES:
                    metricas["omitted"] += 1
                else:
                    metricas["alternatives"][resposta] += 1
                    if resposta == mapeamento["gabarito"]:
                        metricas["correct"] += 1

    saida = []
    for item_chave, colocacoes in sorted(por_item.items()):
        edicao, area, item_id = item_chave
        metricas = contagens[item_chave]
        n = metricas["valid"]
        if n == 0:
            continue
        meta = metadata.get((edicao, item_id), {})
        placements = [
            {"caderno": item["caderno"], "posicao": item["posicao"]}
            for item in sorted(colocacoes, key=lambda valor: (valor["caderno"], valor["posicao"]))
        ]
        alternativas = {chave: valor / n for chave, valor in sorted(metricas["alternatives"].items())}
        saida.append(
            {
                "instituicao": "Inep",
                "edicao": edicao,
                "fase": "ENEM",
                "aplicacao": meta.get("aplicacao", "normalizada"),
                "area": area,
                "item_id": item_id,
                "cadernos_posicoes": json.dumps(placements, ensure_ascii=False, separators=(",", ":")),
                "gabarito": colocacoes[0]["gabarito"],
                "n_respostas": n,
                "taxa_acerto": round(metricas["correct"] / n, 8),
                "taxa_omissao": round(metricas["omitted"] / n, 8),
                "distribuicao_alternativas": json.dumps(alternativas, ensure_ascii=False, separators=(",", ":")),
                "tri_a": meta.get("tri_a", ""),
                "tri_b": meta.get("tri_b", ""),
                "tri_c": meta.get("tri_c", ""),
                "conteudo": meta.get("conteudo", ""),
                "operacao_cognitiva": meta.get("operacao_cognitiva", ""),
                "caracteristicas_estruturais": meta.get("caracteristicas_estruturais", ""),
                "comparavel_ssa1": meta.get("comparavel_ssa1", ""),
                "rubric_score": meta.get("rubric_score", ""),
                "fonte": fonte,
                "data_acesso": data_acesso,
                "formula_pontuacao": "acerto clássico pela resposta mapeada ao gabarito do caderno",
                "confiabilidade": "mapeamento_verificado" if n_amostras else "mapeamento_nao_amostrado",
            }
        )
    auditoria = {
        "participantes_area_presentes": participantes_presentes,
        "linhas_ignoradas_por_status": linhas_ignoradas,
        "itens_processados": len(saida),
        "amostras_mapeamento_verificadas": n_amostras,
        "areas": sorted({registro["area"] for registro in saida}),
    }
    return saida, auditoria


def gravar_csv(caminho: Path, registros: list[dict]) -> None:
    if not registros:
        raise ValueError("Nenhum item foi processado")
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(registros[0]))
        escritor.writeheader()
        escritor.writerows(registros)


def main() -> int:
    parser = argparse.ArgumentParser(description="Processa respostas ENEM previamente normalizadas.")
    parser.add_argument("--respostas", required=True, type=Path)
    parser.add_argument("--mapa-cadernos", required=True, type=Path)
    parser.add_argument("--metadados-itens", type=Path)
    parser.add_argument("--verificar-amostras", type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--auditoria", type=Path)
    parser.add_argument("--fonte", required=True)
    parser.add_argument("--data-acesso", required=True)
    argumentos = parser.parse_args()
    registros, auditoria = processar(
        argumentos.respostas,
        argumentos.mapa_cadernos,
        argumentos.metadados_itens,
        argumentos.verificar_amostras,
        argumentos.fonte,
        argumentos.data_acesso,
    )
    gravar_csv(argumentos.saida, registros)
    if argumentos.auditoria:
        argumentos.auditoria.parent.mkdir(parents=True, exist_ok=True)
        argumentos.auditoria.write_text(
            json.dumps(auditoria, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print(f"{len(registros)} itens processados; {auditoria['amostras_mapeamento_verificadas']} amostras verificadas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
