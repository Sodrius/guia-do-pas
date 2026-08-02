/**
 * ETAPA J — reorganiza PESSOAS, preços e o bloco de revisão.
 *
 * ORDEM OBRIGATÓRIA:
 *  1. Execute auditarAntesDoSSA3 (arquivo 01) e guarde o JSON do registro.
 *  2. Execute adicionarAbaSSA3 (arquivo 02).
 *  3. Depois de conferir a auditoria, mude J3_AUDITORIA_CONFIRMADA para true.
 *  4. Execute arrumarPessoasERevisaoSSA3.
 *
 * A função cria PESSOAS_BACKUP_PRE_SSA3 uma única vez, preserva os dados
 * manuais por cabeçalho/nome, usa fórmulas sobre o R$ real das abas de itens e
 * pode ser executada novamente sem duplicar blocos.
 */

var J3_AUDITORIA_CONFIRMADA = false;
var J3_ABAS = {ssa1: 'SSA1', ssa2: 'SSA2', ssa3: 'SSA3', pessoas: 'PESSOAS'};
var J3_PRIMEIRA_PESSOA = 2;
var J3_ULTIMA_PESSOA = 31;
var J3_LINHA_TOTAIS = 33;
var J3_COR_AMARELO = '#FFF2CC';
var J3_COR_VERDE = '#D9EAD3';
var J3_COR_CINZA = '#E7E6E6';
var J3_COR_TOTAL = '#D9D9D9';
var J3_COR_CABECALHO = '#4F81BD';
var J3_DINHEIRO = 'R$ #,##0.00';

var J3_LOTES = [
  {rotulo: 'SSA1 V1', aba: 'SSA1', prefixo: 'SIM1', chave: 'SIM1'},
  {rotulo: 'SSA1 V2', aba: 'SSA1', prefixo: 'SIM2', chave: 'SIM2'},
  {rotulo: 'SSA2 V1', aba: 'SSA2', prefixo: 'SSA2V1', chave: 'SSA2V1'},
  {rotulo: 'SSA2 V2', aba: 'SSA2', prefixo: 'SSA2V2', chave: 'SSA2V2'},
  {rotulo: 'SSA3 V1', aba: 'SSA3', prefixo: 'SSA3V1', chave: 'SSA3V1'},
  {rotulo: 'SSA3 V2', aba: 'SSA3', prefixo: 'SSA3V2', chave: 'SSA3V2'}
];


function arrumarPessoasERevisaoSSA3() {
  if (!J3_AUDITORIA_CONFIRMADA) {
    throw new Error('Pare: execute e confira 01_auditar_antes_ssa3.gs; depois mude J3_AUDITORIA_CONFIRMADA para true.');
  }
  var ss = SpreadsheetApp.getActive();
  var pessoas = j3_exigirAba_(ss, J3_ABAS.pessoas);
  J3_LOTES.forEach(function (lote) { j3_exigirAba_(ss, lote.aba); });

  var estado = j3_capturarEstado_(pessoas);
  j3_criarBackup_(ss, pessoas);
  var config = j3_configurarPrecos_(ss);
  J3_LOTES.forEach(function (lote) {
    j3_atualizarFormulaDeValorDosItens_(ss.getSheetByName(lote.aba), config);
  });
  j3_reconstruirPessoas_(ss, pessoas, estado, config);
  SpreadsheetApp.flush();
  ss.toast('PESSOAS, _CONFIG, revisão e fechamento atualizados.', 'SSA 3 — Etapa J', 10);
}


function j3_criarBackup_(ss, pessoas) {
  if (ss.getSheetByName('PESSOAS_BACKUP_PRE_SSA3')) return;
  pessoas.copyTo(ss).setName('PESSOAS_BACKUP_PRE_SSA3').hideSheet();
}


