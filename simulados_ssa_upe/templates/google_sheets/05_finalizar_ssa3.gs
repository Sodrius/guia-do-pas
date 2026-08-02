/**
 * ETAPA D1 + FINALIZAÇÃO da aba SSA3.
 *
 * Rode DEPOIS de 02 (cria a aba) e 04 (escreve o conteúdo).
 * Ponto de entrada: finalizarSSA3() — faz, nesta ordem obrigatória:
 *   1. desfazerMesclagensSSA3()   (senão o copyTo do passo 3 lança
 *      "collage qui recoupe partiellement des cellules fusionnées")
 *   2. limparResiduoSSA2NaSSA3()  (o copyTo da SSA2 traz o bloco "RESUMO")
 *   3. formatarAbaSSA3()          (validação/checkbox/zebra/filtro/condicional/
 *                                  cabeçalho e formato das 3 colunas de palavras/wrap)
 *   4. destacarLinhasDeRedacaoSSA3()
 *   5. aplicarBlocosDeTextoSSA3() (1 trio + 1 par consecutivo por prova)
 *   6. auditarCompletudeCamposSSA3()
 *
 * Este arquivo roda a partir da planilha "Pagamentos das questões" e alcança a
 * aba SSA3 na control_ssa_1_e_2 pelo IMPORTRANGE da aba SSA1 (fx3_abaSSA3_).
 */

// ===================== Etapa D1 — blocos de texto compartilhado =====================
// Um trio e, imediatamente depois, um par com novo texto-base em cada prova.
// A nota estrutural já vem do gerador e aparece apenas no primeiro item do bloco.
//
// Não usa merge(): célula mesclada só renderiza o formato da linha de cima (abre vão branco
// na formatação condicional), apaga a borda entre os itens e trava a ordenação. A nota é
// ACRESCENTADA às linhas do bloco e o grupo ganha borda.
var BLOCOS_TEXTO_SSA3 = [
  {itens: ['SSA3V1-Q18I', 'SSA3V1-Q19I', 'SSA3V1-Q20I']},
  {itens: ['SSA3V1-Q21I', 'SSA3V1-Q22I']},
  {itens: ['SSA3V2-Q18I', 'SSA3V2-Q19I', 'SSA3V2-Q20I']},
  {itens: ['SSA3V2-Q21I', 'SSA3V2-Q22I']}
];

var SSA3_ULTIMA_LINHA = 205;  // 1 cabeçalho + 2 provas x 102 linhas

function fx3_abaSSA3_() {
  var pagamentos = SpreadsheetApp.getActive();
  var f = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var idControl = f.match(/IMPORTRANGE\("([^"]+)"/)[1];
  return SpreadsheetApp.openById(idControl).getSheetByName('SSA3');
}

function fx3_mapa_(aba) {
  var cab = aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0];
  function norm(v) {
    return String(v || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }
  var porNome = {};
  cab.forEach(function (h, i) { if (String(h).trim()) porNome[norm(h)] = i + 1; });
  return function (nome) { return porNome[norm(nome)] || 0; };
}

function fx3_linhaPorId_(aba, col) {
  var ultima = aba.getLastRow();
  var ids = aba.getRange(2, col, ultima - 1, 1).getValues();
  var out = {};
  ids.forEach(function (v, i) { if (v[0]) out[String(v[0]).trim()] = i + 2; });
  return out;
}


