#!/usr/bin/env python3
"""Calibra o lote organizado do Simulado 01 SSA 1 sem alterar o DOCX."""

from __future__ import annotations

import csv
import json
import statistics
from pathlib import Path
from typing import Any

try:
    from .calibrar import calibrar_prova
    from .comum import ler_json
except ImportError:
    from calibrar import calibrar_prova
    from comum import ler_json


RAIZ = Path(__file__).resolve().parents[1]
GUIA = RAIZ.parent
ORIGEM = (
    GUIA
    / "simulados_ssa_upe"
    / "simulados"
    / "simulado_01_ssa1"
    / "feitos_arrumado"
)
DOCX = ORIGEM / "simulado_01_ssa1_ORGANIZADO.docx"
GABARITO = ORIGEM / "GABARITO_simulado_01.json"
MODELO = RAIZ / "modelos" / "proxy_ssa_v0.1.0.json"
ESPELHO_D1 = RAIZ / "relatorios" / "ssa1_2025" / "resultado_dia1_ingles.json"
ESPELHO_D2 = RAIZ / "relatorios" / "ssa1_2025" / "resultado_dia2.json"
PROCESSADO = (
    RAIZ
    / "dados"
    / "processados"
    / "simulados"
    / "simulado_01_ssa1"
    / "lote_organizado_2026-07-23"
)
RELATORIOS = RAIZ / "relatorios" / "simulado_01_ssa1" / "lote_organizado_2026-07-23"

DIMENSOES = (
    "dominio_conteudo",
    "operacao_cognitiva",
    "etapas_dependentes",
    "informacao_representacao",
    "discriminacao_distratores",
)

ITENS = {
    1: ("lingua_portuguesa", (1, 1, 0, 1, 2), "D", "Distingue variação diatópica e diastrática na construção da voz do narrador, com distratores conceitualmente próximos."),
    2: ("lingua_portuguesa", (0, 1, 0, 1, 1), "B", "Aplica o conceito de preconceito linguístico a uma afirmação explicitamente normativa."),
    3: ("lingua_portuguesa", (1, 2, 1, 2, 2), "C", "Integra o soneto, reconhece o raciocínio paradoxal conceptista e discrimina sínteses interpretativas próximas."),
    4: ("lingua_portuguesa", (1, 2, 1, 2, 2), "E", "Compara dois textos literários longos e articula concepções opostas de imaginação e existência."),
    5: ("lingua_portuguesa", (0, 1, 0, 1, 1), "C", "Interpreta o deslocamento semântico de “indicador” pela relação entre fala e gesto na tirinha."),
    6: ("lingua_portuguesa", (1, 1, 1, 2, 2), "E", "Rastreia referentes pronominais e conectores em dois textos quinhentistas."),
    12: ("arte", (0, 1, 0, 1, 1), "A", "Relaciona arte e território; o próprio texto oferece quase integralmente as duas relações exigidas."),
    13: ("arte", (1, 1, 0, 1, 1), "D", "Infere o caráter popular do TEP a partir da circulação e do palco ambulante descritos."),
    15: ("educacao_fisica", (2, 1, 1, 1, 2), "B", "Integra capoeira e huka-huka e exige conhecimento específico sobre ritual, preparação corporal e regras."),
    17: ("educacao_fisica", (0, 1, 0, 1, 1), "A", "Distingue finalidade escolar e rendimento competitivo com a resposta praticamente explicitada no texto."),
    24: ("geografia", (0, 1, 0, 1, 1), "B", "Reconhece a paisagem como interação de elementos naturais e ações humanas já descrita no comando."),
    25: ("geografia", (1, 1, 0, 1, 1), "B", "Aplica a relação entre inclinação terrestre, incidência solar e duração do dia nos solstícios."),
    28: ("geografia", (1, 2, 2, 1, 1), "B", "Converte escala linear, calcula área real em km² e hectares e aplica a fração cultivável."),
    49: ("matematica", (1, 1, 2, 1, 1), "D", "Extrapola três períodos de crescimento exponencial a partir do valor de 2023."),
    53: ("matematica", (1, 1, 2, 0, 2), "E", "Combina porcentagem de resíduo e porcentagem remanescente e converte o produto para decimal."),
    55: ("matematica", (1, 1, 1, 2, 1), "B", "Determina sete horas de permanência e aplica o terceiro ramo da função por partes."),
    59: ("matematica", (1, 1, 0, 1, 1), "D", "Seleciona a mediana para reduzir a influência do valor extremo e lê a posição central da lista."),
    60: ("matematica", (1, 2, 2, 2, 1), "C", "Extrai quinze valores do gráfico, calcula quatro medidas e ordena os resultados."),
    66: ("matematica", (1, 2, 2, 2, 2), "A", "Normaliza produção por item, combina quatro grandezas e compara 17.280 kits com 19.100 pedidos."),
    68: ("biologia", (2, 1, 1, 1, 2), "B", "Compara controles e conclusões dos experimentos de Redi e Pasteur e evita extrapolação sobre a origem primordial."),
    72: ("biologia", (1, 0, 0, 0, 1), "B", "Recorda diretamente que lactose é carboidrato dissacarídeo digerido pela lactase."),
    88: ("biologia", (1, 1, 0, 1, 1), "C", "Relaciona microtúbulos ao fuso e actina/miosina ao anel contrátil; a figura antecipa as relações."),
}

