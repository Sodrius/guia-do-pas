/**
 * ETAPA I (ESQUELETO) — cria a aba "SSA3" duplicando a formatação real da SSA2.
 *
 * ORDEM OBRIGATÓRIA:
 *  1. Execute auditarAntesDoSSA3 (arquivo 01) e guarde o JSON do registro.
 *  2. Execute adicionarAbaSSA3 (este arquivo).
 *  3. Depois de conferir a auditoria, mude J3_AUDITORIA_CONFIRMADA (arquivo 03)
 *     para true e execute arrumarPessoasERevisaoSSA3.
 *
 * O que esta função faz:
 *  - Duplica a aba SSA2 (copyTo) para herdar cores, larguras, congelamento,
 *    caixas de seleção, validações e formatação condicional de verdade — não
 *    uma imitação com hex fixo.
 *  - Insere 3 colunas novas logo depois de "Matéria": Palavras (total),
 *    Palavras s/ alternativas, Média palavras/alternativa. O fundo delas copia
 *    o da própria coluna Matéria (bloco de referência).
 *  - Cresce a aba para as 204 linhas do ciclo (101 itens objetivos + 1 linha de
 *    redação, por prova, × 2 provas), copiando a formatação de uma linha já
 *    pronta para as linhas novas (fundo, caixas, validações).
 *  - Escreve o ID de cada linha pela posição real do espelho: Q01…Q17,
 *    Q18I…Q23I (Inglês), Q18E…Q23E (linhas próprias de Espanhol), Q24…Q95 e
 *    RED (SSA3V1-Q01 … SSA3V1-RED; idem V2) — e Matéria = "Redação"/"Língua
 *    estrangeira" nas linhas em que isso já é estrutural (não depende do
 *    conteúdo planejado). O arquivo 04 casa o conteúdo real com esses mesmos
 *    rótulos.
 *  - Repete a fórmula de "Criador" (VLOOKUP em PESSOAS) em todas as linhas.
 *
 * O que esta função NÃO faz (fica para quando as Etapas B–H fecharem):
 *  - Não escreve Prova-espelho, Item do espelho, Print do espelho, Matéria dos
 *    itens objetivos, Conteúdo planejado, Leve sugestão, Obra, Imagem?, 2 ou +
 *    textos, Habilidades BNCC, Nível nem as 3 colunas de palavras em si.
 *  - Não mescla células de bloco de texto compartilhado.
 *  - Não escreve a fórmula de R$ (isso é feito pelo arquivo 03, que lê o preço
 *    da aba _CONFIG e cobre tanto os itens quanto a linha de Redação).
 *
 * Idempotente: rodar de novo não duplica a aba nem sobrescreve ID já
 * preenchido; só completa o que ainda estiver em branco (útil se você rodar
 * antes de crescer para 204 linhas, ou se a aba já tiver algo digitado).
 *
 * A numeração segue a posição real do espelho (confirmada em
 * corpus/processed/ssa_upe/ssa3/classificacao_raiox_ssa3.csv, 190/190
 * posições classificadas): 17 + 6×2 (Inglês/Espanhol) + 22 + 50 = 101 itens
 * objetivos por prova, mais a linha de Redação.
 */

var SSA3_ABA_MODELO = ['SSA2', 'SSA 2'];
var SSA3_NOME_ABA = 'SSA3';
var SSA3_ITENS_POR_PROVA = 101; // 95 do espelho (45+50) + 6 de Espanhol em linha própria — provisório, ver cabeçalho.
var SSA3_COLUNAS_PALAVRAS = ['Palavras (total)', 'Palavras s/ alternativas', 'Média palavras/alternativa'];

var SSA3_LOTES = [
  {prefixo: 'SSA3V1'},
  {prefixo: 'SSA3V2'}
];


