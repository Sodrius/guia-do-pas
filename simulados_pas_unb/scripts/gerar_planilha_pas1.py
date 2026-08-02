# -*- coding: utf-8 -*-
"""Gera o Apps Script que monta a planilha de controle dos 5 simulados do PAS 1.

Entrada:  analysis/matriz_pas_2026.csv  (matriz digitalizada, 5 provas x PAS 1/2/3)
Saída:    templates/google_sheets/montar_planilha_pas1.gs

O .gs é autossuficiente: cria todas as abas, embute a matriz, aplica formatação,
validações (inclusive os menus de conteúdo restritos ao que cada prova libera) e
as fórmulas de cálculo. Rodar a função `montarPlanilhaPAS1` uma vez.

Decisões embutidas (2026-07-31): exatas R$ 12/item, humanas R$ 10/item, LEM em
inglês e espanhol (10 itens cada por prova), redação com proposta por prova,
adicional de imagem parametrizado nos dois formatos.
"""
from __future__ import annotations

import csv
import json
import os
from collections import OrderedDict

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
MATRIZ = os.path.join(RAIZ, "analysis", "matriz_pas_2026.csv")
SAIDA = os.path.join(RAIZ, "templates", "google_sheets", "montar_planilha_pas1.gs")

PROVAS = ["V1", "V2", "V3", "V4", "V5"]

# Colunas das abas de prova (uma linha = um bloco).
COLUNAS_BLOCO = [
    ("Bloco", 80),            # A  faixa de itens, ex.: 11-16
    ("Nome do bloco", 200),   # B
    ("Matérias", 170),        # C
    ("Estímulo / obra", 260), # D
    ("Conteúdo 1", 230),      # E  menu restrito à matriz da prova
    ("Conteúdo 2", 230),      # F
    ("Conteúdo 3", 230),      # G
    ("Itens exatas", 90),     # H
    ("Itens humanas", 95),    # I
    ("Total de itens", 95),   # J  fórmula
    ("Tipos (A/B/C)", 110),   # K
    ("Imagem autoral (qtd.)", 120),  # L
    ("Tipo de estímulo", 140),       # M  menu
    ("Comando do bloco", 320),       # N
    ("Briefing do bloco", 380),      # O
    ("Nº resp.", 70),         # P
    ("Responsável", 150),     # Q  fórmula
    ("Entregue", 85),         # R  caixa
    ("Recebido", 85),         # S  caixa
    ("Nº rev.", 70),          # T
    ("Revisor", 150),         # U  fórmula
    ("Valor (R$)", 110),      # V  fórmula
    ("Observações", 260),     # W
]

TIPOS_ESTIMULO = [
    "Canção", "Obra visual", "Peça / teatro", "Audiovisual", "Artigo científico",
    "Texto jornalístico", "Poema", "Obra literária", "Gráfico / tabela",
    "Imagem autoral", "Mapa", "Charge / tirinha",
]

LINHAS_BLOCO = 40   # linhas em branco por aba de prova
LINHAS_PESSOAS = 25

CORES = {
    "referencia": "#D9EAF7",
    "preencher": "#FFF2CC",
    "automatico": "#E7E6E6",
    "caixa": "#D9EAD3",
    "titulo": "#17365D",
    "totais": "#D9D9D9",
}


def carregar_matriz():
    with open(MATRIZ, encoding="utf-8-sig") as f:
        linhas = list(csv.DictReader(f))
    matriz = [l for l in linhas if l["subprograma"] == "PAS 1"]
    # conteúdos liberados por prova (para os menus), sem repetição e sem vazio
    por_prova = OrderedDict((p, []) for p in PROVAS)
    obras_por_prova = OrderedDict((p, []) for p in PROVAS)
    for l in matriz:
        v = l["versao"]
        if v not in por_prova:
            continue
        if l["conteudo"]:
            rot = f'{l["materia"]} — {l["conteudo"]}'
            if rot not in por_prova[v]:
                por_prova[v].append(rot)
        if l["obra"]:
            rot = f'{l["materia"]} — {l["obra"]}'
            if rot not in obras_por_prova[v]:
                obras_por_prova[v].append(rot)
    periodos = OrderedDict()
    for l in matriz:
        periodos.setdefault(l["versao"], l["periodo"])
    return matriz, por_prova, obras_por_prova, periodos