COMPARADORES = {
    1: ["SSA1-2025-D1-Q02", "SSA1-2025-D1-Q09", "SSA1-2025-D1-Q16"],
    2: ["SSA1-2025-D1-Q01", "SSA1-2025-D1-Q04", "SSA1-2025-D1-Q05"],
    3: ["SSA1-2025-D1-Q06", "SSA1-2025-D1-Q09", "SSA1-2025-D1-Q10"],
    4: ["SSA1-2025-D1-Q06", "SSA1-2025-D1-Q10", "SSA1-2025-D1-Q11"],
    5: ["SSA1-2025-D1-Q08", "SSA1-2025-D1-Q16", "SSA1-2025-D1-Q19"],
    6: ["SSA1-2025-D1-Q03", "SSA1-2025-D1-Q05", "SSA1-2025-D1-Q11"],
    12: ["SSA1-2025-D1-Q13", "SSA1-2025-D1-Q14", "SSA1-2025-D1-Q19"],
    13: ["SSA1-2025-D1-Q12", "SSA1-2025-D1-Q14", "SSA1-2025-D1-Q36"],
    15: ["SSA1-2025-D1-Q16", "SSA1-2025-D1-Q17", "SSA1-2025-D1-Q19"],
    17: ["SSA1-2025-D1-Q15", "SSA1-2025-D1-Q16", "SSA1-2025-D1-Q18"],
    24: ["SSA1-2025-D1-Q25", "SSA1-2025-D1-Q31", "SSA1-2025-D1-Q33"],
    25: ["SSA1-2025-D1-Q28", "SSA1-2025-D1-Q35", "SSA1-2025-D1-Q42"],
    28: ["SSA1-2025-D1-Q24", "SSA1-2025-D1-Q25", "SSA1-2025-D1-Q35"],
    49: ["SSA1-2025-D2-Q09", "SSA1-2025-D2-Q10", "SSA1-2025-D2-Q20"],
    53: ["SSA1-2025-D2-Q02", "SSA1-2025-D2-Q04", "SSA1-2025-D2-Q15"],
    55: ["SSA1-2025-D2-Q09", "SSA1-2025-D2-Q12", "SSA1-2025-D2-Q20"],
    59: ["SSA1-2025-D2-Q01", "SSA1-2025-D2-Q11", "SSA1-2025-D2-Q13"],
    60: ["SSA1-2025-D2-Q01", "SSA1-2025-D2-Q13", "SSA1-2025-D2-Q21"],
    66: ["SSA1-2025-D2-Q05", "SSA1-2025-D2-Q15", "SSA1-2025-D2-Q21"],
    68: ["SSA1-2025-D2-Q27", "SSA1-2025-D2-Q32", "SSA1-2025-D2-Q33"],
    72: ["SSA1-2025-D2-Q23", "SSA1-2025-D2-Q27", "SSA1-2025-D2-Q39"],
    88: ["SSA1-2025-D2-Q32", "SSA1-2025-D2-Q33", "SSA1-2025-D2-Q43"],
}