function j3_configurarPrecos_(ss) {
  var config = ss.getSheetByName('_CONFIG') || ss.insertSheet('_CONFIG');
  config.showSheet();
  config.clear();
  var dados = [
    ['Chave', 'Valor (R$)', 'Descrição'],
    ['SIM1', 30, 'SSA1 V1 — item objetivo'],
    ['SIM2', 30, 'SSA1 V2 — item objetivo'],
    ['SSA2V1', 30, 'SSA2 V1 — item objetivo'],
    ['SSA2V2', 30, 'SSA2 V2 — item objetivo'],
    ['SSA3V1', 30, 'SSA3 V1 — item objetivo'],
    ['SSA3V2', 30, 'SSA3 V2 — item objetivo'],
    ['REDAÇÃO', 50, 'Linha de redação'],
    ['', '', ''],
    ['Percentuais de bônus', '', ''],
    [0, '', ''],
    [0.08, '', ''],
    [0.12, '', ''],
    [0.25, '', '']
  ];
  config.getRange(1, 1, dados.length, 3).setValues(dados);
  config.getRange('A1:C1').setBackground(J3_COR_CABECALHO).setFontColor('#FFFFFF').setFontWeight('bold');
  config.getRange('A10:C10').setBackground(J3_COR_CABECALHO).setFontColor('#FFFFFF').setFontWeight('bold');
  config.getRange('B2:B8').setNumberFormat(J3_DINHEIRO).setBackground(J3_COR_AMARELO);
  config.getRange('A11:A14').setNumberFormat('0%').setBackground(J3_COR_AMARELO);
  config.setFrozenRows(1);
  config.setColumnWidth(1, 145);
  config.setColumnWidth(2, 110);
  config.setColumnWidth(3, 245);
  config.hideSheet();
  return config;
}


function j3_atualizarFormulaDeValorDosItens_(aba, config) {
  var cab = j3_cabecalhos_(aba);
  var cId = j3_coluna_(cab, ['ID']);
  var cMateria = j3_coluna_(cab, ['Matéria', 'Materia']);
  var cFeito = j3_coluna_(cab, ['Feito']);
  var cValor = j3_coluna_(cab, ['R$', 'Valor (R$)']);
  if (!cId || !cMateria || !cFeito || !cValor) {
    throw new Error('Cabeçalhos insuficientes em ' + aba.getName() + ': ' + JSON.stringify(cab));
  }
  var ultima = Math.max(2, aba.getLastRow());
  var formulas = [];
  for (var linha = 2; linha <= ultima; linha++) {
    var id = j3_letra_(cId) + linha;
    var materia = j3_letra_(cMateria) + linha;
    var feito = j3_letra_(cFeito) + linha;
    var formula = '=IF(' + feito + ';IF(' + materia + '="Redação";' +
      'VLOOKUP("REDAÇÃO";\'_CONFIG\'!$A$2:$B$8;2;FALSE);' +
      'IFERROR(VLOOKUP(IFERROR(REGEXEXTRACT(' + id + ';"^(SIM1|SIM2|SSA2V1|SSA2V2|SSA3V1|SSA3V2)");"");' +
      '\'_CONFIG\'!$A$2:$B$8;2;FALSE);0));0)';
    formulas.push([formula]);
  }
  aba.getRange(2, cValor, formulas.length, 1)
    .clearDataValidations()
    .setFormulas(formulas)
    .setNumberFormat(J3_DINHEIRO)
    .setBackground(J3_COR_CINZA);
}


function j3_capturarEstado_(pessoas) {
  var valores = pessoas.getDataRange().getValues();
  var formulas = pessoas.getDataRange().getFormulas();
  var cab = valores.length ? valores[0].map(String) : [];
  var pessoasPorNumero = {};
  for (var linha = 1; linha < Math.min(valores.length, J3_ULTIMA_PESSOA); linha++) {
    var numero = valores[linha][j3_coluna_(cab, ['Nº', 'No', 'Número']) - 1];
    var nome = valores[linha][j3_coluna_(cab, ['Nome']) - 1];
    if (numero === '' && nome === '') continue;
    var registro = {numero: numero, nome: nome};
    registro.contato = j3_valorPorCab_(valores[linha], cab, ['Contato']);
    registro.tipoChave = j3_valorPorCab_(valores[linha], cab, ['Tipo de chave']);
    registro.chave = j3_valorPorCab_(valores[linha], cab, ['Chave/forma de pagamento', 'Chave de pagamento']);
    registro.temBonus = j3_valorPorCab_(valores[linha], cab, ['Haverá bônus?', 'Havera bonus?']);
    registro.percentual = j3_valorPorCab_(valores[linha], cab, ['Percentual do bônus', 'Percentual do bonus']);
    registro.ajuste = j3_valorPorCab_(valores[linha], cab, ['Ajuste manual (R$)']);
    registro.motivo = j3_valorPorCab_(valores[linha], cab, ['Motivo', 'Motivo do ajuste']);
    registro.pagos = {};
    registro.datas = {};
    J3_LOTES.forEach(function (lote) {
      registro.pagos[lote.rotulo] = j3_valorPorCab_(valores[linha], cab, ['Pago ' + lote.rotulo]);
      registro.datas[lote.rotulo] = j3_valorPorCab_(valores[linha], cab, ['Data pgto ' + lote.rotulo]);
    });

    var cBonus = j3_coluna_(cab, ['Valor bônus', 'Valor bônus (R$)', 'Valor bonus']);
    if (cBonus && !formulas[linha][cBonus - 1]) {
      var legado = Number(valores[linha][cBonus - 1]) || 0;
      if (legado !== 0 && !registro.ajuste) {
        registro.ajuste = legado;
        registro.motivo = 'Migrado do Valor bônus manual legado em 31/07/2026; confirmar motivo.';
      }
    }
    pessoasPorNumero[String(numero)] = registro;
  }
  return {pessoas: pessoasPorNumero, revisores: j3_capturarRevisores_(valores)};
}


