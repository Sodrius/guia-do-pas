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

  const intervalos = ['O2:O181', 'Q2:Q181', 'T2:T181'];

  intervalos.forEach(function (endereco) {
    const intervalo = itens.getRange(endereco);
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
