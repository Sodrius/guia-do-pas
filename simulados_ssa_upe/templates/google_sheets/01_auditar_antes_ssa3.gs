/**
 * ETAPA J0 — auditoria SOMENTE LEITURA antes de criar SSA3/alterar PESSOAS.
 *
 * Uso:
 *  1. Abra Extensões > Apps Script na planilha "Pagamentos das questões".
 *  2. Cole este arquivo e execute auditarAntesDoSSA3.
 *  3. Copie todas as partes AUDITORIA_SSA3_PARTE_n_do_total do registro de execução.
 *
 * A função não escreve células, não cria abas e não altera formatação. Ela lê o
 * estado vivo de SSA1, SSA2 e PESSOAS: valores, fórmulas, formatos, validações,
 * caixas, mesclagens, larguras, alturas e regras condicionais.
 */

var AUD_SSA3_ABAS = ['SSA1', 'SSA2', 'PESSOAS'];
var AUD_SSA3_TAMANHO_PARTE = 7000;


function auditarAntesDoSSA3() {
  var ss = SpreadsheetApp.getActive();
  var relatorio = {
    tipo: 'auditoria_pre_ssa3_somente_leitura',
    gerado_em: new Date().toISOString(),
    planilha: {
      id: ss.getId(),
      nome: ss.getName(),
      locale: ss.getSpreadsheetLocale(),
      fuso: ss.getSpreadsheetTimeZone(),
      abas: ss.getSheets().map(function (aba) {
        return {nome: aba.getName(), indice: aba.getIndex(), oculta: aba.isSheetHidden()};
      }),
      intervalos_nomeados: ss.getNamedRanges().map(function (nr) {
        return {nome: nr.getName(), intervalo: nr.getRange().getA1Notation(), aba: nr.getRange().getSheet().getName()};
      })
    },
    abas_auditadas: []
  };

  AUD_SSA3_ABAS.forEach(function (nome) {
    var aba = ss.getSheetByName(nome);
    if (!aba) {
      relatorio.abas_auditadas.push({nome: nome, erro: 'ABA_NAO_ENCONTRADA'});
      return;
    }
    relatorio.abas_auditadas.push(aud_ssa3_lerAba_(aba));
  });

  aud_ssa3_logEmPartes_(JSON.stringify(relatorio));
  return relatorio;
}


function aud_ssa3_lerAba_(aba) {
  var ultimaLinha = Math.max(1, aba.getLastRow());
  var ultimaColuna = Math.max(1, aba.getLastColumn());
  var faixa = aba.getRange(1, 1, ultimaLinha, ultimaColuna);
  return {
    nome: aba.getName(),
    id: aba.getSheetId(),
    indice: aba.getIndex(),
    ultima_linha: ultimaLinha,
    ultima_coluna: ultimaColuna,
    max_linhas: aba.getMaxRows(),
    max_colunas: aba.getMaxColumns(),
    linhas_congeladas: aba.getFrozenRows(),
    colunas_congeladas: aba.getFrozenColumns(),
    cor_da_aba: aba.getTabColor(),
    grade_oculta: aba.hasHiddenGridlines(),
    larguras: aud_ssa3_sequencia_(ultimaColuna).map(function (i) { return aba.getColumnWidth(i); }),
    alturas: aud_ssa3_sequencia_(ultimaLinha).map(function (i) { return aba.getRowHeight(i); }),
    linhas_ocultas: aud_ssa3_sequencia_(ultimaLinha).filter(function (i) { return aba.isRowHiddenByUser(i); }),
    colunas_ocultas: aud_ssa3_sequencia_(ultimaColuna).filter(function (i) { return aba.isColumnHiddenByUser(i); }),
    mesclagens: faixa.getMergedRanges().map(function (r) { return r.getA1Notation(); }),
    filtro: aud_ssa3_lerFiltro_(aba),
    bandings: aba.getBandings().map(aud_ssa3_lerBanding_),
    valores: faixa.getValues(),
    exibicao: faixa.getDisplayValues(),
    formulas_a1: faixa.getFormulas(),
    formulas_r1c1: faixa.getFormulasR1C1(),
    formatos_numericos: faixa.getNumberFormats(),
    fundos: faixa.getBackgrounds(),
    cores_fonte: faixa.getFontColors(),
    pesos_fonte: faixa.getFontWeights(),
    alinhamento_horizontal: faixa.getHorizontalAlignments(),
    alinhamento_vertical: faixa.getVerticalAlignments(),
    quebras: faixa.getWrapStrategies().map(function (linha) {
      return linha.map(function (v) { return String(v); });
    }),
    notas: faixa.getNotes(),
    validacoes: aud_ssa3_lerValidacoes_(faixa.getDataValidations()),
    regras_condicionais: aba.getConditionalFormatRules().map(aud_ssa3_lerRegraCondicional_)
  };
}