function j3_capturarRevisores_(valores) {
  var result = {};
  var headerRow = -1;
  for (var i = 0; i < valores.length; i++) {
    if (j3_normalizar_(valores[i][0]) === 'revisoes') { headerRow = i; break; }
  }
  if (headerRow < 0) return result;
  for (var r = headerRow + 1; r < valores.length; r++) {
    var nome = valores[r][0];
    if (j3_normalizar_(nome) === 'totais') break;
    if (!nome) continue;
    result[j3_normalizar_(nome)] = {
      nome: nome,
      valor: valores[r][1],
      caixas: valores[r].slice(2, 14),
      jaPago: valores[r][15]
    };
  }
  return result;
}


function j3_reconstruirPessoas_(ss, pessoas, estado, config) {
  pessoas.getRange(1, 1, pessoas.getMaxRows(), pessoas.getMaxColumns()).breakApart();
  pessoas.clear();
  pessoas.clearConditionalFormatRules();

  var cab = ['Nº', 'Nome', 'Contato', 'Tipo de chave', 'Chave/forma de pagamento'];
  J3_LOTES.forEach(function (lote) {
    cab.push('Itens feitos ' + lote.rotulo);
    cab.push('Valor ' + lote.rotulo + ' (R$)');
    cab.push('Pago ' + lote.rotulo);
    cab.push('Data pgto ' + lote.rotulo);
  });
  cab = cab.concat([
    'Total base (R$)', 'Haverá bônus?', 'Percentual do bônus', 'Valor bônus (R$)',
    'Ajuste manual (R$)', 'Motivo', 'Total criação (R$)', 'Total pago (R$)', 'Saldo criação (R$)'
  ]);
  j3_garantirTamanho_(pessoas, 55, cab.length);
  pessoas.getRange(1, 1, 1, cab.length).setValues([cab]);

  var porLinha = [];
  var registros = Object.keys(estado.pessoas).map(function (k) { return estado.pessoas[k]; });
  registros.sort(function (a, b) { return Number(a.numero) - Number(b.numero); });
  for (var i = 0; i < J3_ULTIMA_PESSOA - J3_PRIMEIRA_PESSOA + 1; i++) {
    var reg = registros[i] || {};
    var linha = [reg.numero || '', reg.nome || '', reg.contato || '', reg.tipoChave || '', reg.chave || ''];
    J3_LOTES.forEach(function (lote) {
      linha.push('');
      linha.push('');
      linha.push(reg.pagos ? (reg.pagos[lote.rotulo] || '') : '');
      linha.push(reg.datas ? (reg.datas[lote.rotulo] || '') : '');
    });
    linha = linha.concat([
      '', reg.temBonus || false, reg.percentual === '' || reg.percentual === undefined ? 0 : reg.percentual,
      '', reg.ajuste || '', reg.motivo || '', '', '', ''
    ]);
    porLinha.push(linha);
  }
  pessoas.getRange(J3_PRIMEIRA_PESSOA, 1, porLinha.length, cab.length).setValues(porLinha);

  var mapa = j3_mapaCabecalho_(cab);
  var formulaCols = [];
  for (var linhaN = J3_PRIMEIRA_PESSOA; linhaN <= J3_ULTIMA_PESSOA; linhaN++) {
    var valorCols = [];
    J3_LOTES.forEach(function (lote) {
      var info = j3_infoAbaItens_(ss.getSheetByName(lote.aba));
      var qtd = '=IF($B' + linhaN + '="";"";COUNTIFS(' + info.refCriador + ';$A' + linhaN + ';' +
        info.refFeito + ';TRUE;' + info.refId + ';"' + lote.prefixo + '-*"))';
      var valor = '=IF($B' + linhaN + '="";"";SUMIFS(' + info.refValor + ';' + info.refCriador + ';$A' + linhaN + ';' +
        info.refId + ';"' + lote.prefixo + '-*"))';
      pessoas.getRange(linhaN, mapa['Itens feitos ' + lote.rotulo]).setFormula(qtd);
      pessoas.getRange(linhaN, mapa['Valor ' + lote.rotulo + ' (R$)']).setFormula(valor);
      valorCols.push(j3_letra_(mapa['Valor ' + lote.rotulo + ' (R$)']) + linhaN);
    });
    var cTotalBase = mapa['Total base (R$)'];
    var cTemBonus = mapa['Haverá bônus?'];
    var cPercentual = mapa['Percentual do bônus'];
    var cValorBonus = mapa['Valor bônus (R$)'];
    var cAjuste = mapa['Ajuste manual (R$)'];
    var cTotalCriacao = mapa['Total criação (R$)'];
    var cTotalPago = mapa['Total pago (R$)'];
    var cSaldo = mapa['Saldo criação (R$)'];
    pessoas.getRange(linhaN, cTotalBase).setFormula('=IF($B' + linhaN + '="";"";SUM(' + valorCols.join(';') + '))');
    pessoas.getRange(linhaN, cValorBonus).setFormula('=IF($B' + linhaN + '="";"";IF(' + j3_letra_(cTemBonus) + linhaN + ';' + j3_letra_(cTotalBase) + linhaN + '*' + j3_letra_(cPercentual) + linhaN + ';0))');
    pessoas.getRange(linhaN, cTotalCriacao).setFormula('=IF($B' + linhaN + '="";"";' + j3_letra_(cTotalBase) + linhaN + '+' + j3_letra_(cValorBonus) + linhaN + '+IFERROR(' + j3_letra_(cAjuste) + linhaN + ';0))');
    var pagos = J3_LOTES.map(function (lote) {
      return 'IF(' + j3_letra_(mapa['Pago ' + lote.rotulo]) + linhaN + ';' +
        j3_letra_(mapa['Valor ' + lote.rotulo + ' (R$)']) + linhaN + ';0)';
    });
    pessoas.getRange(linhaN, cTotalPago).setFormula('=IF($B' + linhaN + '="";"";' + pagos.join('+') + ')');
    pessoas.getRange(linhaN, cSaldo).setFormula('=IF($B' + linhaN + '="";"";' + j3_letra_(cTotalCriacao) + linhaN + '-' + j3_letra_(cTotalPago) + linhaN + ')');
  }

  j3_formatarPessoas_(pessoas, cab, mapa, config);
  j3_escreverTotais_(pessoas, cab, mapa);
  var revisao = j3_escreverRevisao_(pessoas, estado.revisores);
  j3_escreverFechamento_(pessoas, mapa, revisao);
  pessoas.setFrozenRows(1);
  pessoas.setFrozenColumns(2);
}


