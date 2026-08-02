#!/usr/bin/env python3
"""Liga o enunciado de cada questão ao item_id oficial e à sua taxa de acerto.

Os microdados dão a dificuldade mas não o texto; os PDFs de prova dão o texto mas
não o `CO_ITEM`. A ponte entre os dois é a posição impressa, que é exatamente o
`CO_POSICAO` do arquivo oficial.

Para não depender do nome do arquivo, o caderno é identificado por casamento de
gabarito: o PDF de gabarito é lido e comparado com a sequência reconstruída de
cada `CO_PROVA`. Só um caderno bate, e se nenhum bater o script para em vez de
adivinhar.

Limitação registrada e medida: questões que dependem de imagem, gráfico ou
partitura perdem informação na extração de texto. O relatório marca cada item com
`tem_texto_suficiente` para que essa parte do corpus possa ser tratada à parte.
"""
from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path

try:
    from .comum import gravar_json, ler_json
    from .ingerir_microdados_enem import montar_gabaritos_por_caderno
except ImportError:
    from comum import gravar_json, ler_json
    from ingerir_microdados_enem import montar_gabaritos_por_caderno


ALTERNATIVAS = "ABCDE"
MARCADOR_QUESTAO = re.compile(r"QUEST[AÃ]O\s+(\d+)", re.IGNORECASE)
# A redação do cabeçalho muda entre edições: 2022 escreve "(opção: inglês)" e
# 2024 escreve "(opção inglês)".
MARCADOR_BLOCO = re.compile(
    r"quest[oõ]es\s+de\s+(\d+)\s+a\s+(\d+)\s*(?:\(\s*op[cç][aã]o\s*:?\s*(ingl[eê]s|espanhol)\s*\))?",
    re.IGNORECASE,
)
LINGUA_POR_NOME = {"ingles": "EN", "espanhol": "ES"}


def _sem_acento(texto: str) -> str:
    return "".join(
        caractere
        for caractere in unicodedata.normalize("NFKD", texto)
        if not unicodedata.combining(caractere)
    ).lower()


def texto_do_pdf(caminho: Path) -> str:
    import pypdf

    leitor = pypdf.PdfReader(str(caminho))
    return "\n".join(pagina.extract_text() or "" for pagina in leitor.pages)


def ler_gabarito_pdf(texto: str) -> dict[int, dict[str, str]]:
    """Lê a tabela de gabarito. Posições de língua trazem duas colunas."""
    gabaritos: dict[int, dict[str, str]] = {}
    for linha in texto.splitlines():
        partes = linha.split()
        if len(partes) == 2 and partes[0].isdigit() and partes[1] in ALTERNATIVAS:
            gabaritos.setdefault(int(partes[0]), {})["comum"] = partes[1]
        elif (
            len(partes) == 3
            and partes[0].isdigit()
            and partes[1] in ALTERNATIVAS
            and partes[2] in ALTERNATIVAS
        ):
            # A tabela lista inglês antes de espanhol.
            gabaritos.setdefault(int(partes[0]), {}).update({"EN": partes[1], "ES": partes[2]})
    if not gabaritos:
        raise ValueError("Não foi possível ler nenhuma linha de gabarito do PDF")
    return gabaritos


def extrair_questoes(texto: str) -> list[dict]:
    """Fatia o caderno em questões, marcando a qual bloco de língua pertencem.

    A numeração impressa reinicia entre o bloco de inglês e o de espanhol, então
    a língua corrente precisa ser rastreada pelos títulos de bloco.
    """
    eventos = []
    for encontro in MARCADOR_BLOCO.finditer(texto):
        nome = encontro.group(3)
        lingua = LINGUA_POR_NOME.get(_sem_acento(nome)) if nome else None
        eventos.append((encontro.start(), "bloco", lingua))
    for encontro in MARCADOR_QUESTAO.finditer(texto):
        eventos.append((encontro.start(), "questao", int(encontro.group(1))))
    eventos.sort()

    questoes = []
    lingua_corrente = None
    for indice, (posicao_texto, tipo, valor) in enumerate(eventos):
        if tipo == "bloco":
            lingua_corrente = valor
            continue
        fim = len(texto)
        for posterior, _, _ in eventos[indice + 1 :]:
            fim = posterior
            break
        questoes.append(
            {
                "posicao_impressa": valor,
                "lingua": lingua_corrente,
                "texto": texto[posicao_texto:fim].strip(),
            }
        )
    return questoes