def js(valor) -> str:
    return json.dumps(valor, ensure_ascii=False)


def gerar():
    matriz, conteudos, obras, periodos = carregar_matriz()
    cab = [c[0] for c in COLUNAS_BLOCO]
    larg = [c[1] for c in COLUNAS_BLOCO]

    linhas_matriz = [
        [l["versao"], l["periodo"], l["materia"], l["frente"], l["conteudo"], l["obra"]]
        for l in matriz
    ]

    partes = []
    A = partes.append

    A("/**")
    A(" * Monta a planilha de controle dos 5 simulados do PAS 1 (ciclo 2026).")
    A(" *")
    A(" * Gerado por scripts/gerar_planilha_pas1.py — não editar à mão.")
    A(" * Rode a função montarPlanilhaPAS1 uma vez, na planilha de destino.")
    A(" *")
    A(" * Cria: _CONFIG · MATRIZ · V1..V5 · LEM · REDACAO · PESSOAS · REVISAO")
    A(" * Se uma aba já existir, o conteúdo digitado é preservado: só as fórmulas,")
    A(" * validações e formatação são reaplicadas.")
    A(" */")
    A("")
    A(f"var PROVAS = {js(PROVAS)};")
    A(f"var PERIODOS = {js(periodos)};")
    A(f"var CAB_BLOCO = {js(cab)};")
    A(f"var LARG_BLOCO = {js(larg)};")
    A(f"var TIPOS_ESTIMULO = {js(TIPOS_ESTIMULO)};")
    A(f"var CONTEUDOS = {js(conteudos)};")
    A(f"var OBRAS = {js(obras)};")
    A(f"var MATRIZ = {js(linhas_matriz)};")
    A(f"var COR = {js(CORES)};")
    A(f"var LINHAS_BLOCO = {LINHAS_BLOCO};")
    A(f"var LINHAS_PESSOAS = {LINHAS_PESSOAS};")
    A("")
    A(r"""
function montarPlanilhaPAS1() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  forcarLocalePtBr(ss);
  if (ss.getName().indexOf('sans titre') >= 0 || ss.getName().indexOf('Untitled') >= 0) {
    ss.rename('Simulados PAS 1 — 2026 · controle');
  }

  criarConfig(ss);
  criarMatriz(ss);
  PROVAS.forEach(function (p) { criarAbaProva(ss, p); });
  criarLem(ss);
  criarRedacao(ss);
  criarPessoas(ss);
  criarRevisao(ss);
  ordenarAbas(ss);
  removerAbaPadrao(ss);

  try {
    SpreadsheetApp.getUi().alert('Planilha do PAS 1 montada. Confira a aba _CONFIG antes de encomendar.');
  } catch (e) { /* rodando sem interface */ }
}

/* ------------------------------------------------------------------ utils */

/**
 * setSpreadsheetLocale não comita a tempo de as fórmulas escritas na MESMA
 * execução já reconhecerem os nomes de função em português (observado em
 * 2026-07-31: planilha nasceu com locale fr, "SE" saía como #NAME?/Fonction
 * inconnue mesmo com o locale setado antes). Força, dá flush, confere e
 * tenta de novo antes de seguir — só então é seguro escrever fórmulas em
 * SE/SOMA/PROCV/etc.
 */
function forcarLocalePtBr(ss) {
  for (var tentativa = 0; tentativa < 3; tentativa++) {
    ss.setSpreadsheetLocale('pt_BR');
    SpreadsheetApp.flush();
    Utilities.sleep(1200);
    if (ss.getSpreadsheetLocale() === 'pt_BR') return;
  }
  throw new Error('Não consegui fixar o locale pt_BR da planilha (ficou em "' +
    ss.getSpreadsheetLocale() + '"). Rode Arquivo > Configurações > Local > ' +
    'Brasil manualmente e execute montarPlanilhaPAS1 de novo.');
}

function aba(ss, nome) {
  var s = ss.getSheetByName(nome);
  return s ? s : ss.insertSheet(nome);
}

function col(n) {  // 1 -> A
  var s = '';
  while (n > 0) { var r = (n - 1) % 26; s = String.fromCharCode(65 + r) + s; n = Math.floor((n - 1) / 26); }
  return s;
}

function cabecalho(sheet, titulos, larguras) {
  sheet.getRange(1, 1, 1, titulos.length).setValues([titulos])
       .setFontWeight('bold').setBackground(COR.titulo).setFontColor('#FFFFFF')
       .setVerticalAlignment('middle').setWrap(true);
  sheet.setRowHeight(1, 40);
  for (var i = 0; i < larguras.length; i++) sheet.setColumnWidth(i + 1, larguras[i]);
  sheet.setFrozenRows(1);
}

function caixas(sheet, linha, coluna, nLinhas) {
  var rg = sheet.getRange(linha, coluna, nLinhas, 1);
  rg.insertCheckboxes();
  rg.setBackground(COR.caixa).setHorizontalAlignment('center');
}

function menu(sheet, linha, coluna, nLinhas, valores, permitirOutros) {
  if (!valores.length) return;
  var regra = SpreadsheetApp.newDataValidation().requireValueInList(valores, true)
              .setAllowInvalid(!!permitirOutros).build();
  sheet.getRange(linha, coluna, nLinhas, 1).setDataValidation(regra);
}

/* ----------------------------------------------------------------- _CONFIG */

function criarConfig(ss) {
  var s = aba(ss, '_CONFIG');
  if (s.getLastRow() > 1) { return; }   // já configurada: não sobrescreve valores
  var dados = [
    ['Parâmetro', 'Valor', 'Observação'],
    ['Preço por item de exatas (R$)', 12, 'Confirmado pelo coordenador em 31/07/2026'],
    ['Preço por item de humanas (R$)', 10, 'Confirmado pelo coordenador em 31/07/2026'],
    ['Adicional por imagem autoral (R$)', '', 'Cobrança POR IMAGEM — preencha só se for esta a forma'],
    ['Adicional por bloco com imagem (R$)', '', 'Cobrança POR BLOCO — preencha só se for esta a forma'],
    ['Valor da proposta de redação (R$)', '', 'Uma proposta por prova'],
    ['Preço por item de língua estrangeira (R$)', 10, 'Tratado como humanas'],
    ['Itens de LEM por idioma por prova', 10, 'Inglês e espanhol'],
    ['', '', ''],
    ['COMO FUNCIONA', '', ''],
    ['Valor do bloco', '', '= exatas × preço exatas + humanas × preço humanas + imagem'],
    ['Imagem', '', 'Preencha APENAS uma das duas linhas de adicional. Se as duas estiverem preenchidas, as duas somam.'],
  ];
  s.getRange(1, 1, dados.length, 3).setValues(dados);
  s.getRange(1, 1, 1, 3).setFontWeight('bold').setBackground(COR.titulo).setFontColor('#FFFFFF');
  s.getRange(2, 2, 7, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(9, 1, 1, 3).setBackground('#FFFFFF');
  s.getRange(10, 1, 1, 3).setFontWeight('bold');
  s.setColumnWidth(1, 280); s.setColumnWidth(2, 120); s.setColumnWidth(3, 520);
  s.setFrozenRows(1);
}

function refConfig(linha) { return "_CONFIG!$B$" + linha; }

/* ------------------------------------------------------------------ MATRIZ */

function criarMatriz(ss) {
  var s = aba(ss, 'MATRIZ');
  s.clear();
  var cab = ['Prova', 'Janela de aplicação', 'Matéria', 'Frente', 'Conteúdo', 'Obra'];
  cabecalho(s, cab, [70, 170, 150, 200, 300, 420]);
  if (MATRIZ.length) s.getRange(2, 1, MATRIZ.length, 6).setValues(MATRIZ);
  s.getRange(2, 1, Math.max(MATRIZ.length, 1), 6).setBackground(COR.referencia);
  s.getRange(1, 1, s.getMaxRows(), 6).setFontSize(10);
  s.setFrozenColumns(1);
}

/* -------------------------------------------------------------- abas prova */

function criarAbaProva(ss, prova) {
  var nova = !ss.getSheetByName(prova);
  var s = aba(ss, prova);
  cabecalho(s, CAB_BLOCO, LARG_BLOCO);

  var n = LINHAS_BLOCO;
  var lin = 2;

  // faixas de cor por natureza da coluna
  s.getRange(lin, 1, n, 7).setBackground(COR.preencher);    // A..G planejamento
  s.getRange(lin, 8, n, 2).setBackground(COR.preencher);    // H,I itens
  s.getRange(lin, 10, n, 1).setBackground(COR.automatico);  // J total
  s.getRange(lin, 11, n, 5).setBackground(COR.preencher);   // K..O
  s.getRange(lin, 16, n, 1).setBackground(COR.preencher);   // P nº resp
  s.getRange(lin, 17, n, 1).setBackground(COR.automatico);  // Q responsável
  s.getRange(lin, 20, n, 1).setBackground(COR.preencher);   // T nº revisor
  s.getRange(lin, 21, n, 1).setBackground(COR.automatico);  // U revisor
  s.getRange(lin, 22, n, 1).setBackground(COR.automatico);  // V valor
  s.getRange(lin, 23, n, 1).setBackground(COR.preencher);   // W observações

  caixas(s, lin, 18, n);   // R entregue
  caixas(s, lin, 19, n);   // S recebido

  // menus: conteúdos liberados NAQUELA prova (a restrição longitudinal)
  var libera = CONTEUDOS[prova] || [];
  var acervo = libera.concat(OBRAS[prova] || []);
  [5, 6, 7].forEach(function (c) { menu(s, lin, c, n, acervo, false); });
  menu(s, lin, 13, n, TIPOS_ESTIMULO, true);

  // fórmulas
  var fTotal = [], fResp = [], fRev = [], fValor = [];
  for (var i = 0; i < n; i++) {
    var r = lin + i;
    fTotal.push(['=IF(SUM(H' + r + ':I' + r + ')=0;"";SUM(H' + r + ':I' + r + '))']);
    fResp.push(['=IFERROR(VLOOKUP(P' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fRev.push(['=IFERROR(VLOOKUP(T' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fValor.push(['=IF(J' + r + '="";"";H' + r + '*' + refConfig(2) + '+I' + r + '*' + refConfig(3) +
                 '+IF(N(L' + r + ')>0;N(L' + r + ')*N(' + refConfig(4) + ')+N(' + refConfig(5) + ');0))']);
  }
  s.getRange(lin, 10, n, 1).setFormulas(fTotal);
  s.getRange(lin, 17, n, 1).setFormulas(fResp);
  s.getRange(lin, 21, n, 1).setFormulas(fRev);
  s.getRange(lin, 22, n, 1).setFormulas(fValor).setNumberFormat('R$ #,##0.00');

  // linha de totais
  var tot = lin + n;
  s.getRange(tot, 1).setValue('TOTAIS').setFontWeight('bold');
  s.getRange(tot, 8).setFormula('=SUM(H' + lin + ':H' + (tot - 1) + ')');
  s.getRange(tot, 9).setFormula('=SUM(I' + lin + ':I' + (tot - 1) + ')');
  s.getRange(tot, 10).setFormula('=SUM(J' + lin + ':J' + (tot - 1) + ')');
  s.getRange(tot, 12).setFormula('=SUM(L' + lin + ':L' + (tot - 1) + ')');
  s.getRange(tot, 22).setFormula('=SUM(V' + lin + ':V' + (tot - 1) + ')').setNumberFormat('R$ #,##0.00');
  s.getRange(tot, 1, 1, CAB_BLOCO.length).setBackground(COR.totais).setFontWeight('bold');

  // cabeçalho informativo da prova
  if (nova) {
    s.getRange(1, 1).setNote('Simulado ' + prova + ' — aplicação ' + (PERIODOS[prova] || '') +
      '\nOs menus de Conteúdo 1/2/3 trazem SÓ o que a matriz libera nesta prova.');
  }

  formatacaoCondicionalProva(s, lin, n);
  s.setFrozenColumns(2);
}

function formatacaoCondicionalProva(s, lin, n) {
  var faixa = s.getRange(lin, 1, n, CAB_BLOCO.length);
  var regras = [];
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$S' + lin + '=TRUE')
    .setBackground('#D9D2E9').setRanges([faixa]).build());
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$R' + lin + '=TRUE')
    .setBackground('#D9EAD3').setRanges([faixa]).build());
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=E($J' + lin + '<>"";$P' + lin + '="")')
    .setBackground('#FCE5CD').setRanges([faixa]).build());
  s.setConditionalFormatRules(regras);
}

/* --------------------------------------------------------------------- LEM */

function criarLem(ss) {
  if (ss.getSheetByName('LEM')) return;
  var s = aba(ss, 'LEM');
  var cab = ['Prova', 'Idioma', 'Faixa de itens', 'Gênero do texto-base', 'Foco',
             'Nº de itens', 'Nº resp.', 'Responsável', 'Entregue', 'Recebido', 'Valor (R$)', 'Observações'];
  cabecalho(s, cab, [70, 100, 110, 240, 240, 90, 70, 150, 85, 85, 110, 260]);
  var linhas = [];
  PROVAS.forEach(function (p) {
    ['Inglês', 'Espanhol'].forEach(function (idioma) {
      linhas.push([p, idioma, '1-10', '', '', 10, '', '', false, false, '', '']);
    });
  });
  s.getRange(2, 1, linhas.length, cab.length).setValues(linhas);
  s.getRange(2, 1, linhas.length, 3).setBackground(COR.referencia);
  s.getRange(2, 4, linhas.length, 4).setBackground(COR.preencher);
  s.getRange(2, 8, linhas.length, 1).setBackground(COR.automatico);
  caixas(s, 2, 9, linhas.length);
  caixas(s, 2, 10, linhas.length);
  var fR = [], fV = [];
  for (var i = 0; i < linhas.length; i++) {
    var r = 2 + i;
    fR.push(['=IFERROR(VLOOKUP(G' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fV.push(['=F' + r + '*' + refConfig(7)]);
  }
  s.getRange(2, 8, linhas.length, 1).setFormulas(fR);
  s.getRange(2, 11, linhas.length, 1).setFormulas(fV).setNumberFormat('R$ #,##0.00');
}

/* ----------------------------------------------------------------- REDACAO */

function criarRedacao(ss) {
  if (ss.getSheetByName('REDACAO')) return;
  var s = aba(ss, 'REDACAO');
  var cab = ['Prova', 'Janela', 'Eixo temático', 'Tema / proposta', 'Textos motivadores',
             'Critérios de correção', 'Nº resp.', 'Responsável', 'Entregue', 'Recebido',
             'Valor (R$)', 'Observações'];
  cabecalho(s, cab, [70, 170, 200, 320, 320, 300, 70, 150, 85, 85, 110, 260]);
  var linhas = PROVAS.map(function (p) {
    return [p, PERIODOS[p] || '', '', '', '', '', '', '', false, false, '', ''];
  });
  s.getRange(2, 1, linhas.length, cab.length).setValues(linhas);
  s.getRange(2, 1, linhas.length, 2).setBackground(COR.referencia);
  s.getRange(2, 3, linhas.length, 4).setBackground(COR.preencher);
  s.getRange(2, 8, linhas.length, 1).setBackground(COR.automatico);
  caixas(s, 2, 9, linhas.length);
  caixas(s, 2, 10, linhas.length);
  var fR = [], fV = [];
  for (var i = 0; i < linhas.length; i++) {
    var r = 2 + i;
    fR.push(['=IFERROR(VLOOKUP(G' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fV.push(['=' + refConfig(6)]);
  }
  s.getRange(2, 8, linhas.length, 1).setFormulas(fR);
  s.getRange(2, 11, linhas.length, 1).setFormulas(fV).setNumberFormat('R$ #,##0.00');
  s.getRange(1, 3).setNote('Regra longitudinal: os cinco temas não podem orbitar o mesmo eixo, ' +
    'e o tema conversa com as obras e blocos daquela prova.');
}

/* ---------------------------------------------------------------- PESSOAS  */

function criarPessoas(ss) {
  var nova = !ss.getSheetByName('PESSOAS');
  var s = aba(ss, 'PESSOAS');
  var cab = ['Nº', 'Nome', 'Chave de pagamento', 'Tipo de chave'];
  PROVAS.forEach(function (p) { cab.push('Valor ' + p + ' (R$)'); });
  cab = cab.concat(['LEM (R$)', 'Redação (R$)', 'Total elaboração (R$)',
                    'Total revisão (R$)', 'Ajuste manual (R$)', 'Motivo do ajuste',
                    'Total geral (R$)']);
  PROVAS.forEach(function (p) { cab.push('Pago ' + p); });
  var larg = [50, 170, 220, 120, 105, 105, 105, 105, 105, 105, 105, 130, 125, 120, 240, 125, 80, 80, 80, 80, 80];
  cabecalho(s, cab, larg);

  var n = LINHAS_PESSOAS;
  if (nova) {
    var nums = [];
    for (var i = 1; i <= n; i++) nums.push([i]);
    s.getRange(2, 1, n, 1).setValues(nums);
  }
  s.getRange(2, 1, n, 4).setBackground(COR.preencher);
  menu(s, 2, 4, n, ['CPF', 'Telefone', 'E-mail', 'Aleatória'], true);

  var fs = {};
  for (var p = 0; p < PROVAS.length; p++) fs[5 + p] = [];
  var fLem = [], fRed = [], fElab = [], fRev = [], fGeral = [];
  for (var i = 0; i < n; i++) {
    var r = 2 + i;
    for (var k = 0; k < PROVAS.length; k++) {
      fs[5 + k].push(['=SUMIF(' + PROVAS[k] + "!$Q:$Q;$B" + r + ';' + PROVAS[k] + '!$V:$V)']);
    }
    fLem.push(['=SUMIF(LEM!$H:$H;$B' + r + ';LEM!$K:$K)']);
    fRed.push(['=SUMIF(REDACAO!$H:$H;$B' + r + ';REDACAO!$K:$K)']);
    fElab.push(['=SUM(E' + r + ':K' + r + ')']);
    fRev.push(['=SUMIF(REVISAO!$B:$B;$B' + r + ';REVISAO!$J:$J)']);
    fGeral.push(['=L' + r + '+M' + r + '+N(N' + r + ')']);
  }
  for (var k2 = 0; k2 < PROVAS.length; k2++) {
    s.getRange(2, 5 + k2, n, 1).setFormulas(fs[5 + k2]).setNumberFormat('R$ #,##0.00');
  }
  s.getRange(2, 10, n, 1).setFormulas(fLem).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 11, n, 1).setFormulas(fRed).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setFormulas(fElab).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 13, n, 1).setFormulas(fRev).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 14, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 15, n, 1).setBackground(COR.preencher);
  s.getRange(2, 16, n, 1).setFormulas(fGeral).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 5, n, 9).setBackground(COR.automatico);
  s.getRange(2, 16, n, 1).setBackground(COR.automatico).setFontWeight('bold');
  for (var c = 0; c < PROVAS.length; c++) caixas(s, 2, 17 + c, n);

  var tot = 2 + n;
  s.getRange(tot, 2).setValue('TOTAIS').setFontWeight('bold');
  for (var c2 = 5; c2 <= 16; c2++) {
    s.getRange(tot, c2).setFormula('=SUM(' + col(c2) + '2:' + col(c2) + (tot - 1) + ')')
     .setNumberFormat('R$ #,##0.00');
  }
  s.getRange(tot, 1, 1, cab.length).setBackground(COR.totais).setFontWeight('bold');

  // alerta: tem valor a receber e não tem chave cadastrada
  var faixa = s.getRange(2, 1, n, 4);
  s.setConditionalFormatRules([SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=E($P2>0;$C2="")').setBackground('#F4CCCC')
    .setRanges([faixa]).build()]);
  s.setFrozenColumns(2);
}

/* ---------------------------------------------------------------- REVISAO  */

function criarRevisao(ss) {
  if (ss.getSheetByName('REVISAO')) return;
  var s = aba(ss, 'REVISAO');
  var cab = ['Nº rev.', 'Revisor', 'Valor por lote (R$)'];
  PROVAS.forEach(function (p) { cab.push(p); });
  cab = cab.concat(['Lotes concluídos', 'Total devido (R$)', 'Já pago (R$)', 'Saldo (R$)', 'Observações']);
  cabecalho(s, cab, [70, 170, 130, 70, 70, 70, 70, 70, 120, 130, 120, 120, 260]);

  var n = 10;
  s.getRange(2, 1, n, 1).setBackground(COR.preencher);
  s.getRange(2, 2, n, 1).setBackground(COR.automatico);
  s.getRange(2, 3, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  for (var c = 0; c < PROVAS.length; c++) caixas(s, 2, 4 + c, n);
  s.getRange(2, 9, n, 2).setBackground(COR.automatico);
  s.getRange(2, 11, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setBackground(COR.automatico).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 13, n, 1).setBackground(COR.preencher);

  var fNome = [], fLotes = [], fTot = [], fSaldo = [];
  for (var i = 0; i < n; i++) {
    var r = 2 + i;
    fNome.push(['=IFERROR(VLOOKUP(A' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fLotes.push(['=COUNTIF(D' + r + ':H' + r + ';TRUE)']);
    fTot.push(['=N(C' + r + ')*I' + r]);
    fSaldo.push(['=J' + r + '-N(K' + r + ')']);
  }
  s.getRange(2, 2, n, 1).setFormulas(fNome);
  s.getRange(2, 9, n, 1).setFormulas(fLotes);
  s.getRange(2, 10, n, 1).setFormulas(fTot).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setFormulas(fSaldo).setNumberFormat('R$ #,##0.00');

  var tot = 2 + n;
  s.getRange(tot, 2).setValue('TOTAIS').setFontWeight('bold');
  [10, 11, 12].forEach(function (c) {
    s.getRange(tot, c).setFormula('=SUM(' + col(c) + '2:' + col(c) + (tot - 1) + ')')
     .setNumberFormat('R$ #,##0.00');
  });
  s.getRange(tot, 1, 1, cab.length).setBackground(COR.totais).setFontWeight('bold');
  s.getRange(1, 4).setNote('Uma caixa por prova. O pagamento é por lote fechado: marque a prova revisada e o total sai sozinho.');
}

/* ------------------------------------------------------------------ ordem  */

function ordenarAbas(ss) {
  var ordem = ['V1', 'V2', 'V3', 'V4', 'V5', 'LEM', 'REDACAO', 'MATRIZ', 'PESSOAS', 'REVISAO', '_CONFIG'];
  for (var i = 0; i < ordem.length; i++) {
    var s = ss.getSheetByName(ordem[i]);
    if (s) { ss.setActiveSheet(s); ss.moveActiveSheet(i + 1); }
  }
  // _CONFIG fica visível de propósito: é onde os preços são conferidos.
}

function removerAbaPadrao(ss) {
  ['Página1', 'Sheet1', 'Feuille 1', 'Folha1'].forEach(function (nome) {
    var s = ss.getSheetByName(nome);
    if (s && s.getLastRow() === 0) ss.deleteSheet(s);
  });
}
""".strip())

    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(partes) + "\n")

    print(f"gerado: {SAIDA}")
    print(f"  matriz embutida: {len(linhas_matriz)} linhas do PAS 1")
    for p in PROVAS:
        print(f"  {p} ({periodos.get(p,'')}): {len(conteudos[p])} conteúdos + {len(obras[p])} obras no menu")


if __name__ == "__main__":
    gerar()