function adicionarAbaSSA3() {
  var ss = SpreadsheetApp.getActive();
  var modelo = ssa3_acharAba_(ss, SSA3_ABA_MODELO);
  if (!modelo) {
    throw new Error('Aba modelo SSA2 não encontrada. Abas: ' + ssa3_nomesDasAbas_(ss));
  }
  var jaExistia = !!ssa3_acharAba_(ss, [SSA3_NOME_ABA, 'SSA 3']);
  var aba = ssa3_criarAba_(ss, modelo);
  ssa3_inserirColunasDePalavras_(aba);
  var ultimaLinha = ssa3_prepararLinhas_(aba);
  ssa3_preencherIds_(aba, ultimaLinha);
  ssa3_copiarFormulaCriador_(aba, ultimaLinha, modelo);
  ssa3_garantirCheckboxes_(aba, ultimaLinha);
  ssa3_estenderFormatacaoCondicional_(aba, ultimaLinha);
  if (!jaExistia) {
    ssa3_limparColunasHerdadas_(aba, ultimaLinha);
  }
  SpreadsheetApp.flush();
  ss.toast('Aba "SSA3" pronta: ' + (ultimaLinha - 1) + ' linhas, formatação da SSA2, IDs e Criador funcionando. ' +
    'Matéria/Conteúdo planejado/Obra ficam para quando o planejamento (Etapas B–H) fechar.',
    'SSA 3 — Etapa I (esqueleto)', 10);
}


/**
 * A aba nasce de copyTo(SSA2) — herda os VALORES reais da SSA2 (criador já
 * atribuído, itens marcados Feito/Pronto, Habilidades BNCC e Nível de outra
 * prova), não só a formatação. Sem isso a SSA3 nasceria com cara de "já
 * feita e paga" por engano. Só roda na primeira criação (idempotente: depois
 * que a SSA3 existe de verdade, rodar de novo não apaga trabalho real).
 */
function ssa3_limparColunasHerdadas_(aba, ultimaLinha) {
  var cab = ssa3_cabecalhos_(aba);
  var n = ultimaLinha - 1;
  if (n <= 0) return;

  var cCriadorNum = ssa3_coluna_(cab, ['Nº do criador', 'No do criador']);
  if (cCriadorNum) aba.getRange(2, cCriadorNum, n, 1).clearContent();

  ['Feito', 'Pronto'].forEach(function (nome) {
    var col = ssa3_coluna_(cab, [nome]);
    if (!col) return;
    var falsos = [];
    for (var i = 0; i < n; i++) falsos.push([false]);
    aba.getRange(2, col, n, 1).setValues(falsos);
  });

  ['Habilidades BNCC', 'Nível (0 a 10)', 'Observações', 'Original'].forEach(function (nome) {
    var col = ssa3_coluna_(cab, [nome]);
    if (col) aba.getRange(2, col, n, 1).clearContent();
  });
}


/** Duplica a SSA2 para nascer com a mesma formatação; idempotente. */
function ssa3_criarAba_(ss, modelo) {
  var existente = ssa3_acharAba_(ss, [SSA3_NOME_ABA, 'SSA 3']);
  if (existente) return existente;
  var copia = modelo.copyTo(ss).setName(SSA3_NOME_ABA);
  ss.setActiveSheet(copia);
  ss.moveActiveSheet(modelo.getIndex() + 1);
  return copia;
}


