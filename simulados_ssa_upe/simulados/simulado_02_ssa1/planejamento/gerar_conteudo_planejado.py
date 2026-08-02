# -*- coding: utf-8 -*-
"""
Gera as colunas "Matéria" e "Conteúdo planejado" das três provas que faltam
na planilha mestra:

  SSA1!E96:F189   -> SIM2 (SSA 1, espelho Processo 2026)
  SSA2!E2:F97     -> SSA2V1 (SSA 2, espelho Processo 2025)
  SSA2!E98:F193   -> SSA2V2 (SSA 2, espelho Processo 2026)

Também restaura a Matéria original do SIM1 (SSA1!E2:E95) a partir do
planilha_mestra_sim1.json.

Regras:
  - Matéria = a disciplina real (nome curto), lida do nome do print do espelho.
  - Conteúdo planejado = conteúdo do MANUAL DO CANDIDATO (nomenclatura do manual),
    escolhido por frequência dos últimos 5 processos no raio-x (2022-2026),
    via método das maiores sobras (Hamilton).
  - Variância: em matérias com 6+ itens, garante ao menos um conteúdo que NÃO
    caiu no processo-espelho, para a prova não ser um decalque do ano anterior.

Saídas: conteudo_planejado_<bloco>.csv e RACIONAL_CONTEUDO_PLANEJADO.md
"""
import csv
import io
import json
import os
import re
from collections import Counter, defaultdict

from catalogo_manual import CATALOGOS, RATEIOS

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
AQUI = os.path.dirname(os.path.abspath(__file__))
# Snapshots das fontes (planilha viva exportada + raio-x), para o script ser
# reprodutível sem depender de arquivos temporários espalhados pelo repositório.
FONTES = os.path.join(AQUI, "fontes")

ANOS_JANELA = (2022, 2026)

TOKEN_PARA_MATERIA = {
    "portugues": "Português",
    "arte": "Arte",
    "educacao_fisica": "Educação Física",
    "geografia": "Geografia",
    "historia": "História",
    "sociologia": "Sociologia",
    "filosofia": "Filosofia",
    "matematica": "Matemática",
    "biologia": "Biologia",
    "fisica": "Física",
    "quimica": "Química",
}

RAIOX_PARA_MATERIA = {
    "Gramática": "Português",
    "Literatura": "Português",
    "Artes Visuais": "Arte",
    "Artes Cênicas": "Arte",
    "Artes Musicais": "Arte",
}

# Desconto aplicado ao peso de um conteúdo que caiu no próprio processo-espelho.
# É o que dá a "variância" pedida: a prova continua sendo a média dos 5 anos, mas
# não repete o ano anterior item a item, e as duas versões do SSA 2 divergem.
PENALIDADE_ANO_ESPELHO = 0.25

BLOCOS = [
    # nome, aba, linha_inicial, linha_final, fase do raio-x, ano do processo-espelho
    ("SIM2", "SSA1", 96, 189, "SSA 1", 2026),
    ("SSA2V1", "SSA2", 2, 97, "SSA 2", 2025),
    ("SSA2V2", "SSA2", 98, 193, "SSA 2", 2026),
]


def token_do_print(nome):
    m = re.match(r"^(\d+)_(.+?)_(ssa\d)_(\d{4})\.png$", nome.strip())
    return m.group(2) if m else None


def ler_bloco(aba, ini, fim):
    caminho = os.path.join(FONTES, "planilha_%s.csv" % aba)
    linhas = list(csv.reader(io.open(caminho, encoding="utf-8")))
    return linhas[ini - 1:fim]


def frequencias(fase):
    """Frequência por (materia_planilha, rotulo_raiox) na janela, e anos vistos."""
    caminho = os.path.join(FONTES, "raiox_5anos.csv")
    contagem = defaultdict(Counter)
    anos = defaultdict(set)
    for r in csv.DictReader(io.open(caminho, encoding="utf-8")):
        if r["nome_processo_seletivo"] != fase:
            continue
        ano = int(float(r["ano"]))
        if not (ANOS_JANELA[0] <= ano <= ANOS_JANELA[1]):
            continue
        mat = RAIOX_PARA_MATERIA.get(r["materia"], r["materia"])
        contagem[mat][r["conteudo"]] += 1
        anos[(mat, r["conteudo"])].add(ano)
    return contagem, anos