function j3_formatarPessoas_(pessoas, cab, mapa, config) {
  pessoas.getRange(1, 1, 1, cab.length)
    .setBackground(J3_COR_CABECALHO).setFontColor('#FFFFFF').setFontWeight('bold')
    .setWrap(true).setVerticalAlignment('middle');
  pessoas.setRowHeight(1, 42);
  pessoas.getRange(2, 1, 30, 5).setBackground(J3_COR_AMARELO);
  J3_LOTES.forEach(function (lote) {
    pessoas.getRange(2, mapa['Itens feitos ' + lote.rotulo], 30, 2).setBackground(J3_COR_CINZA);
    pessoas.getRange(2, mapa['Pago ' + lote.rotulo], 30, 1).insertCheckboxes().setBackground(J3_COR_VERDE);
    pessoas.getRange(2, mapa['Data pgto ' + lote.rotulo], 30, 1).setBackground(J3_COR_AMARELO).setNumberFormat('dd/mm/yyyy');
  });
  ['Total base (R$)', 'Valor bônus (R$)', 'Total criação (R$)', 'Total pago (R$)', 'Saldo criação (R$)'].forEach(function (h) {
    pessoas.getRange(2, mapa[h], 30, 1).setBackground(J3_COR_CINZA);
  });
  ['Haverá bônus?'].forEach(function (h) {
    pessoas.getRange(2, mapa[h], 30, 1).insertCheckboxes().setBackground(J3_COR_VERDE);
  });
  ['Percentual do bônus', 'Ajuste manual (R$)', 'Motivo'].forEach(function (h) {
    pessoas.getRange(2, mapa[h], 30, 1).setBackground(J3_COR_AMARELO);
  });
  var tipoRegra = SpreadsheetApp.newDataValidation().requireValueInList(['CPF', 'Telefone', 'E-mail', 'Aleatória'], true).setAllowInvalid(false).build();
  pessoas.getRange(2, mapa['Tipo de chave'], 30, 1).setDataValidation(tipoRegra);
  var bonusRegra = SpreadsheetApp.newDataValidation().requireValueInRange(config.getRange('A11:A14'), true).setAllowInvalid(false).build();
  pessoas.getRange(2, mapa['Percentual do bônus'], 30, 1).setDataValidation(bonusRegra).setNumberFormat('0%');
  pessoas.getRange(2, 1, 30, 1).setNumberFormat('0');

  cab.forEach(function (h, idx) {
    if (h.indexOf('(R$)') >= 0) pessoas.getRange(2, idx + 1, 32, 1).setNumberFormat(J3_DINHEIRO);
  });
  var keyColumn = j3_letra_(mapa['Chave/forma de pagamento']);
  var totalColumn = j3_letra_(mapa['Total criação (R$)']);
  var regra = SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=AND($' + keyColumn + '2="";$' + totalColumn + '2>0)')
    .setBackground('#FFD966')
    .setRanges([pessoas.getRange(2, mapa['Chave/forma de pagamento'], 30, 1)])
    .build();
  pessoas.setConditionalFormatRules([regra]);

  var larguras = {1: 55, 2: 180, 3: 160, 4: 105, 5: 210};
  Object.keys(larguras).forEach(function (c) { pessoas.setColumnWidth(Number(c), larguras[c]); });
  for (var col = 6; col <= cab.length; col++) pessoas.setColumnWidth(col, cab[col - 1].indexOf('Data') === 0 ? 100 : 115);
}


