

// ===================== ORQUESTRADOR (rodado em 2026-07-31 pelo Claude) =====================
// Roda em 5 etapas, na planilha "Pagamentos das questoes":
//  1. Cria a aba SSA3 em control_ssa_1_e_2 (onde SSA1/SSA2 SAO reais).
//  2. Preenche o conteudo real (202 itens) na SSA3 de control.
//  3. Cria o espelho IMPORTRANGE "SSA3" aqui em Pagamentos (mesmo padrao de SSA1/SSA2).
//  4. Reescreve a formula de R$ das 6 provas para ler da _CONFIG, em CONTROL
//     (onde as abas de itens sao editaveis de verdade).
//  5. Reconstroi PESSOAS aqui em Pagamentos (que tem sua propria _CONFIG so
//     para a lista de bonus), lendo os itens via os espelhos IMPORTRANGE.

var RUN_CONTROL_SS = null;


function rodarTudoSSA3() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  if (!m) throw new Error('Nao consegui achar o IMPORTRANGE em SSA1!A1 de Pagamentos.');
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);
  RUN_CONTROL_SS = control;

  Logger.log('1/5: criando aba SSA3 em control (' + control.getName() + ')...');
  adicionarAbaSSA3();
  Logger.log('1/5 OK');

  Logger.log('2/5: preenchendo conteudo real em control...');
  preencherConteudoSSA3();
  Logger.log('2/5 OK');

  Logger.log('3/5: criando espelho SSA3 em Pagamentos...');
  var espelho = run_criarEspelhoSSA3_(idControl, control, pagamentos);
  SpreadsheetApp.flush();
  Utilities.sleep(4000);
  Logger.log('3/5 OK: ' + espelho.getName());

  Logger.log('4/5: preco (_CONFIG) e formula de R$ em control...');
  var configControl = j3_configurarPrecos_(control);
  J3_LOTES.forEach(function (lote) {
    j3_atualizarFormulaDeValorDosItens_(control.getSheetByName(lote.aba), configControl);
  });
  Logger.log('4/5 OK');

  Logger.log('5/5: arrumando PESSOAS em Pagamentos...');
  var configPagamentos = j3_configurarPrecos_(pagamentos);
  var pessoas = j3_exigirAba_(pagamentos, J3_ABAS.pessoas);
  J3_LOTES.forEach(function (lote) { j3_exigirAba_(pagamentos, lote.aba); });
  var estado = j3_capturarEstado_(pessoas);
  j3_criarBackup_(pagamentos, pessoas);
  j3_reconstruirPessoas_(pagamentos, pessoas, estado, configPagamentos);
  SpreadsheetApp.flush();
  pagamentos.toast('SSA3 criada em control_ssa_1_e_2, espelhada aqui, e PESSOAS arrumada.', 'SSA 3 - tudo pronto', 10);
  Logger.log('5/5 OK -- TUDO PRONTO.');
}


/** So as etapas 1-3 (aditivas): cria e preenche a SSA3, sem mexer em R$/PESSOAS. */
function rodarApenasCriarEPreencherSSA3() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  if (!m) throw new Error('Nao consegui achar o IMPORTRANGE em SSA1!A1 de Pagamentos.');
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);
  RUN_CONTROL_SS = control;

  Logger.log('1/3: criando aba SSA3 em control (' + control.getName() + ')...');
  adicionarAbaSSA3();
  Logger.log('1/3 OK');

  Logger.log('2/3: preenchendo conteudo real em control...');
  preencherConteudoSSA3();
  Logger.log('2/3 OK');

  Logger.log('3/3: criando espelho SSA3 em Pagamentos...');
  var espelho = run_criarEspelhoSSA3_(idControl, control, pagamentos);
  SpreadsheetApp.flush();
  Logger.log('3/3 OK: ' + espelho.getName() + ' -- pronto para revisao antes da Etapa 4/5 (R$/PESSOAS).');
}


/** So a etapa 4 (R$ em control) + etapa 5 (PESSOAS em Pagamentos); assume 1-3 ja rodadas. */
function rodarApenasPrecoEPessoas() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);

  Logger.log('4/5: preco (_CONFIG) e formula de R$ em control...');
  var configControl = j3_configurarPrecos_(control);
  J3_LOTES.forEach(function (lote) {
    j3_atualizarFormulaDeValorDosItens_(control.getSheetByName(lote.aba), configControl);
  });
  Logger.log('4/5 OK');

  Logger.log('5/5: arrumando PESSOAS em Pagamentos...');
  var configPagamentos = j3_configurarPrecos_(pagamentos);
  var pessoas = j3_exigirAba_(pagamentos, J3_ABAS.pessoas);
  J3_LOTES.forEach(function (lote) { j3_exigirAba_(pagamentos, lote.aba); });
  var estado = j3_capturarEstado_(pessoas);
  j3_criarBackup_(pagamentos, pessoas);
  j3_reconstruirPessoas_(pagamentos, pessoas, estado, configPagamentos);
  SpreadsheetApp.flush();
  pagamentos.toast('R$ (control) e PESSOAS (Pagamentos) arrumados.', 'SSA 3 - Etapa 4/5', 10);
  Logger.log('5/5 OK -- TUDO PRONTO.');
}


function run_criarEspelhoSSA3_(idControl, control, pagamentos) {
  var existente = pagamentos.getSheetByName('SSA3');
  if (existente) return existente;
  var abaControl = control.getSheetByName('SSA3');
  if (!abaControl) throw new Error('Aba SSA3 nao existe em control ainda -- rode adicionarAbaSSA3 primeiro.');
  var letra = j3_letra_(abaControl.getLastColumn());
  var nova = pagamentos.insertSheet('SSA3');
  nova.getRange(1, 1).setFormula('=IMPORTRANGE("' + idControl + '";"SSA3!A:' + letra + '")');
  var ssa2 = pagamentos.getSheetByName('SSA2');
  if (ssa2) {
    try { nova.setTabColor(ssa2.getTabColor()); } catch (e) {}
    pagamentos.setActiveSheet(nova);
    pagamentos.moveActiveSheet(ssa2.getIndex() + 1);
  }
  return nova;
}