MARCADOR_ALTERNATIVA = re.compile(r"(?m)^([A-E])(?=[ \t]|$)")
ENUNCIADO_CURTO = 300
ALTERNATIVAS_SEM_TEXTO = 40
# Cada página traz marca d'água e código de barras que a extração mistura ao
# enunciado, e uma questão pode atravessar a virada de página.
RUIDO_DE_PAGINA = (
    re.compile(r"(?:ENEM\s*\d{4}\s*)+"),
    re.compile(r"\*[0-9A-Z]{4,}\*"),
)


def limpar_ruido_de_pagina(texto: str) -> str:
    for padrao in RUIDO_DE_PAGINA:
        texto = padrao.sub(" ", texto)
    return re.sub(r"[ \t]{2,}", " ", texto).strip()


def separar_enunciado(texto: str) -> tuple[str, str] | None:
    """Divide a questão entre enunciado e bloco de alternativas.

    A letra da alternativa às vezes fica sozinha na linha e às vezes vem com o
    texto ao lado, então não dá para exigir um formato só. Para não confundir um
    "A" de artigo no início de linha com a alternativa A, é exigida a sequência
    completa de A a E, e vale a última ocorrência dela.
    """
    corpo = limpar_ruido_de_pagina(MARCADOR_QUESTAO.sub("", texto))
    letras = [(encontro.start(), encontro.group(1)) for encontro in MARCADOR_ALTERNATIVA.finditer(corpo)]
    for indice in range(len(letras) - 5, -1, -1):
        if [letra for _, letra in letras[indice : indice + 5]] == list(ALTERNATIVAS):
            inicio = letras[indice][0]
            return corpo[:inicio].strip(), corpo[inicio:].strip()
    return None


def _texto_util_das_alternativas(alternativas: str) -> int:
    """Quanto sobra depois de tirar as letras: alternativa em imagem sobra vazia."""
    return len(re.sub(r"(?m)^[A-E][ \t]*", "", alternativas).strip())


def sequencias_de_itens(mapa: list[dict]) -> dict[tuple[str, str], tuple[str, ...]]:
    """Sequência de item_id por posição, por área e CO_PROVA."""
    por_prova: dict[tuple[str, str], dict[int, str]] = {}
    for linha in mapa:
        base, _, sufixo = linha["caderno"].rpartition("-")
        prova = base if sufixo in ("ES", "EN") else linha["caderno"]
        por_prova.setdefault((linha["area"], prova), {})[linha["posicao"]] = linha["item_id"]
    return {
        chave: tuple(posicoes[posicao] for posicao in sorted(posicoes))
        for chave, posicoes in por_prova.items()
    }