def gravar_json(caminho: Path, valor: Any) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(valor, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def carregar_espelho() -> dict[str, dict[str, Any]]:
    itens = ler_json(ESPELHO_D1)["itens"] + ler_json(ESPELHO_D2)["itens"]
    return {item["item_id"]: item for item in itens}


def id_espelho(posicao: int) -> str:
    if posicao <= 45:
        return f"SSA1-2025-D1-Q{posicao:02d}"
    return f"SSA1-2025-D2-Q{posicao - 45:02d}"


def ruidos(posicao: int) -> list[str]:
    saida = ["cabeçalho editorial revela posição e tópico antes do enunciado"]
    if posicao not in (49, 55):
        saida.append("marcação “(Correta)” ou “(C)” revela a resposta no DOCX")
    if posicao == 15:
        saida += [
            "rótulo do slot (“Esporte e benefícios para a saúde”) não corresponde ao foco em lutas e ritualidade",
            "fonte citada no item cobre capoeira, mas não documenta os detalhes de huka-huka",
        ]
    if posicao == 49:
        saida.append("contexto jornalístico não participa da resolução matemática")
    if posicao == 60:
        saida.append("notícia e fotografia são extensão contextual sem função no cálculo")
    if posicao == 88:
        saida.append("a própria figura nomeia fuso e anel contrátil, antecipando a resposta")
    return saida


def montar_entrada(
    gabarito_declarado: dict[str, str],
    espelho: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any], dict[int, dict[str, Any]]]:
    metadados = {}
    entradas = []
    for posicao, (area, valores, resposta, justificativa) in ITENS.items():
        espelho_id = id_espelho(posicao)
        espelho_item = espelho[espelho_id]
        comparadores = []
        for comparador_id in COMPARADORES[posicao]:
            comparador = espelho[comparador_id]
            comparadores.append(
                {
                    "item_id": comparador_id,
                    "origem": "SSA 1 2025 oficial",
                    "nota_editorial": comparador["nota_editorial"],
                    "motivo_semelhanca": "mesma área e operação ou família funcional próxima",
                }
            )
        espelho_motor = None
        if espelho_item["nota_editorial"] is not None:
            espelho_motor = {
                "item_id": espelho_id,
                "nota_editorial": espelho_item["nota_editorial"],
                "origem": "SSA 1 2025 oficial — mesma posição lógica",
            }
        item_id = f"SIM1-Q{posicao:02d}"
        entradas.append(
            {
                "item_id": item_id,
                "localizacao": f"{DOCX.as_posix()} · item {posicao}",
                "fase": "SSA1",
                "area": area,
                "valido": True,
                "dimensoes": dict(zip(DIMENSOES, valores)),
                "justificativa": justificativa,
                "ruidos": ruidos(posicao),
                "comparadores": comparadores,
                "espelho": espelho_motor,
            }
        )
        declarado = gabarito_declarado[str(posicao)].upper()
        metadados[posicao] = {
            "item_id": item_id,
            "posicao": posicao,
            "dia": 1 if posicao <= 45 else 2,
            "posicao_no_dia": posicao if posicao <= 45 else posicao - 45,
            "gabarito_declarado": declarado,
            "gabarito_resolvido": resposta,
            "status_gabarito": (
                "resolvido_pela_calibracao"
                if declarado == "?"
                else "confirmado"
                if declarado == resposta
                else "divergente"
            ),
            "espelho_id": espelho_id,
            "espelho_validade": espelho_item["validade"],
            "espelho_nota": espelho_item["nota_editorial"],
        }
    return {"prova_id": "SIMULADO_01_SSA1_LOTE_ORGANIZADO_2026-07-23", "itens": entradas}, metadados


def enriquecer(
    resultado: dict[str, Any],
    metadados: dict[int, dict[str, Any]],
) -> dict[str, Any]:
    por_id = {valor["item_id"]: valor for valor in metadados.values()}
    for item in resultado["itens"]:
        meta = por_id[item["item_id"]]
        item.update(meta)
        if meta["espelho_nota"] is None:
            item["diferenca_espelho"] = None
            item["alinhamento_espelho"] = "não comparável — espelho não classificável"
    return resultado


def pct(valor: float | None) -> str:
    return "—" if valor is None else f"{valor * 100:.0f}%"


def faixa(valor: str | None) -> str:
    return "não classificável" if valor is None else valor


