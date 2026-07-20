/**
 * Execute uma vez depois de importar controle_operacional_ssa1.xlsx
 * para o Google Planilhas.
 */
function configurarCheckBoxesSSA() {
  const planilha = SpreadsheetApp.getActiveSpreadsheet();
  const itens = planilha.getSheetByName('ITENS');

  if (!itens) {
    throw new Error('A aba ITENS não foi encontrada. Importe primeiro a planilha operacional.');
  }

  const cabecalhosIniciais = itens.getRange(1, 1, 1, itens.getLastColumn()).getValues()[0];
  const indiceSimulado = cabecalhosIniciais.indexOf('Simulado');
  if (indiceSimulado >= 0) {
    itens.deleteColumn(indiceSimulado + 1);
  }

  const cabecalhosSemSimulado = itens.getRange(1, 1, 1, itens.getLastColumn()).getValues()[0];
  const indicePagoItem = cabecalhosSemSimulado.indexOf('Pago');
  if (indicePagoItem >= 0) {
    itens.deleteColumn(indicePagoItem + 1);
  }

  const cabecalhos = itens.getRange(1, 1, 1, itens.getLastColumn()).getValues()[0];
  ['Feito', 'Revisado'].forEach(function (titulo) {
    const indice = cabecalhos.indexOf(titulo);
    if (indice < 0) {
      throw new Error('A coluna ' + titulo + ' não foi encontrada.');
    }
    const intervalo = itens.getRange(2, indice + 1, itens.getLastRow() - 1, 1);
    const valoresAtuais = intervalo.getValues().map(function (linha) {
      const valor = linha[0];
      const marcado = valor === true || String(valor).toUpperCase() === 'TRUE' || String(valor).toUpperCase() === 'X';
      return [marcado];
    });

    intervalo.insertCheckboxes();
    intervalo.setValues(valoresAtuais);
  });

  const pessoas = planilha.getSheetByName('PESSOAS');
  if (!pessoas) {
    throw new Error('A aba PESSOAS não foi encontrada.');
  }
  if (pessoas.getMaxColumns() < 13) {
    pessoas.insertColumnsAfter(pessoas.getMaxColumns(), 13 - pessoas.getMaxColumns());
  }

  pessoas.getRange('E1:M1').setValues([[
    'Itens feitos S1', 'Valor S1 (R$)', 'Pago S1',
    'Itens feitos S2', 'Valor S2 (R$)', 'Pago S2',
    'Total devido (R$)', 'Total pago (R$)', 'Saldo a pagar (R$)'
  ]]);

  for (let linha = 2; linha <= 31; linha++) {
    pessoas.getRange(linha, 5).setFormula('=IF(B' + linha + '=\"\",\"\",COUNTIFS(ITENS!$L$2:$L$181,A' + linha + ',ITENS!$A$2:$A$181,\"S1-*\",ITENS!$N$2:$N$181,TRUE))');
    pessoas.getRange(linha, 6).setFormula('=IF(B' + linha + '=\"\",\"\",E' + linha + '*30)');
    pessoas.getRange(linha, 8).setFormula('=IF(B' + linha + '=\"\",\"\",COUNTIFS(ITENS!$L$2:$L$181,A' + linha + ',ITENS!$A$2:$A$181,\"S2-*\",ITENS!$N$2:$N$181,TRUE))');
    pessoas.getRange(linha, 9).setFormula('=IF(B' + linha + '=\"\",\"\",H' + linha + '*30)');
    pessoas.getRange(linha, 11).setFormula('=IF(B' + linha + '=\"\",\"\",F' + linha + '+I' + linha + ')');
    pessoas.getRange(linha, 12).setFormula('=IF(B' + linha + '=\"\",\"\",IF(G' + linha + ',F' + linha + ',0)+IF(J' + linha + ',I' + linha + ',0))');
    pessoas.getRange(linha, 13).setFormula('=IF(B' + linha + '=\"\",\"\",K' + linha + '-L' + linha + ')');
  }

  ['G2:G31', 'J2:J31'].forEach(function (endereco) {
    const intervalo = pessoas.getRange(endereco);
    const valoresAtuais = intervalo.getValues().map(function (linha) {
      return [linha[0] === true];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(valoresAtuais);
  });

  pessoas.getRange('E2:M31').setBackground('#E7E6E6');
  pessoas.getRange('G2:G31').setBackground('#D9EAD3');
  pessoas.getRange('J2:J31').setBackground('#D9EAD3');
  pessoas.getRange('F2:F31').setNumberFormat('R$ #,##0.00');
  pessoas.getRange('I2:I31').setNumberFormat('R$ #,##0.00');
  pessoas.getRange('K2:M31').setNumberFormat('R$ #,##0.00');

  SpreadsheetApp.flush();
  planilha.toast('Controle e pagamentos por simulado configurados.', 'Guia do PAS', 5);
}