function aud_ssa3_lerFiltro_(aba) {
  var filtro = aba.getFilter();
  if (!filtro) return null;
  var faixa = filtro.getRange();
  var criterios = {};
  for (var coluna = faixa.getColumn(); coluna <= faixa.getLastColumn(); coluna++) {
    var criterio = filtro.getColumnFilterCriteria(coluna);
    if (criterio) criterios[coluna] = aud_ssa3_criterio_(criterio);
  }
  return {intervalo: faixa.getA1Notation(), criterios: criterios};
}


function aud_ssa3_lerBanding_(banding) {
  return {
    intervalo: banding.getRange().getA1Notation(),
    primeira_linha: banding.getFirstRowColor(),
    segunda_linha: banding.getSecondRowColor(),
    cabecalho: banding.getHeaderRowColor(),
    rodape: banding.getFooterRowColor()
  };
}


function aud_ssa3_lerValidacoes_(matriz) {
  return matriz.map(function (linha) {
    return linha.map(function (validacao) {
      if (!validacao) return null;
      return {
        criterio: String(validacao.getCriteriaType()),
        argumentos: aud_ssa3_serializar_(validacao.getCriteriaValues()),
        permite_invalido: validacao.getAllowInvalid(),
        ajuda: validacao.getHelpText()
      };
    });
  });
}


function aud_ssa3_lerRegraCondicional_(regra) {
  var booleana = regra.getBooleanCondition();
  var gradiente = regra.getGradientCondition();
  return {
    intervalos: regra.getRanges().map(function (r) { return r.getA1Notation(); }),
    booleana: booleana ? {
      criterio: String(booleana.getCriteriaType()),
      argumentos: aud_ssa3_serializar_(booleana.getCriteriaValues()),
      fundo: booleana.getBackground(),
      fonte: booleana.getFontColor(),
      negrito: booleana.getBold(),
      italico: booleana.getItalic(),
      tachado: booleana.getStrikethrough(),
      sublinhado: booleana.getUnderline()
    } : null,
    gradiente: gradiente ? {
      minimo: {cor: gradiente.getMinColor(), tipo: String(gradiente.getMinType()), valor: gradiente.getMinValue()},
      meio: {cor: gradiente.getMidColor(), tipo: String(gradiente.getMidType()), valor: gradiente.getMidValue()},
      maximo: {cor: gradiente.getMaxColor(), tipo: String(gradiente.getMaxType()), valor: gradiente.getMaxValue()}
    } : null
  };
}


function aud_ssa3_criterio_(criterio) {
  return {
    tipo: String(criterio.getCriteriaType()),
    valores: aud_ssa3_serializar_(criterio.getCriteriaValues()),
    valores_ocultos: criterio.getHiddenValues ? criterio.getHiddenValues() : []
  };
}


function aud_ssa3_serializar_(valor) {
  if (valor === null || valor === undefined) return valor;
  if (Array.isArray(valor)) return valor.map(aud_ssa3_serializar_);
  if (valor instanceof Date) return valor.toISOString();
  if (valor.getA1Notation && valor.getSheet) {
    return {aba: valor.getSheet().getName(), intervalo: valor.getA1Notation()};
  }
  if (typeof valor === 'object') return String(valor);
  return valor;
}


function aud_ssa3_sequencia_(quantidade) {
  var itens = [];
  for (var i = 1; i <= quantidade; i++) itens.push(i);
  return itens;
}


function aud_ssa3_logEmPartes_(texto) {
  var total = Math.ceil(texto.length / AUD_SSA3_TAMANHO_PARTE);
  for (var i = 0; i < total; i++) {
    var parte = texto.slice(i * AUD_SSA3_TAMANHO_PARTE, (i + 1) * AUD_SSA3_TAMANHO_PARTE);
    console.log('AUDITORIA_SSA3_PARTE_' + (i + 1) + '_DE_' + total + '\n' + parte);
  }
}