def gerar_relatorio(resultado: dict[str, Any]) -> str:
    itens = resultado["itens"]
    comparaveis = [item for item in itens if item["espelho_nota"] is not None]
    desalinhados = [
        item for item in comparaveis if abs(item["diferenca_espelho"]) >= 3
    ]
    mais_dificeis = sorted(
        itens,
        key=lambda item: (-item["nota_editorial"], item["posicao"]),
    )
    linhas = [
        "# Calibração do Simulado 01 SSA 1 — lote organizado",
        "",
        "## Resultado executivo",
        "",
        f"O DOCX contém **{len(itens)} questões**, não as 90 posições de uma prova completa. A calibração abaixo descreve apenas o lote presente nas posições {', '.join(str(item['posicao']) for item in itens)}.",
        "",
        f"- Nota editorial média: **{resultado['perfil_geral']['media_nota_editorial']:.2f}/10**; mediana: **{resultado['perfil_geral']['mediana_nota_editorial']:.1f}/10**.",
        f"- Acerto médio previsto: **{pct(resultado['perfil_geral']['media_acerto_previsto'])}**, como `estimativa provisória` e selo `proxy SSA`.",
        f"- Itens comparáveis à mesma posição do espelho: **{len(comparaveis)}**; desalinhamentos de três ou mais pontos: **{len(desalinhados)}**.",
        "- O arquivo está **bloqueado para aplicação a candidatos** enquanto mantiver os marcadores “(Correta)”/“(C)” e os cabeçalhos que revelam tópico.",
        "",
        "A dificuldade foi pontuada supondo uma versão limpa, sem essas marcações editoriais.",
        "",
        "## Gabarito",
        "",
        "- As 20 respostas já declaradas conferem com a resolução independente.",
        "- `SIM1-Q49 = D` (37,6 × 1,7³ ≈ 185 GW).",
        "- `SIM1-Q55 = B` (sete horas: 12,50 + 3,80×3 + 2,50×2 = R$ 28,90).",
        "",
        "## Perfil por área",
        "",
        "| Área | Itens | Nota média | Acerto médio previsto |",
        "|---|---:|---:|---:|",
    ]
    for nome_area, perfil in resultado["perfil_por_area"].items():
        linhas.append(
            f"| {nome_area} | {perfil['n_itens']} | "
            f"{perfil['media_nota_editorial']:.2f} | {pct(perfil['media_acerto_previsto'])} |"
        )
    linhas += [
        "",
        "## Picos de dificuldade",
        "",
    ]
    for item in mais_dificeis[:6]:
        linhas.append(
            f"- **{item['item_id']}** — {item['nota_editorial']}/10, "
            f"{pct(item['acerto_previsto'])}, faixa {faixa(item['faixa'])}."
        )
    linhas += [
        "",
        "## Desalinhamentos em relação ao espelho 2025",
        "",
        "| Item | Nota autoral | Espelho | Diferença | Leitura |",
        "|---|---:|---:|---:|---|",
    ]
    for item in desalinhados:
        sentido = "mais difícil" if item["diferenca_espelho"] > 0 else "mais fácil"
        linhas.append(
            f"| {item['item_id']} | {item['nota_editorial']} | {item['espelho_nota']} | "
            f"{item['diferenca_espelho']:+d} | {sentido} |"
        )
    linhas += [
        "",
        "A média do lote fica relativamente próxima do espelho, mas isso esconde oscilações fortes por posição. O principal problema não é a média: é a alternância entre itens muito mais fáceis e muito mais difíceis que seus pares.",
        "",
        "## Achados editoriais",
        "",
        "- **Marcadores de resposta:** 20 questões exibem “(Correta)” ou “(C)” junto à alternativa certa.",
        "- **Cabeçalhos de produção:** todos os itens revelam posição, código, disciplina e tópico; em Matemática, isso antecipa a ferramenta de resolução.",
        "- **Q15:** o slot diz “Esporte e seus benefícios para a saúde”, mas o item avalia lutas e ritualidade. Os dados de huka-huka são verificáveis, porém a fonte citada no item documenta apenas capoeira.",
        "- **Q49 e Q60:** parte do contexto é extensão vazia para a operação matemática.",
        "- **Q88:** a figura nomeia explicitamente o fuso e o anel contrátil, reduzindo a discriminação dos distratores.",
        "- **Q59:** o espelho de mesma posição é a Q14 do segundo dia de 2025, anulada; por isso não há diferença numérica para essa posição.",
        "",
        "## Itens",
        "",
        "| Item | Área | Gab. | Dims. | Nota | Acerto (intervalo) | Faixa | Espelho | Δ | Ruídos principais |",
        "|---|---|---:|---:|---:|---:|---|---:|---:|---|",
    ]
    for item in itens:
        dims = "/".join(str(item["dimensoes"][nome]) for nome in DIMENSOES)
        intervalo = item["intervalo_acerto"]
        intervalo_texto = f"{pct(intervalo[0])}–{pct(intervalo[1])}"
        espelho_nota = "—" if item["espelho_nota"] is None else str(item["espelho_nota"])
        diferenca = "—" if item["diferenca_espelho"] is None else f"{item['diferenca_espelho']:+d}"
        ruido = "; ".join(item["ruidos"]).replace("|", "\\|")
        linhas.append(
            f"| {item['item_id']} | {item['area']} | {item['gabarito_resolvido']} | {dims} | "
            f"{item['nota_editorial']} | {pct(item['acerto_previsto'])} ({intervalo_texto}) | "
            f"{faixa(item['faixa'])} | {espelho_nota} | {diferenca} | {ruido} |"
        )
    linhas += [
        "",
        "Ordem das dimensões: domínio de conteúdo / operação cognitiva / etapas dependentes / informação e representação / discriminação dos distratores.",
        "",
        "## Limites",
        "",
        "Os percentuais não são desempenho observado. A curva permanece heurística, com confiança baixa e intervalos conservadores. Não foi aplicado ajuste por resultado agregado porque este lote ainda não teve aplicação e não representa a prova completa.",
        "",
        "## Fontes de verificação",
        "",
        "- Espelho oficial: SSA 1 2025, calibrado na versão `0.1.0-proxy-ssa`.",
        "- [FUNAI — huka-huka e Kuarup](https://www.gov.br/funai/pt-br/assuntos/noticias/2022-02/huka-huka-a-luta-corporal-do-xingu-contribui-para-manter-viva-a-cultura-indigena-no-mato-grosso).",
        "- [Fundação Joaquim Nabuco — Teatro do Estudante de Pernambuco](https://pesquisaescolar.fundaj.gov.br/pt-br/artigo/teatro-do-estudante-de-pernambuco/).",
        "",
    ]
    return "\n".join(linhas)


