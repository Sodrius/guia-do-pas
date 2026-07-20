/**
 * Configurador do controle SSA para o Google Planilhas.
 *
 * Funciona nos dois cenários:
 *  (a) planilha ainda com uma única aba ITENS (180 itens) — ele DIVIDE em
 *      SIMULADO 1 e SIMULADO 2 preservando todo o conteúdo já digitado;
 *  (b) planilha já com as abas SIMULADO 1 / SIMULADO 2 (vinda da importação do
 *      xlsx) — ele apenas finaliza.
 *
 * Depois aplica o que não vem pronto: caixas de seleção reais, lista de bônus,
 * números inteiros (sem .0), nome automático do criador, linha de totais e a
 * formatação condicional (linha verde ao Feito, roxa ao Revisado).
 *
 * É idempotente: pode rodar de novo sem perder dados.
 * Rode a função configurarControleSSA.
 */

var VERDE = '#D9EAD3';
var ROXO = '#D9D2E9';
var AMARELO = '#FFF2CC';
var CINZA = '#E7E6E6';
var CINZA_TOT = '#D9D9D9';

function configurarControleSSA() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  dividirEmDuasAbas(ss);
  ['SIMULADO 1', 'SIMULADO 2'].forEach(function (nome) {
    configurarAbaSimulado(ss, nome);
  });
  configurarAbaPessoas(ss);
  SpreadsheetApp.flush();
  ss.toast('Pronto: 2 abas, cores, totais, checkboxes e nomes.', 'Guia do PAS', 6);
}

// Compatibilidade com o nome antigo.
function configurarCheckBoxesSSA() {
  configurarControleSSA();
}

/** Divide a aba ITENS (180 itens) em SIMULADO 1 (1-90) e SIMULADO 2 (91-180). */
function dividirEmDuasAbas(ss) {
  if (ss.getSheetByName('SIMULADO 2')) {
    return; // já dividido (ou importado já com duas abas)
  }
  var itens = ss.getSheetByName('ITENS');
  if (!itens) {
    return; // nada a dividir
  }
  var totalLinhas = itens.getLastRow();
  if (totalLinhas < 182) {
    // Sem as 180 linhas esperadas: só renomeia e cria a segunda aba vazia clonada.
    itens.setName('SIMULADO 1');
    itens.copyTo(ss).setName('SIMULADO 2');
    return;
  }
  // Duplica preservando formatação, checkboxes e larguras.
  var copia = itens.copyTo(ss).setName('SIMULADO 2');
  ss.setActiveSheet(copia);
  ss.moveActiveSheet(itens.getIndex() + 1);
  // SIMULADO 1 = original sem as linhas 92..181 (Simulado 2).
  itens.deleteRows(92, totalLinhas - 91);
  itens.setName('SIMULADO 1');
  // SIMULADO 2 = cópia sem as linhas 2..91 (Simulado 1).
  copia.deleteRows(2, 90);
}

function configurarAbaSimulado(ss, nome) {
  var aba = ss.getSheetByName(nome);
  if (!aba) {
    throw new Error('A aba ' + nome + ' não foi encontrada.');
  }
  var ultima = aba.getLastRow();
  if (ultima < 2) {
    return;
  }

  // Nº do criador (M) como inteiro, convertendo texto "1.0" em número 1.
  var mRange = aba.getRange('M2:M' + ultima);
  var mVals = mRange.getValues().map(function (l) {
    var v = l[0];
    if (v === '' || v === null) return [''];
    var n = Number(String(v).replace(',', '.'));
    return [isNaN(n) ? v : Math.round(n)];
  });
  mRange.setValues(mVals).setNumberFormat('0');

  // Nome automático do criador (N) e valor R$ (Q).
  for (var linha = 2; linha <= ultima; linha++) {
    aba.getRange('N' + linha).setFormula(
      '=IFERROR(VLOOKUP(M' + linha + ',PESSOAS!$A$2:$B$31,2,FALSE),"")'
    );
    aba.getRange('Q' + linha).setFormula('=IF(O' + linha + ',30,0)');
  }

  // Caixas de seleção em Feito (O) e Revisado (P), preservando marcações.
  ['O', 'P'].forEach(function (coluna) {
    var intervalo = aba.getRange(coluna + '2:' + coluna + ultima);
    var marcados = intervalo.getValues().map(function (l) {
      return [l[0] === true || String(l[0]).toUpperCase() === 'TRUE'];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(marcados);
  });

  // Cor da linha: roxo (Revisado) vence verde (Feito), que vence o amarelo.
  var faixa = aba.getRange('A2:S' + ultima);
  var faixaCriador = aba.getRange('M2:N' + ultima);
  aba.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=$P2=TRUE').setBackground(ROXO)
      .setRanges([faixa]).build(),
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=$O2=TRUE').setBackground(VERDE)
      .setRanges([faixa]).build(),
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=AND($M2="",$O2=FALSE)').setBackground(AMARELO)
      .setRanges([faixaCriador]).build()
  ]);
}

