# -*- coding: utf-8 -*-
"""Monta a recalibração da aba SSA3: valida o plano, gera o CSV de auditoria,
o .gs que escreve na planilha e o relatório de cobertura.

Uso:
    python simulados/simulado_03_ssa3/planejamento/montar_recalibracao_ssa3.py

Saídas (relativas à raiz de simulados_ssa_upe):
    simulados/simulado_03_ssa3/planejamento/recalibracao_ssa3.csv
    templates/google_sheets/06_recalibrar_conteudo_ssa3.gs
    reports/RECALIBRACAO_SSA3_<data>.md

Nada é escrito na planilha por este script — ele só produz o .gs para o
coordenador rodar (o caminho confiável, ver docs/DECISOES.md).
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(AQUI))

from catalogo_topicos_manual_ssa3 import (  # noqa: E402
    BIOLOGIA, ESPANHOL, FISICA, HUMANAS, INGLES, MATEMATICA, PORTUGUES,
    QUIMICA, TOPICOS, TOTAIS_POR_BLOCO, referencia, texto,
)

# Por que o tópico não entrou. Só os casos em que a resposta não é "faltou
# vaga" pura — ou em que o tópico TEM presença no raio-x e merece uma segunda
# olhada antes de ficar de fora de vez.
MOTIVO_FORA = {
    # Português: sobrava vaga (31 para 26 tópicos), mas 10 foram gastas
    # repetindo os campeões 5.5, 5.4, 1.6, 5.3, 6.1 e 6.6.
    "P1.2": "decisão: vaga gasta em repetir 5.5/5.4; assunto quase nunca cai sozinho",
    "P1.3": "decisão: vaga gasta em repetir 5.5/5.4; cabe trocar pelo 1.1 do V1",
    "P1.5": "decisão: exige dois textos jornalísticos; o V2 já tem 1.4 e 1.7",
    "P2.2": "decisão: campo da vida pessoal já entra pelo 2.1 no V2",
    "P3.2": "decisão: tópico frasal e progressão já são cobrados pelo 6.1 e pelo 6.4",
    # Espanhol: 12 vagas para 13 tópicos.
    "LE8.12": "sem vaga: 12 itens para 13 tópicos; o 8.11 cobre o lado cultural",
    # Química: sobrava 1 vaga (20 para 19), gasta em repetir eletroquímica.
    "QUI10.1": "decisão: é tópico introdutório; 10.2 e 10.3 já o pressupõem",
    "QUI10.7": "decisão: impacto ambiental orgânico já entra por 9.3, 10.8 e 10.9",
    "QUI11.6": "decisão: vaga gasta em repetir pilhas (20 ocorrências no raio-x)",
    # Biologia: 17 vagas para 31 tópicos — os que têm presença real no raio-x.
    "BIO2.5": "sem vaga, mas CAI: 'Material genético' aparece 4x no raio-x",
    "BIO3.1": "sem vaga: 'Teorias evolutivas' aparece 1x; 3.2 e 3.6 cobrem evolução",
    "BIO4.3": "sem vaga: dinâmica de populações não aparece isolada no raio-x",
    "BIO4.8": "sem vaga, mas CAI junto de 4.11 (desequilíbrios ambientais, 12x)",
    # Física: 16 vagas para 35 tópicos — os que têm presença real no raio-x.
    "FIS5.1": "sem vaga, mas CAI: 'Fenômenos ondulatórios' aparece 8x; 5.2 e 5.4 o cobrem",
    "FIS6.6": "entra no V2; nenhuma vaga sobrou para repetir no V1",
    "FIS6.8": "sem vaga, mas CAI: Lei de Ohm entra em 'Corrente/Resistência/Potência' (8x)",
    "FIS6.11": "sem vaga, mas CAI: circuitos entram em 'Corrente/Resistência/Potência' (8x)",
    "FIS7.9": "sem vaga: hipótese de Planck aparece via corpo negro (1x)",
    "FIS8.5": "sem vaga: Astronomia ficou com 8.1 e 8.3, que caem mais",
}
from plano_recalibracao_ssa3 import (  # noqa: E402
    AUTORAL, BLOCOS_TEXTO, PERNAMBUCO, PLANO,
)

# Lint anti-metalinguagem: a leve sugestão é para o criador do item, não para
# quem lê o plano. Nada de falar do raio-x, do outro item ou da planilha.
# A frase "Mesmo texto do item N" / "serve aos itens N e M" é a única referência
# cruzada permitida — sem ela o criador não sabe reaproveitar o texto do bloco.
METALINGUAGEM = [
    r"\brepete o t[óo]pico\b",
    r"\bpar do item\b",
    r"\braio-?x\b",
    r"\bcampe[ãa]o\b",
    r"\brecorte deste\b",
    r"\bcheque\b",
    r"\bavise o criador\b",
    r"\bno V1\b", r"\bno V2\b", r"\bdo V1\b", r"\bdo V2\b",
    r"\bocorr[êe]ncias\)",
    r"\blinha estrutural\b",
    r"\bespelho\b",
    r"\bbloco de texto\b",
    r"\bnão repetir\b", r"\bnão deixe\b", r"\bnão sobrepor\b",
]
MAX_FRASES_SUGESTAO = 2

ESPELHO_CSV = AQUI / "conteudo_planejado_ssa3.csv"
SAIDA_CSV = AQUI / "recalibracao_ssa3.csv"
SAIDA_GS = RAIZ / "templates/google_sheets/06_recalibrar_conteudo_ssa3.gs"
SAIDA_MD = RAIZ / "reports" / f"RECALIBRACAO_SSA3_{date.today():%Y-%m-%d}.md"
RAIOX_CSV = RAIZ / "scratch_raiox.csv"

# Qual bloco do manual atende cada matéria do espelho.
BLOCO_DA_MATERIA = {
    "Português": "P",
    "Matemática": "M",
    "Biologia": "BIO",
    "Física": "FIS",
    "Química": "QUI",
    "História": "HUM",
    "Geografia": "HUM",
    "Sociologia": "HUM",
    "Filosofia": "HUM",
    "Artes Visuais": "HUM",
    "Língua estrangeira": ("LI", "LE"),
    "Redação": "RED",
}


def sigla(codigo: str) -> str:
    m = re.match(r"^([A-Z]+)", codigo)
    return m.group(1) if m else ""


def carregar_espelho() -> dict[str, dict]:
    with ESPELHO_CSV.open(encoding="utf-8-sig") as fh:
        return {linha["id"]: linha for linha in csv.DictReader(fh)}


def validar(espelho: dict[str, dict]) -> list[str]:
    erros: list[str] = []
    ids_plano = [i for i, _, _ in PLANO]

    faltando = set(espelho) - set(ids_plano)
    sobrando = set(ids_plano) - set(espelho)
    if faltando:
        erros.append(f"IDs do espelho sem alocação: {sorted(faltando)}")
    if sobrando:
        erros.append(f"IDs alocados que não existem no espelho: {sorted(sobrando)}")
    repetidos = [i for i, n in Counter(ids_plano).items() if n > 1]
    if repetidos:
        erros.append(f"IDs alocados mais de uma vez: {sorted(repetidos)}")

    for item_id, codigo, _ in PLANO:
        if codigo not in TOPICOS:
            erros.append(f"{item_id}: código {codigo!r} não existe no manual")
            continue
        materia = espelho.get(item_id, {}).get("materia", "")
        esperado = BLOCO_DA_MATERIA.get(materia)
        if esperado is None:
            erros.append(f"{item_id}: matéria {materia!r} sem bloco do manual definido")
            continue
        aceitos = esperado if isinstance(esperado, tuple) else (esperado,)
        if sigla(codigo) not in aceitos:
            erros.append(
                f"{item_id}: matéria {materia!r} não casa com o tópico {codigo} "
                f"(esperado bloco {aceitos})"
            )

    # Regra 4 do coordenador: conteúdo repetido exige leve sugestão nas duas pontas.
    por_conteudo = defaultdict(list)
    for item_id, codigo, sug in PLANO:
        por_conteudo[codigo].append((item_id, sug))
    for codigo, ocorrencias in por_conteudo.items():
        if len(ocorrencias) < 2:
            continue
        sem_sugestao = [i for i, s in ocorrencias if not s.strip()]
        if sem_sugestao:
            erros.append(
                f"tópico {codigo} repetido em {len(ocorrencias)} itens, mas sem "
                f"leve sugestão em: {sem_sugestao}"
            )

    # Todo membro de bloco de texto precisa dizer que está num bloco.
    sug_por_id = {i: s for i, _, s in PLANO}
    for bloco in BLOCOS_TEXTO:
        for item_id in bloco:
            if item_id not in sug_por_id:
                erros.append(f"bloco de texto cita ID inexistente: {item_id}")
            elif not sug_por_id[item_id].strip():
                erros.append(f"{item_id}: membro de bloco de texto sem leve sugestão")

    for item_id in sorted(PERNAMBUCO):
        if item_id not in sug_por_id:
            erros.append(f"cota de Pernambuco cita ID inexistente: {item_id}")
        elif not sug_por_id[item_id].strip():
            erros.append(f"{item_id}: cota de Pernambuco sem leve sugestão")

    # Regra do coordenador: sugestão curta e sem metalinguagem.
    for item_id, _, sug in PLANO:
        texto_sug = sug.strip()
        if not texto_sug:
            continue
        for padrao in METALINGUAGEM:
            achado = re.search(padrao, texto_sug, re.IGNORECASE)
            if achado:
                erros.append(
                    f"{item_id}: metalinguagem na leve sugestão "
                    f"({achado.group(0)!r}) — {texto_sug!r}"
                )
        # Mascara sigla pontuada ("G.H.", "R$ 50.") para não contar como frase.
        mascarado = re.sub(r"\b[A-ZÀ-Ú]\.", "•", texto_sug)
        frases = [f for f in re.split(r"(?<=[.!?])\s+", mascarado) if f.strip()]
        if len(frases) > MAX_FRASES_SUGESTAO:
            erros.append(
                f"{item_id}: leve sugestão com {len(frases)} frases "
                f"(máximo {MAX_FRASES_SUGESTAO}) — {texto_sug!r}"
            )

    return erros


def frequencia_raiox() -> Counter:
    """Frequência bruta por (matéria, conteúdo) do raio-x do SSA 3, 2018-2026.
    Usada só no relatório, para mostrar que a prioridade seguiu a régua."""
    equivalencias = {
        "Gramática": "Português", "Literatura": "Português",
        "Obras textuais": "Português", "Inglês": "Língua estrangeira",
        "Espanhol": "Língua estrangeira",
    }
    contagem = Counter()
    if not RAIOX_CSV.exists():
        return contagem
    with RAIOX_CSV.open(encoding="utf-8-sig") as fh:
        for linha in csv.DictReader(fh):
            if linha["nome_processo_seletivo"].strip() != "SSA 3":
                continue
            materia = linha["materia"].strip()
            materia = equivalencias.get(materia, materia)
            contagem[(materia, linha["conteudo"].strip())] += 1
    return contagem


def montar_linhas(espelho: dict[str, dict]) -> list[dict]:
    bloco_de = {}
    for bloco in BLOCOS_TEXTO:
        for item_id in bloco:
            bloco_de[item_id] = bloco

    contagem = Counter(codigo for _, codigo, _ in PLANO)
    linhas = []
    for item_id, codigo, sug in PLANO:
        base = espelho[item_id]
        linhas.append({
            "id": item_id,
            "prova": base["prova_espelho"],
            "item_espelho": base["item_espelho"],
            "materia": base["materia"],
            "codigo_manual": codigo,
            "referencia_manual": referencia(codigo),
            "conteudo_planejado": texto(codigo),
            "leve_sugestao": sug,
            "obra": base["obra"],
            "imagem_espelho": base["imagem"],
            "textos_multiplos_espelho": base["textos_multiplos"],
            "texto_autoral": "TRUE" if item_id in AUTORAL else "FALSE",
            "bloco_texto": "+".join(bloco_de[item_id]) if item_id in bloco_de else "",
            "repeticoes_do_topico": contagem[codigo],
            "pernambuco": "TRUE" if item_id in PERNAMBUCO else "FALSE",
        })
    return linhas


def escrever_csv(linhas: list[dict]) -> None:
    campos = list(linhas[0].keys())
    with SAIDA_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
        escritor = csv.DictWriter(fh, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(linhas)


CABECALHO_GS = '''/**
 * RECALIBRAÇÃO do conteúdo planejado da aba SSA3 — gerado em {data} por
 * simulados/simulado_03_ssa3/planejamento/montar_recalibracao_ssa3.py.
 * NÃO EDITE ESTE ARQUIVO À MÃO: mexa em plano_recalibracao_ssa3.py e rode o
 * gerador de novo.
 *
 * Ponto de entrada: recalibrarConteudoSSA3()
 *
 * O que escreve, casando por ID (nunca por posição de linha):
 *   - Conteúdo planejado  → tópico do ANEXO V do manual do candidato 2027
 *   - LEVE SUGESTÃO do item
 *   - Obra
 *   - Texto autoral?      → TRUE quando texto e/ou imagem são 100% da banca
 *
 * O que NÃO toca: Matéria, Prova-espelho, Item do espelho, Print, Palavras,
 * Média por alternativa, Imagem?, 2 ou + textos, Nº do criador, Criador,
 * Feito, Pronto, R$, Original. Tudo isso é dado do espelho ou trabalho humano.
 *
 * Também desenha a borda dos BLOCOS DE TEXTO (um texto-base servindo a vários
 * itens consecutivos) na coluna da leve sugestão — sem merge(), que quebra a
 * formatação condicional e trava a ordenação.
 *
 * Roda a partir da planilha "Pagamentos das questões": alcança a aba SSA3 na
 * control_ssa_1_e_2 lendo o IMPORTRANGE da aba SSA1. Se você abrir o editor de
 * script já pela control, troque fx6_abaSSA3_ por getSheetByName('SSA3').
 */

var RECAL_DADOS = {dados};

var RECAL_BLOCOS = {blocos};


function recalibrarConteudoSSA3() {{
  var aba = fx6_abaSSA3_();
  var col = fx6_mapa_(aba);

  var cId = col('ID');
  var cConteudo = col('Conteúdo planejado');
  var cSug = col('LEVE SUGESTÃO do item') || col('Leve sugestão pro item');
  var cObra = col('Obra');
  var cAutoral = col('Texto autoral?');
  if (!cId || !cConteudo || !cSug || !cObra) {{
    throw new Error('Cabeçalho faltando na aba SSA3. Encontrados: ' + fx6_cabecalhos_(aba).join(' | '));
  }}
  if (!cAutoral) {{
    throw new Error('Coluna "Texto autoral?" não encontrada — confirme o cabeçalho antes de rodar.');
  }}

  var linhaPorId = fx6_linhaPorId_(aba, cId);
  var escritos = 0;
  var naoAchados = [];

  // Escreve coluna a coluna em bloco (uma chamada por coluna, não por célula).
  var ultima = aba.getLastRow();
  var conteudo = aba.getRange(2, cConteudo, ultima - 1, 1).getValues();
  var sugestao = aba.getRange(2, cSug, ultima - 1, 1).getValues();
  var obra = aba.getRange(2, cObra, ultima - 1, 1).getValues();
  var autoral = aba.getRange(2, cAutoral, ultima - 1, 1).getValues();

  RECAL_DADOS.forEach(function (reg) {{
    var linha = linhaPorId[reg.id];
    if (!linha) {{ naoAchados.push(reg.id); return; }}
    var i = linha - 2;
    conteudo[i][0] = reg.conteudo;
    sugestao[i][0] = reg.sugestao;
    obra[i][0] = reg.obra;
    autoral[i][0] = reg.autoral;
    escritos++;
  }});

  aba.getRange(2, cConteudo, ultima - 1, 1).setValues(conteudo);
  aba.getRange(2, cSug, ultima - 1, 1).setValues(sugestao);
  aba.getRange(2, cObra, ultima - 1, 1).setValues(obra);
  aba.getRange(2, cAutoral, ultima - 1, 1).setValues(autoral);

  aba.getRange(2, cConteudo, ultima - 1, 1).setWrap(true).setVerticalAlignment('middle');
  aba.getRange(2, cSug, ultima - 1, 1).setWrap(true).setVerticalAlignment('top');

  fx6_desenharBlocos_(aba, cConteudo, cSug, linhaPorId);

  SpreadsheetApp.flush();
  var msg = escritos + ' itens recalibrados'
    + (naoAchados.length ? ' | IDs NÃO ENCONTRADOS: ' + naoAchados.join(', ') : ' | nenhum ID perdido');
  Logger.log(msg);
  SpreadsheetApp.getActive().toast(msg, 'SSA 3 — recalibração', 12);
}}


/**
 * Borda em volta de cada grupo que compartilha um único texto-base.
 * Limpa antes as bordas de Conteúdo E de Sugestão: a rodada anterior desenhou
 * com outro layout de colunas (a aba tinha "Palavras s/ alternativas", que foi
 * removida), então sobrou borda no lugar errado.
 */
function fx6_desenharBlocos_(aba, cConteudo, cSug, linhaPorId) {{
  var ultima = aba.getLastRow();
  var largura = Math.abs(cSug - cConteudo) + 1;
  aba.getRange(2, Math.min(cConteudo, cSug), ultima - 1, largura)
     .setBorder(false, false, false, false, false, false);
  RECAL_BLOCOS.forEach(function (bloco) {{
    var linhas = bloco.map(function (id) {{ return linhaPorId[id]; }});
    var consecutivo = linhas.every(function (l, i) {{
      return l && (i === 0 || l === linhas[i - 1] + 1);
    }});
    if (!consecutivo) {{
      Logger.log('Bloco não consecutivo, borda ignorada: ' + bloco.join('+') + ' -> ' + linhas.join('/'));
      return;
    }}
    aba.getRange(linhas[0], cSug, bloco.length, 1)
       .setBorder(true, true, true, true, null, null, '#666666', SpreadsheetApp.BorderStyle.SOLID_MEDIUM);
  }});
}}


/** Confere o que está escrito contra o plano, sem alterar nada. */
function auditarRecalibracaoSSA3() {{
  var aba = fx6_abaSSA3_();
  var col = fx6_mapa_(aba);
  var cId = col('ID');
  var cConteudo = col('Conteúdo planejado');
  var cAutoral = col('Texto autoral?');
  var linhaPorId = fx6_linhaPorId_(aba, cId);
  var divergentes = [], vazios = [];
  RECAL_DADOS.forEach(function (reg) {{
    var linha = linhaPorId[reg.id];
    if (!linha) return;
    var atual = String(aba.getRange(linha, cConteudo).getValue()).trim();
    if (!atual) vazios.push(reg.id);
    else if (atual !== reg.conteudo) divergentes.push(reg.id);
  }});
  Logger.log('Auditoria: ' + RECAL_DADOS.length + ' itens no plano | vazios: '
    + (vazios.join(', ') || 'nenhum') + ' | divergentes: ' + (divergentes.join(', ') || 'nenhum')
    + ' | coluna Texto autoral?: ' + (cAutoral ? 'ok' : 'AUSENTE'));
}}


// ===================== utilitários =====================

function fx6_abaSSA3_() {{
  var atual = SpreadsheetApp.getActive();
  var propria = atual.getSheetByName('SSA3') || atual.getSheetByName('SSA 3');
  // Na "Pagamentos das questões" a aba SSA3 é um espelho: o IMPORTRANGE fica em
  // A1 (não em A2). Escrever nela não faria nada — é preciso ir para a control.
  if (propria && String(propria.getRange(1, 1).getFormula()).indexOf('IMPORTRANGE') < 0) {{
    return propria;  // já estamos na control_ssa_1_e_2
  }}
  var f = atual.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var achado = f.match(/IMPORTRANGE\\("([^"]+)"/);
  if (!achado) throw new Error('Não achei o IMPORTRANGE da aba SSA1 para chegar na control.');
  var alvo = SpreadsheetApp.openById(achado[1]).getSheetByName('SSA3');
  if (!alvo) throw new Error('A control não tem aba "SSA3".');
  return alvo;
}}

function fx6_cabecalhos_(aba) {{
  return aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0];
}}

function fx6_norm_(v) {{
  return String(v || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}}

function fx6_mapa_(aba) {{
  var cab = fx6_cabecalhos_(aba);
  var porNome = {{}};
  cab.forEach(function (h, i) {{ if (String(h).trim()) porNome[fx6_norm_(h)] = i + 1; }});
  return function (nome) {{ return porNome[fx6_norm_(nome)] || 0; }};
}}

function fx6_linhaPorId_(aba, cId) {{
  var ultima = aba.getLastRow();
  var ids = aba.getRange(2, cId, ultima - 1, 1).getValues();
  var out = {{}};
  ids.forEach(function (v, i) {{ if (v[0]) out[String(v[0]).trim()] = i + 2; }});
  return out;
}}
'''


def escrever_gs(linhas: list[dict]) -> None:
    dados = [{
        "id": l["id"],
        "conteudo": l["conteudo_planejado"],
        "sugestao": l["leve_sugestao"],
        "obra": l["obra"],
        "autoral": l["texto_autoral"] == "TRUE",
    } for l in linhas]
    SAIDA_GS.parent.mkdir(parents=True, exist_ok=True)
    SAIDA_GS.write_text(
        CABECALHO_GS.format(
            data=f"{date.today():%Y-%m-%d}",
            dados=json.dumps(dados, ensure_ascii=False, indent=2),
            blocos=json.dumps(BLOCOS_TEXTO, ensure_ascii=False),
        ),
        encoding="utf-8",
    )


def slug_bloco(codigo: str) -> str:
    for nome, sig in (("Português", "P"), ("Inglês", "LI"), ("Espanhol", "LE"),
                      ("Matemática", "M"), ("Biologia", "BIO"), ("Física", "FIS"),
                      ("Química", "QUI"), ("Humanas", "HUM")):
        if sigla(codigo) == sig:
            return nome
    return "Redação"


def escrever_relatorio(linhas: list[dict]) -> None:
    freq = frequencia_raiox()
    usados = defaultdict(set)
    for l in linhas:
        if l["codigo_manual"] == "RED":
            continue
        usados[slug_bloco(l["codigo_manual"])].add(l["codigo_manual"])

    itens = [l for l in linhas if l["codigo_manual"] != "RED"]
    distintos = len({l["codigo_manual"] for l in itens})
    v1 = {l["codigo_manual"] for l in itens if l["id"].startswith("SSA3V1")}
    v2 = {l["codigo_manual"] for l in itens if l["id"].startswith("SSA3V2")}
    sobreposicao = len(v1 & v2) / len(v1 | v2) * 100

    com_sug = sum(1 for l in itens if l["leve_sugestao"].strip())
    pe = [l for l in itens if l["pernambuco"] == "TRUE"]
    autorais = [l for l in itens if l["texto_autoral"] == "TRUE"]

    out = []
    out.append(f"# Recalibração do esqueleto SSA 3 — {date.today():%Y-%m-%d}\n")
    out.append(
        "Todo *Conteúdo planejado* passou a ser um tópico do **ANEXO V do "
        "`SSA3_2027_Manual.pdf`** (programa vigente). A prioridade — quantas vezes "
        "cada tópico aparece — segue a frequência do raio-x do SSA 3 entre 2018 e "
        "2026; o equilíbrio longitudinal vem de cobrir também os tópicos de baixa "
        "frequência que o espelho comporta.\n"
    )

    vagas = Counter(slug_bloco(l["codigo_manual"]) for l in itens)
    out.append("## Cobertura do manual\n")
    out.append(
        "*Teto* = o máximo que o espelho permite: nenhuma matéria tem mais vagas "
        "do que itens. Física, por exemplo, só tem 16 itens nas duas provas para "
        "35 tópicos — 46% já é o teto.\n"
    )
    out.append("| Bloco do manual | Tópicos usados | Tópicos no manual | Vagas no espelho | Cobertura | Teto | % do teto |")
    out.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for nome, total in TOTAIS_POR_BLOCO.items():
        n = len(usados.get(nome, ()))
        v = vagas.get(nome, 0)
        teto = min(v, total)
        out.append(
            f"| {nome} | {n} | {total} | {v} | {n / total * 100:.0f}% | "
            f"{teto / total * 100:.0f}% | {n / teto * 100:.0f}% |"
        )
    total_manual = sum(TOTAIS_POR_BLOCO.values())
    total_usado = sum(len(v) for v in usados.values())
    total_teto = sum(min(vagas.get(nome, 0), tot) for nome, tot in TOTAIS_POR_BLOCO.items())
    out.append(
        f"| **Total** | **{total_usado}** | **{total_manual}** | **{len(itens)}** | "
        f"**{total_usado / total_manual * 100:.0f}%** | **{total_teto / total_manual * 100:.0f}%** | "
        f"**{total_usado / total_teto * 100:.0f}%** |\n"
    )

    out.append(f"- **{distintos} tópicos distintos** nos {len(itens)} itens encomendados.")
    out.append(f"- Sobreposição V1 ∩ V2: **{sobreposicao:.1f}%** dos tópicos.")
    out.append(f"- Itens com leve sugestão: **{com_sug}** de {len(itens)}.")
    out.append(f"- Questões com referência a Pernambuco: **{len(pe)}** "
               f"({sum(1 for l in pe if l['id'].startswith('SSA3V1'))} no V1, "
               f"{sum(1 for l in pe if l['id'].startswith('SSA3V2'))} no V2).")
    out.append(f"- Itens com texto e/ou imagem 100% da banca: **{len(autorais)}**.")
    out.append(f"- Blocos de texto compartilhado: **{len(BLOCOS_TEXTO)}** "
               f"({sum(len(b) for b in BLOCOS_TEXTO)} itens envolvidos).\n")

    out.append("## Tópicos repetidos (prioridade do raio-x)\n")
    out.append("Repetir é intencional: são os campeões da régua de frequência. Cada "
               "ocorrência recebeu leve sugestão com recorte diferente.\n")
    out.append("| Tópico do manual | Itens | Onde |")
    out.append("| --- | ---: | --- |")
    por_codigo = defaultdict(list)
    for l in itens:
        por_codigo[l["codigo_manual"]].append(l["id"])
    for codigo, ids in sorted(por_codigo.items(), key=lambda x: (-len(x[1]), x[0])):
        if len(ids) < 2:
            continue
        out.append(f"| {referencia(codigo)} — {texto(codigo)} | {len(ids)} | {', '.join(ids)} |")
    out.append("")

    out.append("## Blocos de texto compartilhado\n")
    out.append("| Bloco | Itens | Matéria |")
    out.append("| --- | ---: | --- |")
    por_id = {l["id"]: l for l in linhas}
    for bloco in BLOCOS_TEXTO:
        out.append(f"| {'+'.join(bloco)} | {len(bloco)} | {por_id[bloco[0]]['materia']} |")
    out.append("")

    out.append("## Cota de Pernambuco\n")
    out.append("| Item | Matéria | Recorte |")
    out.append("| --- | --- | --- |")
    for l in pe:
        out.append(f"| {l['id']} | {l['materia']} | {l['leve_sugestao']} |")
    out.append("")

    out.append("## Tópicos do manual que ficaram de fora\n")
    out.append(
        "Nenhum destes cabe nas vagas que o espelho dá; entram só se você tirar "
        "outro tópico do lugar. A coluna *Motivo* separa o que faltou vaga do que "
        "foi decisão editorial.\n"
    )
    ordem_blocos = list(TOTAIS_POR_BLOCO)
    dicionarios = {
        "Português": PORTUGUES, "Inglês": INGLES, "Espanhol": ESPANHOL,
        "Matemática": MATEMATICA, "Biologia": BIOLOGIA, "Física": FISICA,
        "Química": QUIMICA, "Humanas": HUMANAS,
    }
    for nome in ordem_blocos:
        fora = [c for c in dicionarios[nome] if c not in usados.get(nome, set())]
        if not fora:
            out.append(f"### {nome}\n\nNenhum: todos os {TOTAIS_POR_BLOCO[nome]} "
                       f"tópicos do manual entraram.\n")
            continue
        v = vagas.get(nome, 0)
        out.append(f"### {nome} — {len(fora)} de fora "
                   f"({v} vagas para {TOTAIS_POR_BLOCO[nome]} tópicos)\n")
        out.append("| Item do manual | Tópico | Motivo |")
        out.append("| --- | --- | --- |")
        for codigo in fora:
            out.append(f"| {referencia(codigo).split(', item ')[-1]} | "
                       f"{TOPICOS[codigo]} | {MOTIVO_FORA.get(codigo, 'sem vaga')} |")
        out.append("")

    out.append("## Obras indicadas\n")
    out.append("As 10 obras do manual 2027 em 14 vagas (7 por prova); as 4 repetidas "
               "entram com recorte diferente, registrado na leve sugestão.\n")
    out.append("| Obra | Itens |")
    out.append("| --- | --- |")
    por_obra = defaultdict(list)
    for l in itens:
        if l["obra"].strip():
            por_obra[l["obra"].strip()].append(l["id"])
    for obra, ids in sorted(por_obra.items()):
        out.append(f"| {obra} | {', '.join(ids)} |")
    out.append("")

    if freq:
        out.append("## Régua de frequência usada (raio-x SSA 3, 2018-2026)\n")
        out.append("Top 5 por matéria, para conferir que a prioridade seguiu o dado.\n")
        por_materia = defaultdict(list)
        for (materia, conteudo), n in freq.items():
            por_materia[materia].append((n, conteudo))
        for materia in sorted(por_materia):
            topo = sorted(por_materia[materia], reverse=True)[:5]
            linha = "; ".join(f"{c} ({n})" for n, c in topo)
            out.append(f"- **{materia}**: {linha}")
        out.append("")

    SAIDA_MD.parent.mkdir(parents=True, exist_ok=True)
    SAIDA_MD.write_text("\n".join(out), encoding="utf-8")


def main() -> int:
    espelho = carregar_espelho()
    erros = validar(espelho)
    if erros:
        print("VALIDAÇÃO FALHOU:")
        for e in erros:
            print("  -", e)
        return 1

    linhas = montar_linhas(espelho)
    escrever_csv(linhas)
    escrever_gs(linhas)
    escrever_relatorio(linhas)

    itens = [l for l in linhas if l["codigo_manual"] != "RED"]
    print(f"OK: {len(linhas)} linhas ({len(itens)} itens + 2 de redação)")
    print(f"    tópicos distintos: {len({l['codigo_manual'] for l in itens})}")
    print(f"    com leve sugestão: {sum(1 for l in itens if l['leve_sugestao'].strip())}")
    print(f"    Pernambuco: {sum(1 for l in itens if l['pernambuco'] == 'TRUE')}")
    print(f"    texto/imagem autoral: {sum(1 for l in itens if l['texto_autoral'] == 'TRUE')}")
    print(f"    -> {SAIDA_CSV}")
    print(f"    -> {SAIDA_GS}")
    print(f"    -> {SAIDA_MD}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