def gravar_csv(caminho: Path, resultado: dict[str, Any]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    campos = [
        "item_id", "posicao", "dia", "posicao_no_dia", "area",
        "gabarito_declarado", "gabarito_resolvido", "status_gabarito",
        *DIMENSOES, "nota_editorial", "acerto_previsto", "intervalo_min",
        "intervalo_max", "faixa", "confianca", "espelho_id", "espelho_nota",
        "diferenca_espelho", "alinhamento_espelho", "ruidos", "justificativa",
    ]
    with caminho.open("w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for item in resultado["itens"]:
            escritor.writerow(
                {
                    **{campo: item.get(campo) for campo in campos},
                    **item["dimensoes"],
                    "intervalo_min": item["intervalo_acerto"][0],
                    "intervalo_max": item["intervalo_acerto"][1],
                    "ruidos": "; ".join(item["ruidos"]),
                    "justificativa": item["dificuldade_legitima"]["evidencia"],
                }
            )


def validar(resultado: dict[str, Any]) -> None:
    assert len(resultado["itens"]) == 22
    assert all(item["validade"] == "valido" for item in resultado["itens"])
    assert all(item["confianca"] == "baixa" for item in resultado["itens"])
    assert all(len(item["comparadores"]) == 3 for item in resultado["itens"])
    assert {
        item["item_id"]: item["gabarito_resolvido"]
        for item in resultado["itens"]
        if item["status_gabarito"] == "resolvido_pela_calibracao"
    } == {"SIM1-Q49": "D", "SIM1-Q55": "B"}
    assert all(item["status_gabarito"] != "divergente" for item in resultado["itens"])
    q59 = next(item for item in resultado["itens"] if item["item_id"] == "SIM1-Q59")
    assert q59["espelho_nota"] is None
    assert q59["diferenca_espelho"] is None


def main() -> int:
    if not DOCX.exists() or not GABARITO.exists():
        raise FileNotFoundError("DOCX ou gabarito não encontrado")
    gabarito = ler_json(GABARITO)
    if {int(chave) for chave in gabarito} != set(ITENS):
        raise ValueError("As posições do DOCX/gabarito não correspondem aos julgamentos")
    espelho = carregar_espelho()
    entrada, metadados = montar_entrada(gabarito, espelho)
    modelo = ler_json(MODELO)
    resultado = enriquecer(calibrar_prova(entrada, modelo), metadados)
    validar(resultado)

    gravar_json(PROCESSADO / "entrada_calibracao.json", entrada)
    gravar_json(RELATORIOS / "resultado_completo.json", resultado)
    gravar_json(
        RELATORIOS / "gabarito_reconciliado.json",
        {
            str(posicao): dados["gabarito_resolvido"]
            for posicao, dados in metadados.items()
        },
    )
    gravar_csv(RELATORIOS / "itens.csv", resultado)
    (RELATORIOS / "relatorio.md").parent.mkdir(parents=True, exist_ok=True)
    (RELATORIOS / "relatorio.md").write_text(
        gerar_relatorio(resultado), encoding="utf-8"
    )
    print(
        f"Lote calibrado: {len(resultado['itens'])} itens; "
        f"média {resultado['perfil_geral']['media_nota_editorial']:.2f}/10; "
        f"acerto previsto {resultado['perfil_geral']['media_acerto_previsto']:.1%}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