def identificar_cadernos(
    gabarito_pdf: dict[int, dict[str, str]],
    gabaritos_por_caderno: dict[tuple[str, str], dict],
    deslocamentos: dict[str, int],
    tamanhos: dict[str, int],
    sequencias: dict[tuple[str, str], tuple[str, ...]] | None = None,
) -> dict[str, str]:
    """Descobre, por área, qual CO_PROVA corresponde ao PDF lido."""
    encontrados = {}
    for area, deslocamento in sorted(deslocamentos.items()):
        tamanho = tamanhos[area]
        posicoes = range(deslocamento + 1, deslocamento + tamanho + 1)
        if not any(posicao in gabarito_pdf for posicao in posicoes):
            continue  # esta área não está neste caderno
        candidatos = []
        for (area_caderno, caderno), referencia in gabaritos_por_caderno.items():
            if area_caderno != area:
                continue
            base, _, sufixo = caderno.rpartition("-")
            lingua = sufixo if sufixo in ("ES", "EN") else None
            esperado = referencia["gabarito"]
            confere = True
            comparadas = 0
            for indice, posicao_global in enumerate(posicoes):
                letra_mapa = esperado[indice] if indice < len(esperado) else "*"
                entrada = gabarito_pdf.get(posicao_global, {})
                letra_pdf = entrada.get(lingua) if lingua and lingua in entrada else entrada.get("comum")
                if letra_mapa not in ALTERNATIVAS or letra_pdf is None:
                    continue  # posição anulada ou ausente dos dois lados
                comparadas += 1
                if letra_mapa != letra_pdf:
                    confere = False
                    break
            if confere and comparadas >= 20:
                candidatos.append(caderno)
        if not candidatos:
            raise ValueError(
                f"Nenhum caderno de {area} bate com o gabarito do PDF. "
                f"O PDF pode ser de outra edição ou de uma aplicação que não está nos microdados."
            )
        # Em linguagens as duas línguas compartilham as posições comuns, então as
        # duas variantes do mesmo CO_PROVA batem: é o esperado, não ambiguidade.
        bases = {caderno.rpartition("-")[0] or caderno for caderno in candidatos}
        if len(bases) > 1:
            # Uma mesma prova pode ser registrada sob mais de um CO_PROVA, uma
            # por aplicação. Se a ordem dos itens for idêntica, o vínculo com o
            # texto é o mesmo e a escolha não altera nada; se não for, o script
            # não tem como saber de qual caderno é o PDF.
            conjuntos = {sequencias.get((area, base)) for base in bases} if sequencias else {None}
            if len(conjuntos) > 1 or None in conjuntos:
                raise ValueError(
                    f"Gabarito de {area} bate com mais de um CO_PROVA e a ordem dos itens difere: "
                    f"{sorted(bases)}"
                )
        encontrados[area] = sorted(candidatos)[0].rpartition("-")[0] or candidatos[0]
    if not encontrados:
        raise ValueError("O PDF de gabarito não cobre nenhuma área conhecida")
    return encontrados