function aplicarBlocosDeTextoSSA3() {
  var aba = fx3_abaSSA3_();
  var col = fx3_mapa_(aba);
  var cId = col('ID'), cSug = col('LEVE SUGESTÃO do item');
  if (!cId || !cSug) throw new Error('Cabecalho ID ou LEVE SUGESTAO nao encontrado.');
  var linhaPorId = fx3_linhaPorId_(aba, cId);

  // Preserva o texto seletivo do gerador; aqui apenas desfaz mesclagens antigas
  // e desenha a borda que torna cada grupo legível.
  var faixaToda = aba.getRange(2, cSug, SSA3_ULTIMA_LINHA - 1, 1);
  faixaToda.getMergedRanges().forEach(function (r) {
    var nota = r.getValue(); r.breakApart(); r.setValue(nota);
  });
  faixaToda.setBorder(false, false, false, false, false, false);

  var aplicados = [], faltando = [];
  BLOCOS_TEXTO_SSA3.forEach(function (bloco) {
    var linhas = bloco.itens.map(function (id) { return linhaPorId[id]; });
    var ok = linhas.every(function (l, i) { return l && (i === 0 || l === linhas[i - 1] + 1); });
    if (!ok) { faltando.push(bloco.itens.join('+') + ' (linhas ' + linhas.join('/') + ')'); return; }
    var faixa = aba.getRange(linhas[0], cSug, bloco.itens.length, 1);
    faixa.setWrap(true).setVerticalAlignment('top');
    faixa.setBorder(true, true, true, true, null, null, '#666666', SpreadsheetApp.BorderStyle.SOLID_MEDIUM);
    aplicados.push(bloco.itens.join('+'));
  });

  SpreadsheetApp.flush();
  var trios = BLOCOS_TEXTO_SSA3.filter(function (b) { return b.itens.length === 3; }).length;
  Logger.log('Blocos aplicados: ' + aplicados.length + ' (sendo ' + trios + ' de 3 itens)'
    + (faltando.length ? ' | FALTANDO: ' + faltando.join(' ; ') : ' | nenhum faltando'));
}


// ===================== Correções de formatação =====================
// Os defeitos abaixo vêm todos da mesma origem: a aba nasceu de um copyTo da SSA2 (193 linhas)
// e cresceu para 205, e insertRowsAfter/PASTE_FORMAT não levam validação, banding nem filtro.