function j3_escreverTotais_(pessoas, cab, mapa) {
  pessoas.getRange(J3_LINHA_TOTAIS, 1, 1, cab.length).setBackground(J3_COR_TOTAL).setFontWeight('bold');
  pessoas.getRange(J3_LINHA_TOTAIS, 1).setValue('TOTAIS');
  cab.forEach(function (h, i) {
    if (h.indexOf('Itens feitos ') === 0 || h.indexOf('Valor ') === 0 ||
        ['Total base (R$)', 'Ajuste manual (R$)', 'Total criação (R$)', 'Total pago (R$)', 'Saldo criação (R$)'].indexOf(h) >= 0) {
      var letra = j3_letra_(i + 1);
      pessoas.getRange(J3_LINHA_TOTAIS, i + 1).setFormula('=SUM(' + letra + '2:' + letra + '31)');
    }
  });
}


function j3_escreverRevisao_(pessoas, revisoresLegados) {
  var linhaCab = 36;
  var vagasRevisores = 10;
  var cab = ['Revisões', 'Valor pagamento por parte (R$)'];
  J3_LOTES.forEach(function (lote) { cab.push(lote.rotulo + ' · Dia 1'); cab.push(lote.rotulo + ' · Dia 2'); });
  cab = cab.concat(['Total revisão (R$)', 'Já pago (R$)', 'Saldo (R$)']);
  pessoas.getRange(linhaCab, 1, 1, cab.length).setValues([cab])
    .setBackground(J3_COR_CABECALHO).setFontColor('#FFFFFF').setFontWeight('bold').setWrap(true);
  var defaults = [
    {nome: 'Raquel', valor: 300},
    {nome: 'Augusto', valor: 150}
  ];
  Object.keys(revisoresLegados).forEach(function (chave) {
    if (chave !== j3_normalizar_('Raquel') && chave !== j3_normalizar_('Augusto')) {
      defaults.push({nome: revisoresLegados[chave].nome, valor: revisoresLegados[chave].valor});
    }
  });
  for (var index = 0; index < vagasRevisores; index++) {
    var padrao = defaults[index] || {nome: '', valor: ''};
    var linha = linhaCab + 1 + index;
    var legado = revisoresLegados[j3_normalizar_(padrao.nome)] || {};
    pessoas.getRange(linha, 1).setValue(legado.nome || padrao.nome).setBackground(J3_COR_AMARELO);
    pessoas.getRange(linha, 2).setValue(legado.valor || padrao.valor).setBackground(J3_COR_AMARELO).setNumberFormat(J3_DINHEIRO);
    var caixas = legado.caixas && legado.caixas.length === 12 ? legado.caixas : new Array(12).fill(false);
    pessoas.getRange(linha, 3, 1, 12).setValues([caixas]).insertCheckboxes().setBackground(J3_COR_VERDE);
    pessoas.getRange(linha, 15).setFormula('=IF(A' + linha + '="";"";B' + linha + '*COUNTIF(C' + linha + ':N' + linha + ';TRUE))').setBackground(J3_COR_CINZA).setNumberFormat(J3_DINHEIRO);
    pessoas.getRange(linha, 16).setValue(legado.jaPago || '').setBackground(J3_COR_AMARELO).setNumberFormat(J3_DINHEIRO);
    pessoas.getRange(linha, 17).setFormula('=IF(A' + linha + '="";"";O' + linha + '-IFERROR(P' + linha + ';0))').setBackground(J3_COR_CINZA).setNumberFormat(J3_DINHEIRO);
  }
  var totalRow = linhaCab + 1 + vagasRevisores;
  pessoas.getRange(totalRow, 1, 1, cab.length).setBackground(J3_COR_TOTAL).setFontWeight('bold');
  pessoas.getRange(totalRow, 1).setValue('TOTAIS');
  [15, 16, 17].forEach(function (col) {
    var letra = j3_letra_(col);
    pessoas.getRange(totalRow, col).setFormula('=SUM(' + letra + (linhaCab + 1) + ':' + letra + (linhaCab + vagasRevisores) + ')').setNumberFormat(J3_DINHEIRO);
  });
  for (var c = 1; c <= cab.length; c++) pessoas.setColumnWidth(c, Math.max(pessoas.getColumnWidth(c), c >= 3 && c <= 14 ? 105 : 115));
  return {cabecalho: linhaCab, primeira: linhaCab + 1, ultima: linhaCab + vagasRevisores, totais: totalRow};
}


