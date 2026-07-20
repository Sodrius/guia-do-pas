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

  const cabecalhos = itens.getRange(1, 1, 1, itens.getLastColumn()).getValues()[0];
  ['Feito', 'Revisado', 'Pago'].forEach(function (titulo) {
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

  SpreadsheetApp.flush();
  planilha.toast('Checkboxes configurados nas colunas Feito, Revisado e Pago.', 'Guia do PAS', 5);
}