function formatarAbaSSA3() {
  var aba = fx3_abaSSA3_();
  var col = fx3_mapa_(aba);
  var nCols = aba.getLastColumn();
  var ULT = SSA3_ULTIMA_LINHA;
  var log = [];

  // 1) Linhas novas (194-205) sem validação de dados nem caixas de seleção:
  //    PASTE_FORMAT não carrega validação. Replica a partir de uma linha de item boa.
  var modelo = aba.getRange(2, 1, 1, nCols);
  var destino = aba.getRange(3, 1, ULT - 2, nCols);
  modelo.copyTo(destino, SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  modelo.copyTo(destino, SpreadsheetApp.CopyPasteType.PASTE_DATA_VALIDATION, false);
  log.push('formato+validacao replicados ate a linha ' + ULT);

  // 2) A coluna Criador herda uma validação que rejeita o próprio VLOOKUP (triângulo vermelho).
  var cCriador = col('Criador');
  if (cCriador) {
    aba.getRange(2, cCriador, ULT - 1, 1).clearDataValidations();
    log.push('validacao removida da coluna Criador');
  }

  // 3) Caixas de seleção só onde o valor é mesmo booleano.
  //    "Imagem?" NÃO entra: pelo padrão de docs/DECISOES.md ela recebe FALSE,
  //    TRUE ou o NÚMERO de figuras quando há mais de uma, e checkbox com número
  //    dentro vira triângulo de "dado inválido".
  ['Feito', 'Pronto'].forEach(function (nome) {
    var c = col(nome);
    if (c) aba.getRange(2, c, ULT - 1, 1).insertCheckboxes();
  });
  // "Imagem?" e "2 ou + textos" mostram a QUANTIDADE quando há mais de uma
  // figura/texto, então não podem ser caixa de seleção — checkbox com número
  // dentro vira triângulo de "dado invalido". Ficam centralizadas para o
  // número ler igual à caixinha.
  ['Imagem?', '2 ou + textos'].forEach(function (nome) {
    var c = col(nome);
    if (!c) return;
    aba.getRange(2, c, ULT - 1, 1).removeCheckboxes().clearDataValidations()
      .setHorizontalAlignment('center');
  });
  log.push('checkboxes so em Feito/Pronto; Imagem? e textos aceitam numero');

  // 4) Zebra e filtro pararam na altura antiga da SSA2
  aba.getBandings().forEach(function (b) {
    var r = b.getRange();
    if (r.getLastRow() < ULT || r.getLastColumn() < nCols) {
      b.setRange(aba.getRange(r.getRow(), r.getColumn(),
        ULT - r.getRow() + 1, nCols - r.getColumn() + 1));
    }
  });
  var filtro = aba.getFilter();
  if (filtro && filtro.getRange().getLastRow() < ULT) {
    filtro.remove();
    aba.getRange(1, 1, ULT, nCols).createFilter();
  }
  log.push('zebra e filtro estendidos');

  // 5) Formatação condicional de linha inteira não cobria as colunas criadas na ponta direita
  var regras = aba.getConditionalFormatRules().map(function (regra) {
    var faixas = regra.getRanges().map(function (r) {
      if (r.getColumn() === 1 && r.getRow() <= 2) {
        return aba.getRange(r.getRow(), 1, ULT - r.getRow() + 1, nCols);
      }
      return r;
    });
    return regra.copy().setRanges(faixas).build();
  });
  aba.setConditionalFormatRules(regras);
  log.push('faixa da formatacao condicional ate a coluna ' + nCols);

  // 6) Cabeçalhos longos das 3 colunas novas não cabiam em 95px
  var cPal = col('Palavras (total)');
  if (cPal) {
    aba.getRange(1, cPal, 1, 3).setWrap(true).setVerticalAlignment('middle').setHorizontalAlignment('center');
    aba.setColumnWidth(cPal, 90);
    aba.setColumnWidth(cPal + 1, 105);
    aba.setColumnWidth(cPal + 2, 105);
    if (aba.getRowHeight(1) < 52) aba.setRowHeight(1, 52);
    // 7) formato numérico: essas colunas herdaram o formato de texto de "Matéria"
    aba.getRange(2, cPal, ULT - 1, 1).setNumberFormat('0').setHorizontalAlignment('center');
    aba.getRange(2, cPal + 1, ULT - 1, 1).setNumberFormat('0').setHorizontalAlignment('center');
    aba.getRange(2, cPal + 2, ULT - 1, 1).setNumberFormat('0.0').setHorizontalAlignment('center');
    log.push('cabecalho e formato numerico das 3 colunas de palavras');
  }

  // 8) Texto longo escrito com setValue ficava cortado (sem wrap, altura fixa da SSA2)
  [['Conteúdo planejado', 260], ['LEVE SUGESTÃO do item', 420], ['Obra', 300]].forEach(function (par) {
    var c = col(par[0]);
    if (!c) return;
    aba.getRange(2, c, ULT - 1, 1).setWrap(true).setVerticalAlignment('top');
    aba.setColumnWidth(c, par[1]);
  });
  log.push('wrap e largura nas colunas de texto longo');

  SpreadsheetApp.flush();
  Logger.log(log.join(' | '));
}


function destacarLinhasDeRedacaoSSA3() {
  var aba = fx3_abaSSA3_();
  var col = fx3_mapa_(aba);
  var nCols = aba.getLastColumn();
  var cId = col('ID');
  var naoSeAplica = ['Item do espelho', 'Print do espelho', 'Palavras (total)',
    'Palavras s/ alternativas', 'Média palavras/alternativa', 'Imagem?',
    '2 ou + textos', 'Habilidades BNCC'].map(col).filter(function (c) { return c > 0; });
  var ids = aba.getRange(2, cId, SSA3_ULTIMA_LINHA - 1, 1).getValues();
  var marcadas = [];
  ids.forEach(function (v, i) {
    if (String(v[0]).indexOf('-RED') < 0) return;
    var linha = i + 2;
    aba.getRange(linha, 1, 1, nCols).setFontWeight('bold');
    naoSeAplica.forEach(function (c) {
      aba.getRange(linha, c).clearDataValidations().clearContent().setBackground('#D9D9D9');
    });
    marcadas.push(String(v[0]));
  });
  SpreadsheetApp.flush();
  Logger.log('Linhas de redacao destacadas: ' + marcadas.join(', '));
}


function limparResiduoSSA2NaSSA3() {
  var aba = fx3_abaSSA3_();
  var cab = aba.getRange(1, 1, 1, aba.getMaxColumns()).getDisplayValues()[0];
  var ultimaValida = 0;
  cab.forEach(function (h, i) { if (String(h).trim()) ultimaValida = i + 1; });
  var total = aba.getMaxColumns();
  if (total > ultimaValida) {
    aba.getRange(1, ultimaValida + 1, aba.getMaxRows(), total - ultimaValida).clear();
    Logger.log('Residuo da SSA2 limpo: ' + (total - ultimaValida) + ' colunas depois da ' + ultimaValida
      + ' (era o bloco "RESUMO / SSA 2 V1 / SSA 2 V2" que veio no copyTo).');
  } else {
    Logger.log('Nenhuma coluna residual depois da ' + ultimaValida + '.');
  }
}


function auditarCompletudeCamposSSA3() {
  var aba = fx3_abaSSA3_();
  var col = fx3_mapa_(aba);
  var ultima = aba.getLastRow();
  var dados = aba.getRange(2, 1, ultima - 1, aba.getLastColumn()).getValues();
  var OBRIG = ['ID', 'Prova-espelho', 'Item do espelho', 'Print do espelho', 'Matéria', 'Conteúdo planejado'];
  var faltando = [];
  dados.forEach(function (linha) {
    var id = String(linha[col('ID') - 1] || '').trim();
    if (!id) return;
    var ehRed = id.slice(-3) === 'RED';
    OBRIG.forEach(function (nome) {
      var c = col(nome);
      if (!c) return;
      if (ehRed && (nome === 'Item do espelho' || nome === 'Print do espelho' || nome === 'Conteúdo planejado')) return;
      var v = linha[c - 1];
      if (v === '' || v === null || v === undefined) faltando.push(id + ' -> ' + nome);
    });
  });
  Logger.log(faltando.length
    ? faltando.length + ' vazio(s): ' + faltando.join(' ; ')
    : 'OK: campos obrigatorios preenchidos nas ' + (ultima - 1) + ' linhas.');
}


// Roda, na ordem certa, tudo que conserta a aba SSA3 depois do conteúdo escrito.
// O wrap/altura vem por último porque qualquer copyTo(PASTE_FORMAT) posterior o desfaz.
// Desfaz QUALQUER mesclagem da aba. Precisa rodar antes de formatarAbaSSA3: um
// copyTo que cruze parcialmente uma celula mesclada lanca "Vous ne pouvez pas
// effectuer de collage qui recoupe partiellement des cellules fusionnees".
// Rodadas antigas de aplicarBlocosDeTextoSSA3 usavam merge(); esta limpa o legado.
function desfazerMesclagensSSA3() {
  var aba = fx3_abaSSA3_();
  var faixa = aba.getRange(1, 1, aba.getMaxRows(), aba.getMaxColumns());
  var mescladas = faixa.getMergedRanges();
  mescladas.forEach(function (r) {
    var nota = r.getValue();
    r.breakApart();
    r.setValue(nota);
  });
  SpreadsheetApp.flush();
  Logger.log('Mesclagens desfeitas: ' + mescladas.length);
}


function finalizarSSA3() {
  // 0) reescreve o conteudo: os 204 itens vem do 04 regerado (topicos do manual
  //    2027, angulos de cobranca, contagem de imagem/texto).
  reescreverConteudoSSA3();
  desfazerMesclagensSSA3();
  limparResiduoSSA2NaSSA3();
  formatarAbaSSA3();
  destacarLinhasDeRedacaoSSA3();
  aplicarBlocosDeTextoSSA3();
  auditarCompletudeCamposSSA3();
  SpreadsheetApp.getActive().toast('SSA3 finalizada: residuo limpo, formatacao, redacao, blocos e auditoria.', 'SSA 3', 10);
}
