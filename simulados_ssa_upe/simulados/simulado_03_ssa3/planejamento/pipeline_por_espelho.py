#!/usr/bin/env python3
"""Gera e audita o planejamento SSA a partir dos espelhos indicados.

Perfil calibrado nesta primeira versão: SSA3, V1=2025 e V2=2026.
Uso normal:
    python pipeline_por_espelho.py --espelho SSA3:2025 --espelho SSA3:2026

O comando valida os PDFs oficiais e usa os espelhos para matéria, posição,
estrutura e métricas. O conteúdo vem do plano editorial próprio, não do tema
das questões oficiais. Depois, regenera o Apps Script, sincroniza o arquivo
combinado e bloqueia a saída se alguma regra consolidada deixar de ser satisfeita.
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

import montar_conteudo_ssa3


HERE = Path(__file__).resolve().parent
SSA_ROOT = HERE.parents[2]
TEMPLATES = SSA_ROOT / "templates" / "google_sheets"
CSV_PATH = HERE / "conteudo_planejado_ssa3.csv"
COMBINADO = HERE / "_run_combinado_ssa3.gs"
RELATORIO = HERE / "auditoria_pipeline_ssa3.json"

ESPELHOS_CALIBRADOS = ("SSA3:2025", "SSA3:2026")
BLOCOS = (
    ("SSA3V1-Q18I", "SSA3V1-Q19I", "SSA3V1-Q20I"),
    ("SSA3V1-Q21I", "SSA3V1-Q22I"),
    ("SSA3V2-Q18I", "SSA3V2-Q19I", "SSA3V2-Q20I"),
    ("SSA3V2-Q21I", "SSA3V2-Q22I"),
)
IMAGENS_TRES_OU_MAIS = {
    "SSA3V1-Q21I": 6,
    "SSA3V1-Q60": 6,
    "SSA3V2-Q05": 5,
    "SSA3V2-Q69": 5,
}

# Limites por prova para os picos que a leitura longitudinal do raio-x mostrou
# serem conjunturais ou excessivos. São deliberadamente permissivos: reduzem a
# concentração sem apagar a fisionomia dos espelhos recentes.
LIMITES_CONCENTRACAO = {
    ("Matemática", "Relações métricas e trigonométricas no triângulo retângulo"): 4,
    ("Matemática", "Triângulos: congruência e semelhança de triângulos"): 3,
    ("Sociologia", "Identidade e reconhecimento dos grupos populacionais"): 3,
    ("Sociologia", "Relações sociais e mundo do trabalho no sistema neoliberal"): 3,
    ("Geografia", "Aspectos socioambientais e relações de sustentabilidade"): 3,
    ("Física", "Energia potencial elétrica e potencial elétrico"): 1,
}


def executar(script: str) -> None:
    subprocess.run([sys.executable, str(HERE / script)], check=True, cwd=SSA_ROOT)


def validar_espelhos(espelhos: list[str]) -> None:
    recebidos = tuple(espelhos)
    if recebidos != ESPELHOS_CALIBRADOS:
        esperado = " --espelho ".join(ESPELHOS_CALIBRADOS)
        raise SystemExit(
            "Perfil ainda não calibrado para estes espelhos. "
            f"Use --espelho {esperado}; um novo par exige somente um novo perfil."
        )
    for token in recebidos:
        fase, ano = token.split(":", 1)
        pasta = SSA_ROOT / "corpus" / "provas_oficiais" / fase / ano
        faltantes = [pasta / f"{fase}_{ano}_Prova_Dia{dia}.pdf" for dia in (1, 2)]
        faltantes = [p for p in faltantes if not p.is_file()]
        if faltantes:
            raise FileNotFoundError("Espelho incompleto: " + ", ".join(map(str, faltantes)))


def sincronizar_combinado() -> None:
    combinado = COMBINADO.read_text(encoding="utf-8").replace("\r\n", "\n")
    etapa_04 = (TEMPLATES / "04_preencher_conteudo_ssa3.gs").read_text(encoding="utf-8").strip()
    etapa_05 = (TEMPLATES / "05_finalizar_ssa3.gs").read_text(encoding="utf-8").strip()

    inicio_04 = combinado.index("/**\n * ETAPA E-H")
    fim_04 = combinado.index("/**\n * ETAPA J", inicio_04)
    combinado = combinado[:inicio_04] + etapa_04 + "\n\n" + combinado[fim_04:]

    marcador_05 = "// ===================== Etapa D1"
    inicio_05 = combinado.index(marcador_05)
    combinado = combinado[:inicio_05] + etapa_05 + "\n"
    COMBINADO.write_text(combinado, encoding="utf-8", newline="\n")


def numero(valor: str) -> float | None:
    if not str(valor).strip():
        return None
    try:
        return float(valor)
    except ValueError:
        return None


def auditar() -> dict[str, object]:
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        linhas = list(csv.DictReader(handle))
    por_id = {linha["id"]: linha for linha in linhas}
    erros: list[str] = []

    objetivas = [x for x in linhas if not x["id"].endswith("-RED")]
    redacoes = [x for x in linhas if x["id"].endswith("-RED")]
    sugestoes = [x for x in objetivas if x["sugestao"].strip()]
    frequencias = collections.Counter((x["materia"], x["conteudo"]) for x in objetivas)
    itens_repetidos = [x for x in objetivas if frequencias[(x["materia"], x["conteudo"])] > 1]
    itens_baixa_frequencia = sum(
        1 for x in objetivas if frequencias[(x["materia"], x["conteudo"])] <= 2
    )

    # Regra de autoridade: o espelho fixa a matéria-base, jamais o conteúdo.
    # Só as quatro exceções editoriais explícitas podem trocar a disciplina.
    raiox = montar_conteudo_ssa3.carregar_raiox()
    materias_divergentes = []
    excecoes_materia = []
    for linha in objetivas:
        ano = "2025" if linha["id"].startswith("SSA3V1-") else "2026"
        numero_item = int(float(linha["item_espelho"]))
        lingua = re.search(r"-Q(?:18|19|20|21|22|23)[IE]$", linha["id"])
        materia_espelho = "Língua estrangeira" if lingua else raiox[(ano, numero_item)]
        esperada = montar_conteudo_ssa3.MATERIA_EDITORIAL_POR_ID.get(
            linha["id"], materia_espelho
        )
        if esperada != materia_espelho:
            excecoes_materia.append(
                f"{linha['id']}: {materia_espelho} -> {esperada}"
            )
        if linha["materia"] != esperada:
            materias_divergentes.append(
                f"{linha['id']}: {linha['materia']} != {esperada}"
            )
    if materias_divergentes:
        erros.append("Matéria divergente do espelho: " + "; ".join(materias_divergentes))

    concentracoes_por_prova = {}
    for versao in ("SSA3V1-", "SSA3V2-"):
        contagem = collections.Counter(
            (x["materia"], x["conteudo"])
            for x in objetivas
            if x["id"].startswith(versao)
        )
        concentracoes_por_prova[versao.rstrip("-")] = {
            f"{materia} / {conteudo}": contagem[(materia, conteudo)]
            for materia, conteudo in LIMITES_CONCENTRACAO
        }
        excessos = [
            f"{materia} / {conteudo}: {contagem[(materia, conteudo)]}>{limite}"
            for (materia, conteudo), limite in LIMITES_CONCENTRACAO.items()
            if contagem[(materia, conteudo)] > limite
        ]
        if excessos:
            erros.append(
                f"Concentração excessiva em {versao.rstrip('-')}: " + "; ".join(excessos)
            )

    if len(linhas) != 204 or len(objetivas) != 202 or len(redacoes) != 2:
        erros.append("A estrutura deve ter 204 linhas: 202 objetivas e 2 redações.")
    medias_faltantes = [x["id"] for x in objetivas if numero(x["media_alt"]) is None]
    if medias_faltantes:
        erros.append("Média por alternativa ausente: " + ", ".join(medias_faltantes))
    if any(numero(x["media_alt"]) is not None for x in redacoes):
        erros.append("Redação não deve ter média de palavras por alternativa.")
    if any(not x["conteudo"].strip() for x in objetivas):
        erros.append("Há item objetivo sem conteúdo planejado.")
    if len(frequencias) < 70:
        erros.append(f"Cobertura estreita do manual: apenas {len(frequencias)} tópicos distintos.")
    if itens_baixa_frequencia / max(1, len(objetivas)) < 0.30:
        erros.append("A matriz ficou concentrada demais nos tópicos recorrentes do raio-x.")

    densidade = len(sugestoes) / max(1, len(objetivas))
    grupos_criador: dict[tuple[tuple[str, str], str], list[dict[str, str]]] = collections.defaultdict(list)
    for indice, linha in enumerate(linhas):
        chave = (linha["materia"], linha["conteudo"])
        if frequencias[chave] > 1:
            grupos_criador[(chave, montar_conteudo_ssa3.criador_planejado(indice))].append(linha)
    por_conteudo: dict[tuple[str, str], dict[str, list[dict[str, str]]]] = collections.defaultdict(dict)
    for (chave, criador), grupo in grupos_criador.items():
        por_conteudo[chave][criador] = grupo
    grupos_insuficientes = []
    for chave, criadores in por_conteudo.items():
        marcados = sum(any(x["sugestao"].strip() for x in grupo) for grupo in criadores.values())
        if marcados < max(0, len(criadores) - 1):
            grupos_insuficientes.append(f"{chave[0]} / {chave[1]}")
    if grupos_insuficientes:
        erros.append("Diferenciação insuficiente entre elaboradores: " + "; ".join(grupos_insuficientes))
    if not 0.15 <= densidade <= 0.45:
        erros.append(f"Densidade de sugestões fora da faixa conservadora: {densidade:.1%}.")
    genericas = [x["id"] for x in sugestoes if re.search(r"ambientar em|contextualizar em pernambuco", x["sugestao"], re.I)]
    if genericas:
        erros.append("Sugestão regional genérica: " + ", ".join(genericas))

    for bloco in BLOCOS:
        primeira = por_id.get(bloco[0], {}).get("sugestao", "")
        esperado = f"Bloco de {len(bloco)}:"
        if not primeira.startswith(esperado):
            erros.append(f"Nota estrutural ausente no início de {bloco[0]}.")
        for item in bloco[1:]:
            if por_id.get(item, {}).get("sugestao", "").startswith("Bloco de"):
                erros.append(f"Nota de bloco repetida em {item}.")

    imagens_detectadas = {
        x["id"]: int(float(x["imagem"]))
        for x in objetivas
        if numero(x["imagem"]) is not None and numero(x["imagem"]) >= 3
    }
    if imagens_detectadas != IMAGENS_TRES_OU_MAIS:
        erros.append(f"Itens com 3+ imagens divergiram: {imagens_detectadas}")

    revisao = (TEMPLATES / "03_arrumar_pessoas_e_revisao_ssa3.gs").read_text(encoding="utf-8")
    if "var vagasRevisores = 10;" not in revisao:
        erros.append("O bloco de pagamentos deve reservar 10 vagas de revisão.")

    relatorio = {
        "perfil": "SSA3:2025 + SSA3:2026",
        "regra_de_autoridade": "espelho dita matéria-base; quatro exceções editoriais equilibram História/Sociologia; raio-x e matriz regulam conteúdo",
        "excecoes_editoriais_de_materia": excecoes_materia,
        "materias_divergentes_da_regra_editorial": materias_divergentes,
        "limites_de_concentracao_por_prova": {
            f"{materia} / {conteudo}": limite
            for (materia, conteudo), limite in LIMITES_CONCENTRACAO.items()
        },
        "concentracoes_monitoradas": concentracoes_por_prova,
        "linhas": len(linhas),
        "itens_objetivos": len(objetivas),
        "medias_preenchidas": len(objetivas) - len(medias_faltantes),
        "sugestoes": len(sugestoes),
        "densidade_sugestoes": round(densidade, 4),
        "itens_de_conteudo_repetido": len(itens_repetidos),
        "grupos_conteudo_elaborador": len(grupos_criador),
        "conteudos_com_diferenciacao_suficiente": len(por_conteudo) - len(grupos_insuficientes),
        "topicos_distintos_do_manual": len(frequencias),
        "itens_em_topicos_que_aparecem_1_ou_2_vezes": itens_baixa_frequencia,
        "proporcao_baixa_frequencia": round(itens_baixa_frequencia / max(1, len(objetivas)), 4),
        "blocos": [list(x) for x in BLOCOS],
        "itens_com_3_ou_mais_imagens": imagens_detectadas,
        "vagas_revisores": 10,
        "status": "aprovado" if not erros else "reprovado",
        "erros": erros,
    }
    RELATORIO.write_text(json.dumps(relatorio, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if erros:
        raise SystemExit("Pipeline reprovado:\n- " + "\n- ".join(erros))
    return relatorio


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera planejamento SSA pelo par de espelhos.")
    parser.add_argument("--espelho", action="append", required=True, help="Fase:ano, na ordem V1 e V2.")
    parser.add_argument("--sem-remedir", action="store_true", help="Reusa a medição já existente.")
    parser.add_argument("--auditar-apenas", action="store_true")
    args = parser.parse_args()

    validar_espelhos(args.espelho)
    if not args.auditar_apenas:
        if not args.sem_remedir:
            executar("medir_recursos_ssa3.py")
        executar("montar_conteudo_ssa3.py")
        executar("gerar_04_gs.py")
        sincronizar_combinado()
    relatorio = auditar()
    print(json.dumps(relatorio, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