def pesos_do_catalogo(fase, materia, contagem, anos):
    """Devolve lista de (nome_manual, ref, peso, anos_do_conteudo)."""
    catalogo = CATALOGOS[fase][materia]
    peso = {nome: float(extra) for nome, ref, rotulos, extra in catalogo}
    anos_do = {nome: set() for nome, ref, rotulos, extra in catalogo}
    ref_de = {nome: ref for nome, ref, rotulos, extra in catalogo}

    for nome, ref, rotulos, extra in catalogo:
        for rot in rotulos:
            n = contagem[materia].get(rot, 0)
            peso[nome] += n
            if n:
                anos_do[nome] |= anos[(materia, rot)]

    # rateios de rótulos campeões distribuídos entre vários conteúdos do manual
    for (f, rot), destino in RATEIOS.items():
        if f != fase:
            continue
        n = contagem[materia].get(rot, 0)
        if not n:
            continue
        total = float(sum(destino.values()))
        for nome, w in destino.items():
            if nome in peso:
                peso[nome] += n * w / total
                anos_do[nome] |= anos[(materia, rot)]

    return [(nome, ref_de[nome], peso[nome], anos_do[nome])
            for nome, ref, rotulos, extra in catalogo if peso[nome] > 0]


def hamilton(itens, vagas):
    """itens: [(nome, peso)] -> {nome: n}. Maiores sobras."""
    total = sum(p for _, p in itens)
    if total <= 0 or vagas <= 0:
        return {}
    exatos = [(nome, vagas * p / total) for nome, p in itens]
    aloc = {nome: int(v) for nome, v in exatos}
    resto = vagas - sum(aloc.values())
    sobras = sorted(exatos, key=lambda x: (-(x[1] - int(x[1])), -dict(itens)[x[0]]))
    for nome, _ in sobras[:resto]:
        aloc[nome] += 1
    return aloc


def jitter(bloco, nome):
    """Ruído determinístico de ±3%: só desempata quase-empates, não distorce a
    proporção. É o que impede duas edições de saírem idênticas quando a
    frequência histórica dos conteúdos é a mesma."""
    h = 0
    for ch in bloco + "|" + nome:
        h = (h * 131 + ord(ch)) % 1000003
    return 1.0 + ((h % 61) - 30) / 1000.0


def alocar(fase, materia, vagas, ano_espelho, contagem, anos, bloco):
    dados = pesos_do_catalogo(fase, materia, contagem, anos)
    # desconto para o que já caiu no processo-espelho (variância entre edições)
    dados = [(n, r, (p * (1 - PENALIDADE_ANO_ESPELHO) if ano_espelho in a else p)
              * jitter(bloco, n), a)
             for n, r, p, a in dados]
    dados.sort(key=lambda x: -x[2])
    aloc = hamilton([(n, p) for n, r, p, a in dados], vagas)
    aloc = {k: v for k, v in aloc.items() if v > 0}

    nota_variancia = None
    if vagas >= 6:
        anos_por_nome = {n: a for n, r, p, a in dados}
        ausentes = [n for n in aloc if ano_espelho not in anos_por_nome.get(n, set())]
        if not ausentes:
            candidatos = [(n, p) for n, r, p, a in dados
                          if n not in aloc and ano_espelho not in a]
            if candidatos:
                entra = max(candidatos, key=lambda x: x[1])[0]
                sai = max(aloc.items(), key=lambda x: x[1])[0]
                aloc[sai] -= 1
                if aloc[sai] == 0:
                    del aloc[sai]
                aloc[entra] = 1
                nota_variancia = "%s cedeu 1 vaga para %s (conteúdo que não caiu em %d)" % (
                    sai, entra, ano_espelho)

    ordem = [n for n, r, p, a in dados if n in aloc]
    return aloc, ordem, {n: r for n, r, p, a in dados}, nota_variancia


def espalhar(ordem, aloc, n_posicoes):
    """Distribui as repetições ao longo das posições, sem enfileirar iguais."""
    fila = []
    restante = dict(aloc)
    while len(fila) < n_posicoes:
        for nome in ordem:
            if restante.get(nome, 0) > 0:
                fila.append(nome)
                restante[nome] -= 1
                if len(fila) == n_posicoes:
                    break
    return fila