function configurarAbaPessoas(ss) {
  var pessoas = ss.getSheetByName('PESSOAS');
  if (!pessoas) {
    throw new Error('A aba PESSOAS não foi encontrada.');
  }

  // Nº (A) como inteiro (converte "1.0" em 1).
  var aRange = pessoas.getRange('A2:A31');
  var aVals = aRange.getValues().map(function (l) {
    var v = l[0];
    if (v === '' || v === null) return [''];
    var n = Number(String(v).replace(',', '.'));
    return [isNaN(n) ? v : Math.round(n)];
  });
  aRange.setValues(aVals).setNumberFormat('0');

  // Fórmulas por pessoa (as contagens cruzam as duas abas).
  for (var linha = 2; linha <= 31; linha++) {
    var L = String(linha);
    pessoas.getRange('E' + L).setFormula('=IF(B' + L + '="","",COUNTIFS(\'SIMULADO 1\'!$M$2:$M$91,A' + L + ',\'SIMULADO 1\'!$O$2:$O$91,TRUE))');
    pessoas.getRange('F' + L).setFormula('=IF(B' + L + '="","",E' + L + '*30)');
    pessoas.getRange('H' + L).setFormula('=IF(B' + L + '="","",COUNTIFS(\'SIMULADO 2\'!$M$2:$M$91,A' + L + ',\'SIMULADO 2\'!$O$2:$O$91,TRUE))');
    pessoas.getRange('I' + L).setFormula('=IF(B' + L + '="","",H' + L + '*30)');
    pessoas.getRange('K' + L).setFormula('=IF(B' + L + '="","",F' + L + '+I' + L + ')');
    pessoas.getRange('N' + L).setFormula('=IF(B' + L + '="","",IF(L' + L + ',K' + L + '*M' + L + ',0))');
    pessoas.getRange('O' + L).setFormula('=IF(B' + L + '="","",K' + L + '+N' + L + ')');
    pessoas.getRange('P' + L).setFormula('=IF(B' + L + '="","",IF(G' + L + ',F' + L + ',0)+IF(J' + L + ',I' + L + ',0))');
    pessoas.getRange('Q' + L).setFormula('=IF(B' + L + '="","",O' + L + '-P' + L + ')');
  }

  // Caixas de seleção: Pago S1 (G), Pago S2 (J), Haverá bônus? (L).
  ['G', 'J', 'L'].forEach(function (coluna) {
    var intervalo = pessoas.getRange(coluna + '2:' + coluna + '31');
    var marcados = intervalo.getValues().map(function (l) {
      return [l[0] === true || String(l[0]).toUpperCase() === 'TRUE'];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(marcados);
  });

  // Lista de bônus (M): 0%, 12% ou 25%.
  var percentuais = pessoas.getRange('M2:M31');
  var atuais = percentuais.getValues().map(function (l) {
    var v = l[0];
    var t = String(v).trim().replace('%', '').replace(',', '.');
    var n = typeof v === 'number' ? v : Number(t) / 100;
    return [[0, 0.12, 0.25].indexOf(n) >= 0 ? n : 0];
  });
  var config = ss.getSheetByName('_CONFIG_SSA') || ss.insertSheet('_CONFIG_SSA');
  config.getRange('A1:A3').setValues([[0], [0.12], [0.25]]).setNumberFormat('0%');
  var regra = SpreadsheetApp.newDataValidation()
    .requireValueInRange(config.getRange('A1:A3'), true)
    .setAllowInvalid(false).build();
  percentuais.setDataValidation(regra);
  percentuais.setValues(atuais).setNumberFormat('0%').setBackground(AMARELO);
  config.hideSheet();

  // Linha de totais (linha 33), fora da tabela.
  pessoas.getRange('A33').setValue('TOTAIS').setFontWeight('bold').setBackground(CINZA_TOT);
  pessoas.getRange('B33:D33').setBackground(CINZA_TOT);
  var somas = {E: 'E', F: 'F', H: 'H', I: 'I', K: 'K', N: 'N', O: 'O', P: 'P', Q: 'Q'};
  Object.keys(somas).forEach(function (col) {
    pessoas.getRange(col + '33').setFormula('=SUM(' + col + '2:' + col + '31)')
      .setFontWeight('bold').setBackground(CINZA_TOT);
  });
  ['F33', 'I33', 'K33', 'N33', 'O33', 'P33', 'Q33'].forEach(function (c) {
    pessoas.getRange(c).setNumberFormat('R$ #,##0.00');
  });
}