function j3_escreverFechamento_(pessoas, mapa, revisao) {
  var linhaCab = revisao.totais + 3;
  pessoas.getRange(linhaCab, 1, 1, 4).setValues([['Simulado', 'Criação (R$)', 'Revisão (R$)', 'Total (R$)']])
    .setBackground(J3_COR_CABECALHO).setFontColor('#FFFFFF').setFontWeight('bold');
  J3_LOTES.forEach(function (lote, index) {
    var linha = linhaCab + 1 + index;
    var valorCol = j3_letra_(mapa['Valor ' + lote.rotulo + ' (R$)']);
    var caixa1 = j3_letra_(3 + index * 2);
    var caixa2 = j3_letra_(4 + index * 2);
    pessoas.getRange(linha, 1).setValue(lote.rotulo);
    pessoas.getRange(linha, 2).setFormula('=' + valorCol + J3_LINHA_TOTAIS);
    pessoas.getRange(linha, 3).setFormula('=SUMPRODUCT($B$' + revisao.primeira + ':$B$' + revisao.ultima + ';N($' + caixa1 + '$' + revisao.primeira + ':$' + caixa1 + '$' + revisao.ultima + '))+SUMPRODUCT($B$' + revisao.primeira + ':$B$' + revisao.ultima + ';N($' + caixa2 + '$' + revisao.primeira + ':$' + caixa2 + '$' + revisao.ultima + '))');
    pessoas.getRange(linha, 4).setFormula('=B' + linha + '+C' + linha);
  });
  var linhaTotal = linhaCab + 7;
  pessoas.getRange(linhaTotal, 1, 1, 4).setBackground(J3_COR_TOTAL).setFontWeight('bold');
  pessoas.getRange(linhaTotal, 1).setValue('TOTAIS POR SIMULADO');
  ['B', 'C', 'D'].forEach(function (letra, index) {
    pessoas.getRange(linhaTotal, index + 2).setFormula('=SUM(' + letra + (linhaCab + 1) + ':' + letra + (linhaCab + 6) + ')');
  });
  pessoas.getRange(linhaCab + 1, 2, 7, 3).setNumberFormat(J3_DINHEIRO);

  var geral = linhaTotal + 3;
  var linhas = [
    ['Total criação base (R$)', '=' + j3_letra_(mapa['Total base (R$)']) + J3_LINHA_TOTAIS],
    ['Total bônus (R$)', '=' + j3_letra_(mapa['Valor bônus (R$)']) + J3_LINHA_TOTAIS],
    ['Total ajustes manuais (R$)', '=' + j3_letra_(mapa['Ajuste manual (R$)']) + J3_LINHA_TOTAIS],
    ['Total revisão (R$)', '=O' + revisao.totais],
    ['TOTAL GERAL (R$)', '=SUM(B' + geral + ':B' + (geral + 3) + ')']
  ];
  pessoas.getRange(geral, 1, linhas.length, 2).setValues(linhas);
  linhas.forEach(function (_, index) { pessoas.getRange(geral + index, 2).setFormula(linhas[index][1]); });
  pessoas.getRange(geral, 2, linhas.length, 1).setNumberFormat(J3_DINHEIRO).setBackground(J3_COR_CINZA);
  pessoas.getRange(geral + 4, 1, 1, 2).setBackground(J3_COR_TOTAL).setFontWeight('bold');
}