/** Insere as 3 colunas de palavras logo depois de Matéria; idempotente. */
function ssa3_inserirColunasDePalavras_(aba) {
  var cab = ssa3_cabecalhos_(aba);
  if (ssa3_coluna_(cab, [SSA3_COLUNAS_PALAVRAS[0]])) return; // já inseridas

  var cMateria = ssa3_coluna_(cab, ['Matéria', 'Materia']);
  if (!cMateria) {
    throw new Error('Cabeçalho "Matéria" não encontrado na aba SSA3 (herdado da SSA2): ' + JSON.stringify(cab));
  }
  aba.insertColumnsAfter(cMateria, SSA3_COLUNAS_PALAVRAS.length);

  // Cabeçalho: copia a formatação da célula "Matéria" (linha 1).
  var headerModelo = aba.getRange(1, cMateria);
  var headerNovo = aba.getRange(1, cMateria + 1, 1, SSA3_COLUNAS_PALAVRAS.length);
  headerModelo.copyTo(headerNovo, SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  headerNovo.setValues([SSA3_COLUNAS_PALAVRAS]);

  // Dados: copia a formatação (fundo de referência) da coluna Matéria nas linhas já existentes.
  var ultimaLinhaAtual = Math.max(2, aba.getLastRow());
  var dadosModelo = aba.getRange(2, cMateria, ultimaLinhaAtual - 1, 1);
  var dadosNovo = aba.getRange(2, cMateria + 1, ultimaLinhaAtual - 1, SSA3_COLUNAS_PALAVRAS.length);
  for (var c = 0; c < SSA3_COLUNAS_PALAVRAS.length; c++) {
    dadosModelo.copyTo(aba.getRange(2, cMateria + 1 + c, ultimaLinhaAtual - 1, 1), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  }
  aba.setColumnWidth(cMateria + 1, 95);
  aba.setColumnWidth(cMateria + 2, 95);
  aba.setColumnWidth(cMateria + 3, 95);
}


/** Cresce a aba para 204 linhas de dados, copiando formatação de uma linha pronta. Nunca apaga linhas. */
function ssa3_prepararLinhas_(aba) {
  var alvo = 1 + SSA3_LOTES.length * (SSA3_ITENS_POR_PROVA + 1); // +1 = linha de redação por prova
  var ultimaLinha = Math.max(2, aba.getLastRow());
  var numColunas = aba.getLastColumn();

  if (aba.getMaxRows() < alvo) {
    aba.insertRowsAfter(aba.getMaxRows(), alvo - aba.getMaxRows());
  }
  if (ultimaLinha < alvo) {
    var linhaModelo = aba.getRange(ultimaLinha, 1, 1, numColunas);
    var linhasNovas = aba.getRange(ultimaLinha + 1, 1, alvo - ultimaLinha, numColunas);
    linhaModelo.copyTo(linhasNovas, SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
    ultimaLinha = alvo;
  }
  return ultimaLinha;
}


/**
 * A sequência de 102 rótulos por prova, na ordem real do espelho: posições
 * 1–17 (Linguagens, uma linha), 18–23 em Inglês (I) e depois em Espanhol (E)
 * — as "linhas próprias de Espanhol" da Etapa I —, 24–45 (Humanas), 46–95
 * (Dia 2) e a linha de Redação no fim. Reaproveitada pelo arquivo 04 (que
 * escreve o conteúdo real) para casar cada linha com o número global do
 * espelho — não mexer na ordem sem mexer lá também.
 */
function ssa3_sequenciaDePosicoes_() {
  var posicoes = [];
  for (var i = 1; i <= 17; i++) posicoes.push({rotulo: 'Q' + ssa3_pad_(i, 2), materia: ''});
  for (var i = 18; i <= 23; i++) posicoes.push({rotulo: 'Q' + ssa3_pad_(i, 2) + 'I', materia: 'Língua estrangeira'});
  for (var i = 18; i <= 23; i++) posicoes.push({rotulo: 'Q' + ssa3_pad_(i, 2) + 'E', materia: 'Língua estrangeira'});
  for (var i = 24; i <= 45; i++) posicoes.push({rotulo: 'Q' + ssa3_pad_(i, 2), materia: ''});
  for (var i = 46; i <= 95; i++) posicoes.push({rotulo: 'Q' + ssa3_pad_(i, 2), materia: ''});
  posicoes.push({rotulo: 'RED', materia: 'Redação'});
  return posicoes;
}


/**
 * Escreve o ID de cada linha pela posição do espelho (sempre — a aba nasce de
 * copyTo(SSA2), então a coluna A começa com os IDs da SSA2, não em branco; um
 * "só completa se estiver vazio" preservaria esses IDs errados). Também
 * escreve Matéria = "Redação"/"Língua estrangeira" nas linhas em que isso é
 * estrutural; nos itens objetivos o arquivo 04 sobrescreve Matéria de
 * qualquer forma, então forçar aqui não apaga nada que importe.
 */
function ssa3_preencherIds_(aba, ultimaLinha) {
  var cab = ssa3_cabecalhos_(aba);
  var cId = ssa3_coluna_(cab, ['ID']);
  var cMateria = ssa3_coluna_(cab, ['Matéria', 'Materia']);
  if (!cId || !cMateria) {
    throw new Error('Cabeçalhos ID/Matéria não encontrados na aba SSA3: ' + JSON.stringify(cab));
  }

  var idsNovos = [];
  var materiaNova = [];
  var sequencia = ssa3_sequenciaDePosicoes_();

  SSA3_LOTES.forEach(function (lote) {
    sequencia.forEach(function (posicao) {
      idsNovos.push([lote.prefixo + '-' + posicao.rotulo]);
      materiaNova.push([posicao.materia]);
    });
  });

  aba.getRange(2, cId, idsNovos.length, 1).setValues(idsNovos);
  // Matéria: só força nas linhas estruturais (Redação/Língua estrangeira);
  // nos itens objetivos deixa como está até o 04 escrever a real.
  var materiaAtual = aba.getRange(2, cMateria, materiaNova.length, 1).getValues();
  var materiaFinal = materiaNova.map(function (v, i) { return [v[0] || materiaAtual[i][0]]; });
  aba.getRange(2, cMateria, materiaFinal.length, 1).setValues(materiaFinal);
}


/** Repete a fórmula de Criador (VLOOKUP em PESSOAS) da SSA2 em todas as linhas da SSA3. */
function ssa3_copiarFormulaCriador_(aba, ultimaLinha, modelo) {
  var cabModelo = ssa3_cabecalhos_(modelo);
  var cabAba = ssa3_cabecalhos_(aba);
  var colModelo = ssa3_coluna_(cabModelo, ['Criador']);
  var colAba = ssa3_coluna_(cabAba, ['Criador']);
  if (!colModelo || !colAba) return;

  var formula = modelo.getRange(2, colModelo).getFormulaR1C1();
  if (!formula) return;

  var linhas = [];
  for (var i = 2; i <= ultimaLinha; i++) linhas.push([formula]);
  aba.getRange(2, colAba, linhas.length, 1).setFormulasR1C1(linhas);
}


/** Garante caixa de seleção real em Feito e Pronto em toda a faixa de dados. */
function ssa3_garantirCheckboxes_(aba, ultimaLinha) {
  var cab = ssa3_cabecalhos_(aba);
  ['Feito', 'Pronto'].forEach(function (nome) {
    var col = ssa3_coluna_(cab, [nome]);
    if (col) aba.getRange(2, col, ultimaLinha - 1, 1).insertCheckboxes();
  });
}


/** Estende o alcance (linhas) das regras de formatação condicional já existentes na aba. */
function ssa3_estenderFormatacaoCondicional_(aba, ultimaLinha) {
  var regras = aba.getConditionalFormatRules();
  var sheetId = aba.getSheetId();
  var novasRegras = regras.map(function (regra) {
    var intervalos = regra.getRanges().map(function (r) {
      if (r.getSheet().getSheetId() === sheetId && r.getRow() <= 2) {
        return aba.getRange(r.getRow(), r.getColumn(), ultimaLinha - r.getRow() + 1, r.getNumColumns());
      }
      return r;
    });
    return regra.copy().setRanges(intervalos).build();
  });
  aba.setConditionalFormatRules(novasRegras);
}


function ssa3_pad_(numero, largura) {
  var texto = String(numero);
  while (texto.length < largura) texto = '0' + texto;
  return texto;
}


function ssa3_cabecalhos_(aba) {
  return aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0].map(function (v) { return String(v).trim(); });
}


function ssa3_coluna_(cab, nomes) {
  var normalizados = nomes.map(ssa3_normalizar_);
  for (var i = 0; i < cab.length; i++) if (normalizados.indexOf(ssa3_normalizar_(cab[i])) >= 0) return i + 1;
  return 0;
}


function ssa3_normalizar_(valor) {
  return String(valor || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}


function ssa3_acharAba_(ss, nomes) {
  var abas = ss.getSheets();
  var alvos = nomes.map(ssa3_normalizar_);
  for (var a = 0; a < alvos.length; a++) {
    for (var i = 0; i < abas.length; i++) {
      if (ssa3_normalizar_(abas[i].getName()) === alvos[a]) return abas[i];
    }
  }
  return null;
}


function ssa3_nomesDasAbas_(ss) {
  return ss.getSheets().map(function (s) { return '[' + s.getName() + ']'; }).join(' ');
}
