#!/usr/bin/env python3
"""Converte o ZIP oficial de microdados do ENEM nos CSVs do contrato.

Entrada: `microdados_enem_AAAA.zip` baixado do Inep, intacto.
Saída: `respostas.csv`, `mapa_cadernos.csv` e `metadados_itens.csv`, no formato
descrito em `manifestos/contrato_normalizacao_enem.md`, prontos para
`processar_enem_normalizado.py`.

Decisões de mapeamento, todas auditáveis pela auditoria emitida:

- `caderno` é o `CO_PROVA`. Em linguagens, a língua estrangeira ocupa as mesmas
  posições com itens diferentes, então o caderno vira `CO_PROVA-ES` ou
  `CO_PROVA-EN` e cada participante entra apenas no caderno da língua que
  escolheu.
- `item_id` é o `CO_ITEM` oficial; o mesmo item reaparece em vários cadernos.
- `CO_POSICAO` é numerado ao longo da prova inteira, não da área: em 2024,
  linguagens ocupa 1 a 45 e matemática 136 a 180. Como `TX_RESPOSTAS_MT` tem 45
  caracteres, a posição é renumerada para começar em 1 dentro de cada área. Os
  deslocamentos aplicados ficam na auditoria.
- Provas adaptadas de acessibilidade saem por padrão: são outra população
  respondendo o mesmo conteúdo. `--incluir-adaptados` mantém.
- O gabarito reconstruído a partir do mapa é conferido contra o `TX_GABARITO` de
  cada participante. Isso valida por máquina a cadeia posição→item→gabarito, que
  é justamente onde um erro de deslocamento passaria despercebido.
- Itens anulados permanecem no mapa, porque ocupam posição no caderno e o
  participante respondeu a eles: tirá-los aqui desalinharia todas as posições
  seguintes. Ficam marcados como `aplicacao=anulado` nos metadados, e é depois
  do processamento que devem ser descartados.
- `--faixa-nota` restringe os participantes a uma faixa de proficiência da área,
  o que permite calcular a taxa de acerto do público que interessa em vez da
  média nacional. A faixa não altera o contrato: gera outro `respostas.csv`.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


csv.field_size_limit(10_000_000)

AREAS = {
    "CN": "natureza",
    "CH": "humanas",
    "LC": "linguagens",
    "MT": "matematica",
}
# Conferido contra o gabarito oficial em PDF: TP_LINGUA 0 é inglês e 1 é
# espanhol. A ordem importa duas vezes, no rótulo do caderno e no alinhamento do
# vetor oficial de gabarito, onde o bloco de inglês vem primeiro.
LINGUAS = {"0": "EN", "1": "ES"}
ALTERNATIVAS = set("ABCDE")


def _abrir_texto(zf: zipfile.ZipFile, nome: str) -> io.TextIOWrapper:
    return io.TextIOWrapper(zf.open(nome), encoding="latin-1", newline="")


def _localizar(zf: zipfile.ZipFile, *prefixos: str) -> str:
    """Primeiro CSV cujo nome comece por um dos prefixos, na ordem dada.

    As edições recentes trocaram `MICRODADOS_ENEM_AAAA.csv` por
    `RESULTADOS_AAAA.csv`, com o mesmo conteúdo de respostas.
    """
    for prefixo in prefixos:
        alvos = [
            nome
            for nome in zf.namelist()
            if Path(nome).name.upper().startswith(prefixo) and nome.upper().endswith(".CSV")
        ]
        if len(alvos) > 1:
            raise ValueError(f"Mais de um CSV começando por {prefixo}: {alvos}")
        if alvos:
            return alvos[0]
    raise ValueError(f"O ZIP não contém CSV começando por {' nem '.join(prefixos)}")


def _exigir_colunas(cabecalho: list[str], necessarias: set[str], arquivo: str) -> None:
    ausentes = necessarias - set(cabecalho)
    if ausentes:
        raise ValueError(f"{arquivo} sem colunas esperadas: {', '.join(sorted(ausentes))}")


def ler_itens(zf: zipfile.ZipFile, edicao: str, incluir_adaptados: bool = False) -> tuple[list[dict], list[dict], dict]:
    """Devolve (linhas do mapa, linhas de metadados, auditoria dos itens)."""
    nome = _localizar(zf, "ITENS_PROVA")
    with _abrir_texto(zf, nome) as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        cabecalho = list(leitor.fieldnames or [])
        _exigir_colunas(
            cabecalho,
            {"CO_POSICAO", "SG_AREA", "CO_ITEM", "TX_GABARITO", "CO_PROVA"},
            nome,
        )
        tem_tri = {"NU_PARAM_A", "NU_PARAM_B", "NU_PARAM_C"} <= set(cabecalho)
        tem_lingua = "TP_LINGUA" in cabecalho
        coluna_anulado = "IN_ITEM_ABAN" if "IN_ITEM_ABAN" in cabecalho else None
        coluna_adaptado = "IN_ITEM_ADAPTADO" if "IN_ITEM_ADAPTADO" in cabecalho else None

        brutas = []
        metadados = {}
        anulados = 0
        fora_das_areas = 0
        adaptados = 0
        gabarito_invalido = 0
        for linha in leitor:
            sigla = (linha["SG_AREA"] or "").strip().upper()
            area = AREAS.get(sigla)
            if area is None:
                fora_das_areas += 1
                continue
            if coluna_adaptado is not None and (linha.get(coluna_adaptado) or "").strip() == "1":
                adaptados += 1
                if not incluir_adaptados:
                    continue
            anulado = coluna_anulado is not None and (linha.get(coluna_anulado) or "").strip() == "1"
            if anulado:
                anulados += 1
            prova = (linha["CO_PROVA"] or "").strip()
            lingua = LINGUAS.get((linha.get("TP_LINGUA") or "").strip()) if tem_lingua else None
            gabarito = (linha["TX_GABARITO"] or "").strip().upper()
            if gabarito not in ALTERNATIVAS:
                # Item anulado costuma vir sem gabarito utilizável; ele continua
                # ocupando a posição, com gabarito que ninguém acerta.
                gabarito_invalido += 1
                gabarito = "*"
            item_id = (linha["CO_ITEM"] or "").strip()
            brutas.append(
                {
                    "area": area,
                    "prova": prova,
                    "lingua": lingua,
                    "posicao": int(linha["CO_POSICAO"]),
                    "item_id": item_id,
                    "gabarito": gabarito,
                }
            )
            if item_id not in metadados:
                registro = {"edicao": edicao, "item_id": item_id, "aplicacao": "regular"}
                if tem_tri:
                    for chave, coluna in (("tri_a", "NU_PARAM_A"), ("tri_b", "NU_PARAM_B"), ("tri_c", "NU_PARAM_C")):
                        valor = (linha.get(coluna) or "").strip().replace(",", ".")
                        registro[chave] = valor
                if anulado:
                    registro["aplicacao"] = "anulado"
                metadados[item_id] = registro

    # A posição vem numerada ao longo da prova inteira; o vetor de respostas de
    # cada área começa em 1. Sem descontar o deslocamento da área, a leitura
    # cairia fora do vetor ou, pior, em outra questão.
    deslocamentos = {}
    for bruta in brutas:
        anterior = deslocamentos.get(bruta["area"])
        if anterior is None or bruta["posicao"] < anterior:
            deslocamentos[bruta["area"]] = bruta["posicao"]
    deslocamentos = {area: minimo - 1 for area, minimo in deslocamentos.items()}
    for bruta in brutas:
        bruta["posicao"] -= deslocamentos[bruta["area"]]

    # Em linguagens, cada participante responde um caderno de espanhol ou de
    # inglês. Os itens marcados com língua pertencem a um só desses cadernos; os
    # demais são comuns e precisam aparecer nos dois, senão as posições ficariam
    # descontínuas e nenhum participante casaria com o mapa.
    linguas_por_prova = defaultdict(set)
    for bruta in brutas:
        if bruta["area"] == "linguagens" and bruta["lingua"]:
            linguas_por_prova[bruta["prova"]].add(bruta["lingua"])

    mapa = []
    for bruta in brutas:
        if bruta["area"] == "linguagens":
            if bruta["lingua"]:
                cadernos = [f"{bruta['prova']}-{bruta['lingua']}"]
            else:
                sufixos = sorted(linguas_por_prova.get(bruta["prova"], set()))
                cadernos = [f"{bruta['prova']}-{sufixo}" for sufixo in sufixos] or [bruta["prova"]]
        else:
            cadernos = [bruta["prova"]]
        for caderno in cadernos:
            mapa.append(
                {
                    "edicao": edicao,
                    "area": bruta["area"],
                    "caderno": caderno,
                    "posicao": bruta["posicao"],
                    "item_id": bruta["item_id"],
                    "gabarito": bruta["gabarito"],
                }
            )

    auditoria = {
        "arquivo_itens": nome,
        "parametros_tri_disponiveis": tem_tri,
        "coluna_lingua_disponivel": tem_lingua,
        "linhas_mapa": len(mapa),
        "itens_distintos": len(metadados),
        "itens_anulados": anulados,
        "tratamento_anulados": "mantidos no mapa e marcados como aplicacao=anulado nos metadados",
        "itens_sem_gabarito_utilizavel": gabarito_invalido,
        "itens_de_provas_adaptadas": adaptados,
        "provas_adaptadas_incluidas": incluir_adaptados,
        "linhas_fora_das_quatro_areas": fora_das_areas,
        "deslocamento_de_posicao_por_area": dict(sorted(deslocamentos.items())),
    }
    return mapa, sorted(metadados.values(), key=lambda item: item["item_id"]), auditoria


def _linguas_do_mapa(mapa: list[dict]) -> dict[str, set[str]]:
    """Para cada CO_PROVA de linguagens, quais sufixos de língua existem."""
    linguas = defaultdict(set)
    for linha in mapa:
        if linha["area"] != "linguagens":
            continue
        base, _, sufixo = linha["caderno"].rpartition("-")
        if sufixo in LINGUAS.values():
            linguas[base].add(sufixo)
    return linguas


def escrever_respostas(
    zf: zipfile.ZipFile,
    destino: Path,
    edicao: str,
    gabaritos_por_caderno: dict[tuple[str, str], str],
    faixa_nota: tuple[float, float] | None,
    fracao: int,
    limite_linhas: int | None,
) -> dict:
    nome = _localizar(zf, "RESULTADOS", "MICRODADOS_ENEM")
    contagem_area = Counter()
    descartes = Counter()
    conferencia = {"comparados": 0, "posicoes_conferidas": 0, "divergencias": 0, "exemplos": []}
    participantes_lidos = 0
    participantes_amostrados = 0

    destino.parent.mkdir(parents=True, exist_ok=True)
    with _abrir_texto(zf, nome) as origem, destino.open("w", encoding="utf-8", newline="") as saida:
        leitor = csv.DictReader(origem, delimiter=";")
        cabecalho = list(leitor.fieldnames or [])
        coluna_id = next((coluna for coluna in ("NU_INSCRICAO", "NU_SEQUENCIAL") if coluna in cabecalho), None)
        if coluna_id is None:
            raise ValueError(f"{nome} não traz NU_INSCRICAO nem NU_SEQUENCIAL")
        necessarias = set()
        for sigla in AREAS:
            necessarias |= {f"TP_PRESENCA_{sigla}", f"CO_PROVA_{sigla}", f"TX_RESPOSTAS_{sigla}"}
        _exigir_colunas(cabecalho, necessarias, nome)
        tem_lingua = "TP_LINGUA" in cabecalho
        colunas_nota = {sigla: f"NU_NOTA_{sigla}" for sigla in AREAS if f"NU_NOTA_{sigla}" in cabecalho}
        if faixa_nota and len(colunas_nota) < len(AREAS):
            raise ValueError("Faixa de nota pedida, mas o arquivo não traz NU_NOTA de todas as áreas")
        colunas_gabarito = {sigla: f"TX_GABARITO_{sigla}" for sigla in AREAS if f"TX_GABARITO_{sigla}" in cabecalho}
        cadernos_validos = set(gabaritos_por_caderno)
        cadernos_conferidos = set()

        escritor = csv.writer(saida)
        escritor.writerow(["participante_id", "edicao", "area", "caderno", "respostas", "status"])

        for linha in leitor:
            participantes_lidos += 1
            if limite_linhas is not None and participantes_lidos > limite_linhas:
                participantes_lidos -= 1
                break
            inscricao = (linha[coluna_id] or "").strip()
            if fracao > 1:
                # Amostragem determinística: mesmo participante, mesma decisão,
                # sem depender de semente nem da ordem do arquivo.
                if not inscricao.isdigit() or int(inscricao) % fracao != 0:
                    continue
            participantes_amostrados += 1
            lingua = LINGUAS.get((linha.get("TP_LINGUA") or "").strip()) if tem_lingua else None

            for sigla, area in AREAS.items():
                if (linha.get(f"TP_PRESENCA_{sigla}") or "").strip() != "1":
                    descartes["ausente_ou_eliminado"] += 1
                    continue
                respostas = (linha.get(f"TX_RESPOSTAS_{sigla}") or "").strip().upper()
                if not respostas:
                    descartes["sem_vetor_de_respostas"] += 1
                    continue
                caderno = (linha.get(f"CO_PROVA_{sigla}") or "").strip()
                if not caderno:
                    descartes["sem_codigo_de_prova"] += 1
                    continue
                if sigla == "LC":
                    if lingua is None:
                        descartes["linguagens_sem_lingua_declarada"] += 1
                        continue
                    caderno = f"{caderno}-{lingua}"
                if (area, caderno) not in cadernos_validos:
                    descartes["caderno_ausente_no_mapa"] += 1
                    continue
                if (area, caderno) not in cadernos_conferidos and sigla in colunas_gabarito:
                    # Uma conferência por caderno basta: o gabarito é o mesmo
                    # para todos os participantes daquele caderno.
                    cadernos_conferidos.add((area, caderno))
                    oficial = (linha.get(colunas_gabarito[sigla]) or "").strip().upper()
                    referencia = gabaritos_por_caderno[(area, caderno)]
                    reconstruido = referencia["gabarito"]
                    sobra = len(oficial) - len(reconstruido)
                    conferencia["comparados"] += 1
                    divergentes = []
                    for posicao_caderno, esperado in enumerate(reconstruido, start=1):
                        indice = indice_no_gabarito_oficial(
                            posicao_caderno,
                            referencia["lingua"],
                            referencia["n_posicoes_de_lingua"],
                            sobra,
                        )
                        # Posições anuladas não têm gabarito comparável dos dois lados.
                        if esperado not in ALTERNATIVAS or not 0 <= indice < len(oficial):
                            continue
                        if oficial[indice] not in ALTERNATIVAS:
                            continue
                        conferencia["posicoes_conferidas"] += 1
                        if oficial[indice] != esperado:
                            divergentes.append(posicao_caderno)
                    if divergentes:
                        conferencia["divergencias"] += len(divergentes)
                        if len(conferencia["exemplos"]) < 10:
                            conferencia["exemplos"].append(
                                {
                                    "area": area,
                                    "caderno": caderno,
                                    "posicoes": divergentes[:20],
                                    "oficial": oficial,
                                    "reconstruido": reconstruido,
                                }
                            )
                if faixa_nota:
                    bruto = (linha.get(colunas_nota[sigla]) or "").strip().replace(",", ".")
                    if not bruto:
                        descartes["sem_nota_na_area"] += 1
                        continue
                    nota = float(bruto)
                    if not faixa_nota[0] <= nota <= faixa_nota[1]:
                        descartes["fora_da_faixa_de_nota"] += 1
                        continue
                escritor.writerow([inscricao, edicao, area, caderno, respostas, "presente"])
                contagem_area[area] += 1

    return {
        "arquivo_respostas": nome,
        "coluna_identificadora": coluna_id,
        "conferencia_de_gabarito": conferencia,
        "participantes_lidos": participantes_lidos,
        "participantes_amostrados": participantes_amostrados,
        "fracao_amostragem": f"1 em {fracao}" if fracao > 1 else "todos",
        "faixa_nota": list(faixa_nota) if faixa_nota else None,
        "linhas_por_area": dict(sorted(contagem_area.items())),
        "descartes": dict(sorted(descartes.items())),
    }


def montar_gabaritos_por_caderno(mapa: list[dict]) -> dict[tuple[str, str], dict]:
    """Reconstrói, por caderno, a sequência de gabaritos na ordem das posições.

    Junto vai o que a conferência precisa para alinhar o índice: em linguagens o
    `TX_GABARITO` oficial traz um vetor único com os itens de espanhol, depois os
    de inglês, depois os comuns, enquanto o caderno do participante tem só a
    língua dele.
    """
    por_caderno = defaultdict(dict)
    for linha in mapa:
        por_caderno[(linha["area"], linha["caderno"])][linha["posicao"]] = linha["gabarito"]

    # Posições em que espanhol e inglês trazem itens diferentes, por prova.
    itens_por_caderno = defaultdict(dict)
    for linha in mapa:
        itens_por_caderno[(linha["area"], linha["caderno"])][linha["posicao"]] = linha["item_id"]
    posicoes_de_lingua = {}
    for (area, caderno) in por_caderno:
        base, _, sufixo = caderno.rpartition("-")
        if area != "linguagens" or sufixo not in LINGUAS.values():
            continue
        espanhol = itens_por_caderno.get((area, f"{base}-ES"), {})
        ingles = itens_por_caderno.get((area, f"{base}-EN"), {})
        divergentes = [posicao for posicao in espanhol if espanhol[posicao] != ingles.get(posicao)]
        posicoes_de_lingua[base] = len(divergentes)

    gabaritos = {}
    for chave, posicoes in por_caderno.items():
        area, caderno = chave
        base, _, sufixo = caderno.rpartition("-")
        lingua = sufixo if area == "linguagens" and sufixo in LINGUAS.values() else None
        gabaritos[chave] = {
            "gabarito": "".join(posicoes[posicao] for posicao in sorted(posicoes)),
            "lingua": lingua,
            "n_posicoes_de_lingua": posicoes_de_lingua.get(base, 0) if lingua else 0,
        }
    return gabaritos


def indice_no_gabarito_oficial(posicao: int, lingua: str | None, n_lingua: int, sobra: int) -> int:
    """Traduz uma posição do caderno para o índice no vetor oficial de gabarito.

    `sobra` é quanto o vetor oficial é maior que o caderno. Zero significa que os
    dois já estão alinhados. Em linguagens, o bloco de inglês vem primeiro e o de
    espanhol logo depois, então espanhol fica deslocado do início ao fim e inglês
    só a partir do fim do seu próprio bloco.
    """
    if sobra == 0:
        return posicao - 1
    if lingua == "EN":
        return posicao - 1 if posicao <= n_lingua else posicao - 1 + n_lingua
    if lingua == "ES":
        return posicao - 1 + n_lingua
    return posicao - 1


def gravar_csv(caminho: Path, linhas: list[dict], colunas: list[str]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas, extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(linhas)


def _faixa(texto: str | None) -> tuple[float, float] | None:
    if not texto:
        return None
    minimo, _, maximo = texto.partition(":")
    if not maximo:
        raise ValueError("Faixa de nota deve ser MIN:MAX, por exemplo 500:1000")
    return (float(minimo), float(maximo))


def main() -> int:
    parser = argparse.ArgumentParser(description="Converte o ZIP de microdados do ENEM nos CSVs do contrato.")
    parser.add_argument("--zip", required=True, type=Path)
    parser.add_argument("--edicao", required=True)
    parser.add_argument("--saida", required=True, type=Path, help="pasta de destino")
    parser.add_argument(
        "--fracao",
        type=int,
        default=1,
        help="amostra 1 participante a cada N; 1 usa todos",
    )
    parser.add_argument("--faixa-nota", help="MIN:MAX na nota da própria área, para taxa de acerto condicionada")
    parser.add_argument("--limite-linhas", type=int, help="lê no máximo N participantes; para inspeção rápida")
    parser.add_argument("--incluir-adaptados", action="store_true", help="mantém as provas de acessibilidade")
    parser.add_argument(
        "--ignorar-divergencia-gabarito",
        action="store_true",
        help="grava mesmo se o gabarito reconstruído não bater com o oficial",
    )
    argumentos = parser.parse_args()

    if argumentos.fracao < 1:
        raise ValueError("--fracao deve ser 1 ou maior")
    faixa = _faixa(argumentos.faixa_nota)

    with zipfile.ZipFile(argumentos.zip) as zf:
        mapa, metadados, auditoria_itens = ler_itens(zf, argumentos.edicao, argumentos.incluir_adaptados)
        if not mapa:
            raise ValueError("Nenhum item aproveitável foi lido do ITENS_PROVA")
        auditoria_respostas = escrever_respostas(
            zf,
            argumentos.saida / "respostas.csv",
            argumentos.edicao,
            montar_gabaritos_por_caderno(mapa),
            faixa,
            argumentos.fracao,
            argumentos.limite_linhas,
        )

    conferencia = auditoria_respostas["conferencia_de_gabarito"]
    if conferencia["divergencias"] and not argumentos.ignorar_divergencia_gabarito:
        raise SystemExit(
            f"O gabarito reconstruído diverge do oficial em {conferencia['divergencias']} posições "
            f"de {conferencia['posicoes_conferidas']} conferidas. Isso indica mapeamento errado de "
            f"posição ou de caderno; corrija antes de usar os números. Exemplos: "
            f"{json.dumps(conferencia['exemplos'][:2], ensure_ascii=False)}"
        )

    mapa.sort(key=lambda linha: (linha["area"], linha["caderno"], linha["posicao"]))
    gravar_csv(
        argumentos.saida / "mapa_cadernos.csv",
        mapa,
        ["edicao", "area", "caderno", "posicao", "item_id", "gabarito"],
    )
    colunas_metadados = ["edicao", "item_id", "aplicacao"]
    if auditoria_itens["parametros_tri_disponiveis"]:
        colunas_metadados += ["tri_a", "tri_b", "tri_c"]
    gravar_csv(argumentos.saida / "metadados_itens.csv", metadados, colunas_metadados)

    auditoria = {
        "edicao": argumentos.edicao,
        "zip": str(argumentos.zip),
        "itens": auditoria_itens,
        "respostas": auditoria_respostas,
        "linguas_por_prova_de_linguagens": {
            base: sorted(sufixos) for base, sufixos in sorted(_linguas_do_mapa(mapa).items())
        },
    }
    (argumentos.saida / "auditoria_ingestao.json").write_text(
        json.dumps(auditoria, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"{auditoria_itens['linhas_mapa']} posições mapeadas, "
        f"{auditoria_itens['itens_distintos']} itens distintos, "
        f"{sum(auditoria_respostas['linhas_por_area'].values())} respostas escritas",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