def main():
    relatorio = []
    resumo_paste = {}

    for nome_bloco, aba, ini, fim, fase, ano_espelho in BLOCOS:
        linhas = ler_bloco(aba, ini, fim)
        contagem, anos = frequencias(fase)

        # matéria por linha (com desdobramento de Língua Estrangeira)
        materias = []
        vistos_le = set()
        for r in linhas:
            item = int(float(r[2]))
            tok = token_do_print(r[3])
            if tok == "lingua_estrangeira":
                if item in vistos_le:
                    materias.append("Espanhol")
                else:
                    vistos_le.add(item)
                    materias.append("Inglês")
            else:
                materias.append(TOKEN_PARA_MATERIA[tok])

        # posições por matéria (itens oficiais; LE duplicada conta 1x por trilha)
        posicoes = defaultdict(list)
        for i, m in enumerate(materias):
            posicoes[m].append(i)

        conteudos = [None] * len(materias)
        relatorio.append("\n## %s — %s (espelho: Processo %d) — linhas %d a %d\n"
                         % (nome_bloco, aba, ano_espelho, ini, fim))

        for mat in sorted(posicoes, key=lambda m: -len(posicoes[m])):
            pos = posicoes[mat]
            aloc, ordem, refs, nota = alocar(fase, mat, len(pos), ano_espelho,
                                             contagem, anos, nome_bloco)
            fila = espalhar(ordem, aloc, len(pos))
            for p, c in zip(pos, fila):
                conteudos[p] = c
            relatorio.append("### %s — %d itens" % (mat, len(pos)))
            for n in ordem:
                relatorio.append("  %dx  %s  _(manual %s)_" % (aloc[n], n, refs[n]))
            if nota:
                relatorio.append("  > variância: %s" % nota)
            relatorio.append("")

        saida = os.path.join(AQUI, "conteudo_planejado_%s.csv" % nome_bloco)
        with io.open(saida, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["linha", "id", "item_espelho", "print", "materia", "conteudo_planejado"])
            for i, r in enumerate(linhas):
                w.writerow([ini + i, r[0], int(float(r[2])), r[3], materias[i], conteudos[i]])
        resumo_paste[nome_bloco] = (aba, ini, fim, list(zip(materias, conteudos)))
        print(nome_bloco, len(linhas), "linhas ->", os.path.basename(saida))

    # Matéria original do SIM1 (restauração)
    sim1 = json.load(io.open(os.path.join(RAIZ, "simulados", "simulado_01_ssa1",
                                          "planilha_mestra_sim1.json"), encoding="utf-8"))
    mat_sim1 = [r[4] for r in sim1]
    with io.open(os.path.join(AQUI, "materia_SIM1_restauracao.csv"), "w",
                 encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["linha", "id", "materia"])
        for i, r in enumerate(sim1):
            w.writerow([2 + i, r[0], r[4]])
    print("SIM1", len(mat_sim1), "linhas -> materia_SIM1_restauracao.csv")

    json.dump({k: {"aba": v[0], "ini": v[1], "fim": v[2],
                   "valores": [[a, b] for a, b in v[3]]}
               for k, v in resumo_paste.items()},
              io.open(os.path.join(AQUI, "payload_planilha.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump(mat_sim1, io.open(os.path.join(AQUI, "payload_sim1_materia.json"), "w",
                                encoding="utf-8"), ensure_ascii=False, indent=1)

    io.open(os.path.join(AQUI, "RACIONAL_CONTEUDO_PLANEJADO.md"), "w",
            encoding="utf-8").write(
        "# Conteúdo planejado — calibrado pelo raio-x, nomeado pelo manual\n"
        "\nJanela do raio-x: processos %d a %d. Método: maiores sobras (Hamilton) sobre a\n"
        "frequência de cada conteúdo do manual, com uma vaga reservada à variância nas\n"
        "matérias de 6+ itens.\n" % ANOS_JANELA + "\n".join(relatorio))
    print("racional -> RACIONAL_CONTEUDO_PLANEJADO.md")


if __name__ == "__main__":
    main()