function j3_infoAbaItens_(aba) {
  var cab = j3_cabecalhos_(aba);
  var ultima = Math.max(2, aba.getLastRow());
  var ref = j3_refAba_(aba);
  function intervalo(col) { var l = j3_letra_(col); return ref + '!$' + l + '$2:$' + l + '$' + ultima; }
  return {
    refId: intervalo(j3_coluna_(cab, ['ID'])),
    refCriador: intervalo(j3_coluna_(cab, ['Nº do criador', 'No do criador'])),
    refFeito: intervalo(j3_coluna_(cab, ['Feito'])),
    refValor: intervalo(j3_coluna_(cab, ['R$', 'Valor (R$)']))
  };
}


function j3_cabecalhos_(aba) {
  return aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0].map(function (v) { return String(v).trim(); });
}


function j3_mapaCabecalho_(cab) {
  var mapa = {};
  cab.forEach(function (h, i) { mapa[h] = i + 1; });
  return mapa;
}


function j3_coluna_(cab, nomes) {
  var normalizados = nomes.map(j3_normalizar_);
  for (var i = 0; i < cab.length; i++) if (normalizados.indexOf(j3_normalizar_(cab[i])) >= 0) return i + 1;
  return 0;
}


function j3_valorPorCab_(linha, cab, nomes) {
  var coluna = j3_coluna_(cab, nomes);
  return coluna ? linha[coluna - 1] : '';
}


function j3_normalizar_(valor) {
  return String(valor || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}


function j3_exigirAba_(ss, nome) {
  var aba = ss.getSheetByName(nome);
  if (!aba) throw new Error('Aba obrigatória não encontrada: ' + nome + '. Abas: ' + ss.getSheets().map(function (s) { return s.getName(); }).join(', '));
  return aba;
}


function j3_garantirTamanho_(aba, linhas, colunas) {
  if (aba.getMaxRows() < linhas) aba.insertRowsAfter(aba.getMaxRows(), linhas - aba.getMaxRows());
  if (aba.getMaxColumns() < colunas) aba.insertColumnsAfter(aba.getMaxColumns(), colunas - aba.getMaxColumns());
}


function j3_refAba_(aba) {
  return "'" + aba.getName().replace(/'/g, "''") + "'";
}


function j3_letra_(indice) {
  var saida = '';
  while (indice > 0) {
    var resto = (indice - 1) % 26;
    saida = String.fromCharCode(65 + resto) + saida;
    indice = Math.floor((indice - 1) / 26);
  }
  return saida;
}
