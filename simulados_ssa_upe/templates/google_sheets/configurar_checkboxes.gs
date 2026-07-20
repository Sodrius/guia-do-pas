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
  const indiceId = cabecalhos.indexOf('ID');
  const indiceEspelho = cabecalhos.indexOf('Prova-espelho');
  const indicePrint = cabecalhos.indexOf('Print do espelho');
  if (indiceId < 0 || indiceEspelho < 0 || indicePrint < 0) {
    throw new Error('As colunas ID, Prova-espelho e Print do espelho são obrigatórias.');
  }
  const numeroLinhasItens = itens.getLastRow() - 1;
  const ids = itens.getRange(2, indiceId + 1, numeroLinhasItens, 1).getValues();
  const espelhos = itens.getRange(2, indiceEspelho + 1, numeroLinhasItens, 1).getValues();
  const prints = itens.getRange(2, indicePrint + 1, numeroLinhasItens, 1).getValues();
  ids.forEach(function (linha, indiceLinha) {
    const id = String(linha[0] || '').replace(/^S([12])-Q/, 'SIM$1-Q');
    linha[0] = id;
    if (id.indexOf('SIM1-') === 0) {
      espelhos[indiceLinha][0] = 'SSA 1 — Processo 2025';
    } else if (id.indexOf('SIM2-') === 0) {
      espelhos[indiceLinha][0] = 'SSA 1 — Processo 2026';
      const nomePrint = String(prints[indiceLinha][0] || '');
      if (nomePrint && !/_ssa1_2026\.png$/i.test(nomePrint)) {
        prints[indiceLinha][0] = '';
      }
    }
  });
  itens.getRange(2, indiceId + 1, numeroLinhasItens, 1).setValues(ids);
  itens.getRange(2, indiceEspelho + 1, numeroLinhasItens, 1).setValues(espelhos);
  itens.getRange(2, indicePrint + 1, numeroLinhasItens, 1).setValues(prints);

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
  const cabecalhosPessoasAtuais = pessoas.getRange(1, 1, 1, pessoas.getLastColumn()).getValues()[0];
  const indiceBonusAtual = cabecalhosPessoasAtuais.indexOf('Haverá bônus?');
  const indicePercentualAtual = cabecalhosPessoasAtuais.indexOf('Percentual do bônus');
  const bonusAtuais = indiceBonusAtual >= 0
    ? pessoas.getRange(2, indiceBonusAtual + 1, 30, 1).getValues()
    : Array(30).fill([false]);
  const percentuaisAtuais = indicePercentualAtual >= 0
    ? pessoas.getRange(2, indicePercentualAtual + 1, 30, 1).getValues()
    : Array(30).fill([0]);

  if (pessoas.getMaxColumns() < 17) {
    pessoas.insertColumnsAfter(pessoas.getMaxColumns(), 17 - pessoas.getMaxColumns());
  }

  pessoas.getRange('E1:Q1').setValues([[
    'Itens feitos S1', 'Valor S1 (R$)', 'Pago S1',
    'Itens feitos S2', 'Valor S2 (R$)', 'Pago S2',
    'Total base (R$)', 'Haverá bônus?', 'Percentual do bônus',
    'Valor bônus (R$)', 'Total com bônus (R$)',
    'Total pago (R$)', 'Saldo a pagar (R$)'
  ]]);

  for (let linha = 2; linha <= 31; linha++) {
    pessoas.getRange(linha, 5).setFormula('=IF(B' + linha + '=\"\",\"\",COUNTIFS(ITENS!$L$2:$L$181,A' + linha + ',ITENS!$A$2:$A$181,\"SIM1-*\",ITENS!$N$2:$N$181,TRUE))');
    pessoas.getRange(linha, 6).setFormula('=IF(B' + linha + '=\"\",\"\",E' + linha + '*30)');
    pessoas.getRange(linha, 8).setFormula('=IF(B' + linha + '=\"\",\"\",COUNTIFS(ITENS!$L$2:$L$181,A' + linha + ',ITENS!$A$2:$A$181,\"SIM2-*\",ITENS!$N$2:$N$181,TRUE))');
    pessoas.getRange(linha, 9).setFormula('=IF(B' + linha + '=\"\",\"\",H' + linha + '*30)');
    pessoas.getRange(linha, 11).setFormula('=IF(B' + linha + '=\"\",\"\",F' + linha + '+I' + linha + ')');
    pessoas.getRange(linha, 14).setFormula('=IF(B' + linha + '=\"\",\"\",IF(L' + linha + ',K' + linha + '*M' + linha + ',0))');
    pessoas.getRange(linha, 15).setFormula('=IF(B' + linha + '=\"\",\"\",K' + linha + '+N' + linha + ')');
    pessoas.getRange(linha, 16).setFormula('=IF(B' + linha + '=\"\",\"\",IF(G' + linha + ',F' + linha + ',0)+IF(J' + linha + ',I' + linha + ',0))');
    pessoas.getRange(linha, 17).setFormula('=IF(B' + linha + '=\"\",\"\",O' + linha + '-P' + linha + ')');
  }

  ['G2:G31', 'J2:J31', 'L2:L31'].forEach(function (endereco) {
    const intervalo = pessoas.getRange(endereco);
    const valoresAtuais = intervalo.getValues().map(function (linha) {
      return [linha[0] === true];
    });
    intervalo.insertCheckboxes();
    intervalo.setValues(valoresAtuais);
  });
  pessoas.getRange('L2:L31').setValues(bonusAtuais.map(function (linha) {
    return [linha[0] === true];
  }));
  pessoas.getRange('M2:M31').setValues(percentuaisAtuais.map(function (linha) {
    const valor = linha[0];
    const texto = String(valor).trim().replace('%', '').replace(',', '.');
    const percentual = typeof valor === 'number' ? valor : Number(texto) / 100;
    return [[0, 0.12, 0.25].indexOf(percentual) >= 0 ? percentual : 0];
  }));
  let configuracao = planilha.getSheetByName('_CONFIG_SSA');
  if (!configuracao) {
    configuracao = planilha.insertSheet('_CONFIG_SSA');
  }
  configuracao.getRange('A1:A3').setValues([[0], [0.12], [0.25]]).setNumberFormat('0%');
  const regraPercentual = SpreadsheetApp.newDataValidation()
    .requireValueInRange(configuracao.getRange('A1:A3'), true)
    .setAllowInvalid(false)
    .build();
  pessoas.getRange('M2:M31').setDataValidation(regraPercentual);
  configuracao.hideSheet();

  pessoas.getRange('E2:Q31').setBackground('#E7E6E6');
  pessoas.getRange('G2:G31').setBackground('#D9EAD3');
  pessoas.getRange('J2:J31').setBackground('#D9EAD3');
  pessoas.getRange('L2:L31').setBackground('#D9EAD3');
  pessoas.getRange('M2:M31').setBackground('#FFF2CC').setNumberFormat('0%');
  pessoas.getRange('F2:F31').setNumberFormat('R$ #,##0.00');
  pessoas.getRange('I2:I31').setNumberFormat('R$ #,##0.00');
  pessoas.getRange('K2:K31').setNumberFormat('R$ #,##0.00');
  pessoas.getRange('N2:Q31').setNumberFormat('R$ #,##0.00');

  SpreadsheetApp.flush();
  planilha.toast('Controle, pagamentos e bônus configurados.', 'Guia do PAS', 5);
}