def vincular(
    questoes: list[dict],
    cadernos: dict[str, str],
    mapa: list[dict],
    deslocamentos: dict[str, int],
    tamanhos: dict[str, int],
) -> tuple[list[dict], dict]:
    por_chave = {}
    variantes = {}
    for linha in mapa:
        base, _, sufixo = linha["caderno"].rpartition("-")
        prova = base or linha["caderno"]
        lingua = sufixo if sufixo in ("ES", "EN") else None
        por_chave[(linha["area"], prova, lingua, linha["posicao"])] = linha["item_id"]
        variantes.setdefault((linha["area"], prova, linha["posicao"]), set()).add(linha["item_id"])
    # As posições comuns de linguagens existem nos dois cadernos de língua, mas
    # são impressas uma vez só, sem marcação de idioma. Quando as variantes
    # apontam para o mesmo item, a busca sem língua também resolve.
    for (area, prova, posicao), itens in variantes.items():
        if len(itens) == 1:
            por_chave.setdefault((area, prova, None, posicao), next(iter(itens)))

    def area_da_posicao(posicao: int) -> str | None:
        for area, deslocamento in deslocamentos.items():
            if deslocamento < posicao <= deslocamento + tamanhos[area]:
                return area
        return None

    vinculados = []
    sem_vinculo = []
    for questao in questoes:
        area = area_da_posicao(questao["posicao_impressa"])
        if area is None or area not in cadernos:
            sem_vinculo.append(questao["posicao_impressa"])
            continue
        posicao = questao["posicao_impressa"] - deslocamentos[area]
        item_id = por_chave.get((area, cadernos[area], questao["lingua"], posicao))
        if item_id is None:
            sem_vinculo.append(questao["posicao_impressa"])
            continue
        partes = separar_enunciado(questao["texto"])
        enunciado, alternativas = partes if partes else ("", "")
        vinculados.append(
            {
                "item_id": item_id,
                "area": area,
                "caderno": cadernos[area],
                "lingua": questao["lingua"],
                "posicao_impressa": questao["posicao_impressa"],
                "posicao_na_area": posicao,
                "alternativas_legiveis": partes is not None,
                "n_caracteres_enunciado": len(enunciado),
                "n_caracteres_alternativas": _texto_util_das_alternativas(alternativas),
                # Heurística, não medição: enunciado curto quase sempre significa
                # que o conteúdo está numa imagem, gráfico ou partitura que a
                # extração de texto não alcança. Alternativas praticamente vazias
                # significam que as próprias opções são figuras, caso em que o
                # item é inútil para um estimador que só lê texto.
                "provavel_dependencia_de_imagem": partes is not None
                and (
                    len(enunciado) < ENUNCIADO_CURTO
                    or _texto_util_das_alternativas(alternativas) < ALTERNATIVAS_SEM_TEXTO
                ),
                "alternativas_em_imagem": partes is not None
                and _texto_util_das_alternativas(alternativas) < ALTERNATIVAS_SEM_TEXTO,
                "enunciado": enunciado,
                "alternativas": alternativas,
                "texto": questao["texto"],
            }
        )

    duplicados = len(vinculados) - len({item["item_id"] for item in vinculados})
    auditoria = {
        "cadernos_identificados": cadernos,
        "questoes_extraidas": len(questoes),
        "itens_vinculados": len(vinculados),
        "itens_distintos": len({item["item_id"] for item in vinculados}),
        "vinculos_duplicados": duplicados,
        "posicoes_sem_vinculo": sorted(set(sem_vinculo)),
        "alternativas_ilegiveis": [
            {"item_id": item["item_id"], "area": item["area"], "posicao_impressa": item["posicao_impressa"]}
            for item in vinculados
            if not item["alternativas_legiveis"]
        ],
        "com_provavel_dependencia_de_imagem": sum(
            1 for item in vinculados if item["provavel_dependencia_de_imagem"]
        ),
    }
    return vinculados, auditoria


def carregar_mapa(caminho: Path) -> list[dict]:
    import csv

    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        return [
            {**linha, "posicao": int(linha["posicao"])}
            for linha in csv.DictReader(arquivo)
        ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Vincula o texto das questões ao item_id oficial.")
    parser.add_argument("--prova-pdf", required=True, type=Path)
    parser.add_argument("--gabarito-pdf", required=True, type=Path)
    parser.add_argument("--mapa-cadernos", required=True, type=Path)
    parser.add_argument("--auditoria-ingestao", required=True, type=Path, help="para os deslocamentos de posição")
    parser.add_argument("--saida", required=True, type=Path)
    argumentos = parser.parse_args()

    mapa = carregar_mapa(argumentos.mapa_cadernos)
    deslocamentos = ler_json(argumentos.auditoria_ingestao)["itens"]["deslocamento_de_posicao_por_area"]
    tamanhos = {}
    for linha in mapa:
        tamanhos[linha["area"]] = max(tamanhos.get(linha["area"], 0), linha["posicao"])

    gabarito_pdf = ler_gabarito_pdf(texto_do_pdf(argumentos.gabarito_pdf))
    cadernos = identificar_cadernos(
        gabarito_pdf,
        montar_gabaritos_por_caderno(mapa),
        deslocamentos,
        tamanhos,
        sequencias_de_itens(mapa),
    )
    questoes = extrair_questoes(texto_do_pdf(argumentos.prova_pdf))
    vinculados, auditoria = vincular(questoes, cadernos, mapa, deslocamentos, tamanhos)

    gravar_json(argumentos.saida, {"auditoria": auditoria, "itens": vinculados})
    print(
        f"cadernos {cadernos}; {auditoria['itens_distintos']} itens vinculados; "
        f"{len(auditoria['alternativas_ilegiveis'])} sem alternativas legíveis; "
        f"{auditoria['com_provavel_dependencia_de_imagem']} provavelmente dependem de imagem"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
