/**
 * Execute uma vez depois de importar (Arquivo > Importar > Substituir planilha)
 * o arquivo controle_operacional_ssa1.xlsx para o Google Planilhas.
 *
 * A importação já traz a estrutura, as fórmulas, as cores fixas e a ordem das
 * colunas. Este configurador aplica o que a importação não converte sozinha:
 * caixas de seleção reais, a lista de bônus, os formatos inteiros e a
 * formatação condicional (linha verde ao marcar Feito, roxa ao Revisar).
 *
 * É idempotente: pode ser executado de novo sem perder dados preenchidos.
 */

var VERDE = '#D9EAD3';   // linha Feito
var ROXO = '#D9D2E9';    // linha Revisado
var AMARELO = '#FFF2CC'; // falta atribuir criador
var CINZA = '#E7E6E6';   // cálculo automático

function configurarControleSSA() {
  var planilha = SpreadsheetApp.getActiveSpreadsheet();

  ['SIMULADO 1', 'SIMULADO 2'].forEach(function (nomeAba) {
    configurarAbaSimulado(planilha, nomeAba);
  });

  configurarAbaPessoas(planilha);

  SpreadsheetApp.flush();
  planilha.toast('Simulados, pagamentos, bônus e cores configurados.', 'Guia do PAS', 5);
}

// Mantém compatibilidade com o nome antigo da função.
function configurarCheckBoxesSSA() {
  configurarControleSSA();
}

function configurarAbaSimulado(planilha, nomeAba) {
  var aba = planilha.getSheetByName(nomeAba);
  if (!aba) {
    throw new Error('A aba ' + nomeAba + ' não foi encontrada. Importe primeiro o xlsx (Substituir planilha).');
  }

  var ultima = aba.getLastRow(); // deve ser 91 (cabeçalho + 90 itens)
  if (ultima < 2) {
    return;
  }

  // Colunas (ordem nova): M = Nº do criador, N = Criador, O = Feito,
  // P = Revisado, Q = R$.
  // Nº do criador como inteiro (sem .0) e o nome automático ao lado.
  aba.getRange('M2:M' + ultima).setNumberFormat('0');
  for (var linha = 2; linha <= ultima; linha++) {
    aba.getRange('N' + linha).setFormula(
      '=IFERROR(VLOOKUP(M' + linha + ',PESSOAS!$A$2:$B$31,2,FALSE),"")'
    );
  }

  // Caixas de seleção reais em Feito (O) e Revisado (P), preservando marcações.
  ['O', 'P'].forEach(function (coluna) {
    var intervalo = aba.getRange(coluna + '2:' + coluna + ultima);
    var marcados = intervalo.getValues().map(function (l) {
      return [l[0] === true || String(l[0]).toUpperCase() === 'TRUE'];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(marcados);
  });

  // Cores da linha inteira. Prioridade: roxo (Revisado) vence verde (Feito),
  // que vence o amarelo de "falta atribuir criador".
  var faixaLinha = aba.getRange('A2:S' + ultima);
  var faixaCriador = aba.getRange('M2:N' + ultima);
  var regras = [
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=$P2=TRUE').setBackground(ROXO)
      .setRanges([faixaLinha]).build(),
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=$O2=TRUE').setBackground(VERDE)
      .setRanges([faixaLinha]).build(),
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=AND($M2="",$O2=FALSE)').setBackground(AMARELO)
      .setRanges([faixaCriador]).build()
  ];
  aba.setConditionalFormatRules(regras);
}

function configurarAbaPessoas(planilha) {
  var pessoas = planilha.getSheetByName('PESSOAS');
  if (!pessoas) {
    throw new Error('A aba PESSOAS não foi encontrada.');
  }

  // Nº como inteiro (sem .0), para casar com o Nº do criador nas abas.
  pessoas.getRange('A2:A31').setNumberFormat('0');

  // Caixas de seleção: Pago S1 (G), Pago S2 (J), Haverá bônus? (L).
  ['G', 'J', 'L'].forEach(function (coluna) {
    var intervalo = pessoas.getRange(coluna + '2:' + coluna + '31');
    var marcados = intervalo.getValues().map(function (l) {
      return [l[0] === true || String(l[0]).toUpperCase() === 'TRUE'];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(marcados);
  });

  // Lista de bônus (M): 0%, 12% ou 25%, guardada como número.
  var percentuais = pessoas.getRange('M2:M31');
  var atuais = percentuais.getValues().map(function (l) {
    var valor = l[0];
    var texto = String(valor).trim().replace('%', '').replace(',', '.');
    var numero = typeof valor === 'number' ? valor : Number(texto) / 100;
    return [[0, 0.12, 0.25].indexOf(numero) >= 0 ? numero : 0];
  });
  var config = planilha.getSheetByName('_CONFIG_SSA') || planilha.insertSheet('_CONFIG_SSA');
  config.getRange('A1:A3').setValues([[0], [0.12], [0.25]]).setNumberFormat('0%');
  var regraPercentual = SpreadsheetApp.newDataValidation()
    .requireValueInRange(config.getRange('A1:A3'), true)
    .setAllowInvalid(false)
    .build();
  percentuais.setDataValidation(regraPercentual);
  percentuais.setValues(atuais).setNumberFormat('0%').setBackground(AMARELO);
  config.hideSheet();
}
