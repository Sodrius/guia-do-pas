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
  var ss = RUN_CONTROL_SS;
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


/**
 * ETAPA E-H — escreve o conteúdo planejado dos 204 itens na aba SSA3.
 *
 * ORDEM: depois de 01 (auditoria), 02 (esqueleto da aba SSA3) e 03 (arrumar
 * PESSOAS). Rode preencherConteudoSSA3 por último.
 *
 * Gerado por simulados/simulado_03_ssa3/planejamento/gerar_04_gs.py a partir
 * de conteudo_planejado_ssa3.csv (não editar os arrays abaixo à mão — edite o
 * CSV e regenere). A matéria vem de classificacao_raiox_ssa3.csv (Etapa B);
 * o conteúdo vem do plano editorial próprio, regulado pelo raio-x longitudinal
 * e pela matriz do manual, sem herdar o tema da questão-espelho. As métricas
 * estruturais vêm de corpus/processed/.../metadados_itens.csv (Etapa A) e
 * recursos_palavras_ssa3.csv (Etapa C). Obras, rebalanceamento conservador e
 * alertas de Leve sugestão estão documentados em montar_conteudo_ssa3.py.
 *
 * NÃO escreve Habilidades BNCC nem Nível (0-10): não há fonte local
 * confiável para gerar códigos BNCC reais item a item (inventar seria pior
 * que deixar em branco), e o Nível pede a calibração qualitativa por 5
 * dimensões (calibracao_dificuldade/scripts/calibrar.py) sobre os itens REAIS
 * do espelho — isso não foi rodado neste ciclo. Ambas as colunas ficam
 * como estão (herdadas da SSA2) até uma rodada dedicada.
 *
 * A distribuição combina âncoras, rotação e cauda rara. Conteúdos do espelho
 * ausentes do programa vigente são substituídos por tópicos expressos no
 * manual; o gerador Python falha se algum rótulo conhecido como fora do
 * programa reaparecer. A Leve sugestão fica vazia por padrão.
 *
 * Idempotente: casa cada linha pelo ID (coluna A) e só escreve nas colunas
 * de conteúdo — não mexe em Feito/Pronto/Nº do criador nem formatação.
 */

var C4_DADOS = [
  ["SSA3V1-Q01", "SSA 3 — Processo 2025", 1, "itens/01_portugues_ssa3_2025.png", "Português", 118, 50, 13.6, "Estratégias argumentativas e posicionamento autoral em entrevista", "", "", false, false],
  ["SSA3V1-Q02", "SSA 3 — Processo 2025", 2, "itens/02_portugues_ssa3_2025.png", "Português", 463, 44, 83.8, "Análise de obra significativa da literatura portuguesa contemporânea", "Cobrar perspectiva narrativa e construção da personagem em A visão das plantas.", "Djaimilia Pereira de Almeida — A visão das plantas", true, false],
  ["SSA3V1-Q03", "SSA 3 — Processo 2025", 3, "itens/03_portugues_ssa3_2025.png", "Português", 99, '', 11.6, "Gêneros jornalísticos digitais: hipertextualidade e circulação", "", "", false, false],
  ["SSA3V1-Q04", "SSA 3 — Processo 2025", 4, "itens/04_portugues_ssa3_2025.png", "Português", 321, '', 4.8, "Literaturas afro-brasileira e africana", "", "Conceição Evaristo — Ponciá Vicêncio", false, false],
  ["SSA3V1-Q05", "SSA 3 — Processo 2025", 5, "itens/05_portugues_ssa3_2025.png", "Português", 310, '', 7.0, "Estéticas pré-modernistas, modernistas e pós-modernistas", "", "", false, false],
  ["SSA3V1-Q06", "SSA 3 — Processo 2025", 6, "itens/06_portugues_ssa3_2025.png", "Português", 573, 33, 108.0, "Recursos estilísticos e estéticos em múltiplos textos", "", "Fernando Pessoa — Mensagem", false, false],
  ["SSA3V1-Q07", "SSA 3 — Processo 2025", 7, "itens/07_sociologia_ssa3_2025.png", "Sociologia", 304, 47, 51.4, "Política, cultura e manifestações culturais no Brasil", "", "", false, false],
  ["SSA3V1-Q08", "SSA 3 — Processo 2025", 8, "itens/08_sociologia_ssa3_2025.png", "Sociologia", 301, 46, 51.0, "Identidade e reconhecimento dos grupos populacionais", "", "", false, false],
  ["SSA3V1-Q09", "SSA 3 — Processo 2025", 9, "itens/09_portugues_ssa3_2025.png", "Português", 384, '', 9.0, "Estéticas pré-modernistas, modernistas e pós-modernistas", "Cobrar o Modernismo pela linguagem coloquial brasileira.", "Mário de Andrade — Vestida de preto e outros contos", false, false],
  ["SSA3V1-Q10", "SSA 3 — Processo 2025", 10, "itens/10_portugues_ssa3_2025.png", "Português", 394, 51, 68.6, "Estéticas pré-modernistas, modernistas e pós-modernistas", "", "", false, false],
  ["SSA3V1-Q11", "SSA 3 — Processo 2025", 11, "itens/11_portugues_ssa3_2025.png", "Português", 305, 106, 39.8, "Valores sociais do português popular falado e escrito", "Cobrar oralidade e regionalismo.", "Guimarães Rosa — Recado do morro", true, false],
  ["SSA3V1-Q12", "SSA 3 — Processo 2025", 12, "itens/12_portugues_ssa3_2025.png", "Português", 0, '', 6.2, "Modalização de obrigação em textos normativos: verbos e advérbios", "", "", false, false],
  ["SSA3V1-Q13", "SSA 3 — Processo 2025", 13, "itens/13_sociologia_ssa3_2025.png", "Sociologia", 292, 0, 58.4, "A liberdade, direitos humanos e o pensamento filosófico", "Cobrar a tensão entre liberdade individual, cidadania e direitos coletivos.", "", false, false],
  ["SSA3V1-Q14", "SSA 3 — Processo 2025", 14, "itens/14_portugues_ssa3_2025.png", "Português", 410, 62, 69.6, "Literatura contemporânea impressa e digital", "Cobrar introspecção e fluxo de consciência.", "Clarice Lispector — A paixão segundo G.H.", false, false],
  ["SSA3V1-Q15", "SSA 3 — Processo 2025", 15, "itens/15_portugues_ssa3_2025.png", "Português", 118, 66, 10.4, "Literaturas afro-brasileira e africana", "", "", false, false],
  ["SSA3V1-Q16", "SSA 3 — Processo 2025", 16, "itens/16_portugues_ssa3_2025.png", "Português", 183, 159, 4.8, "Assimilações, rupturas e permanências nas estéticas literárias", "Cobrar metapoesia em Solo para vilarejo.", "Cida Pedrosa — Solo para vilarejo", true, false],
  ["SSA3V1-Q17", "SSA 3 — Processo 2025", 17, "itens/17_portugues_ssa3_2025.png", "Português", '', '', 2.0, "Análise de obras e textos significativos das literaturas", "", "", true, false],
  ["SSA3V1-Q18I", "SSA 3 — Processo 2025", 18, "itens/18_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 37, '', 31.6, "Compreensão de informações explícitas em texto argumentativo", "Bloco de 3: um texto-base para Q18I–Q20I.", "", false, false],
  ["SSA3V1-Q19I", "SSA 3 — Processo 2025", 19, "itens/19_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 30.2, "Síntese e paráfrase de ideias em texto argumentativo", "", "", false, false],
  ["SSA3V1-Q20I", "SSA 3 — Processo 2025", 20, "itens/20_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 6.6, "Gramática em contexto: estruturas interrogativas e efeitos pragmático-argumentativos", "", "", false, false],
  ["SSA3V1-Q21I", "SSA 3 — Processo 2025", 21, "itens/21_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 10, '', 5.4, "Expressões idiomáticas e equivalência de sentido em contexto", "Bloco de 2: novo texto-base para Q21I–Q22I.", "", false, false],
  ["SSA3V1-Q22I", "SSA 3 — Processo 2025", 22, "itens/22_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 10, '', 29.0, "Inferência e construção do humor em tiras", "", "", true, false],
  ["SSA3V1-Q23I", "SSA 3 — Processo 2025", 23, "itens/23_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 511, 10, 100.2, "Inferência pragmática em tira", "", "", false, false],
  ["SSA3V1-Q18E", "SSA 3 — Processo 2025", 18, "itens/18_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 199, 15, 36.8, "Compreensão global de notícia e variação lexical contemporânea", "", "", false, false],
  ["SSA3V1-Q19E", "SSA 3 — Processo 2025", 19, "itens/19_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 295, 16, 55.8, "Síntese e identificação da ideia central em notícia", "", "", false, false],
  ["SSA3V1-Q20E", "SSA 3 — Processo 2025", 20, "itens/20_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 374, 15, 71.8, "Inferência crítica sobre língua, colonização e povos originários", "", "", false, false],
  ["SSA3V1-Q21E", "SSA 3 — Processo 2025", 21, "itens/21_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 2.0, "Gramática em contexto: pronome complemento e regência verbal", "", "", false, false],
  ["SSA3V1-Q22E", "SSA 3 — Processo 2025", 22, "itens/22_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 9.4, "Localização de informação explícita em texto de divulgação", "", "", false, false],
  ["SSA3V1-Q23E", "SSA 3 — Processo 2025", 23, "itens/23_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 106, 9, 19.4, "Leitura de infográfico e integração verbo-visual", "", "", true, false],
  ["SSA3V1-Q24", "SSA 3 — Processo 2025", 24, "itens/24_sociologia_ssa3_2025.png", "Sociologia", 146, '', 2.6, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", false, false],
  ["SSA3V1-Q25", "SSA 3 — Processo 2025", 25, "itens/25_geografia_ssa3_2025.png", "Geografia", 125, '', 7.8, "Aspectos socioambientais e relações de sustentabilidade", "", "", true, false],
  ["SSA3V1-Q26", "SSA 3 — Processo 2025", 26, "itens/26_geografia_ssa3_2025.png", "Geografia", 145, 84, 12.2, "Aspectos socioambientais e relações de sustentabilidade", "", "", false, false],
  ["SSA3V1-Q27", "SSA 3 — Processo 2025", 27, "itens/27_artes_visuais_ssa3_2025.png", "Artes Visuais", 68, 41, 5.4, "Arte e cultura nos séculos XX e XXI", "Cobrar o Movimento Armorial e a relação entre cultura popular e erudita.", "", true, false],
  ["SSA3V1-Q28", "SSA 3 — Processo 2025", 28, "itens/28_sociologia_ssa3_2025.png", "Sociologia", 143, 45, 19.6, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V1-Q29", "SSA 3 — Processo 2025", 29, "itens/29_geografia_ssa3_2025.png", "Geografia", 66, 46, 4.0, "Economia global e suas articulações com o local e o regional", "", "", true, false],
  ["SSA3V1-Q30", "SSA 3 — Processo 2025", 30, "itens/30_sociologia_ssa3_2025.png", "Sociologia", 0, '', 19.0, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V1-Q31", "SSA 3 — Processo 2025", 31, "itens/31_geografia_ssa3_2025.png", "Geografia", 0, '', 2.8, "Avanços tecnológicos e sua influência na organização espacial dos grupos sociais", "Analisar como redes de comunicação e transporte reorganizam o território.", "", true, false],
  ["SSA3V1-Q32", "SSA 3 — Processo 2025", 32, "itens/32_historia_ssa3_2025.png", "História", 5, '', 3.0, "Lutas operárias, sindicalismo e conquista de direitos sociais", "", "", true, false],
  ["SSA3V1-Q33", "SSA 3 — Processo 2025", 33, "itens/33_historia_ssa3_2025.png", "História", 67, 16, 10.2, "Ditaduras e processos sociais nos séculos XX e XXI", "", "", true, false],
  ["SSA3V1-Q34", "SSA 3 — Processo 2025", 34, "itens/34_sociologia_ssa3_2025.png", "Sociologia", 0, '', 1.8, "Identidade e reconhecimento dos grupos populacionais", "", "", true, false],
  ["SSA3V1-Q35", "SSA 3 — Processo 2025", 35, "itens/35_geografia_ssa3_2025.png", "Geografia", 0, '', 4.4, "A relação entre migrações e processos culturais", "", "", false, false],
  ["SSA3V1-Q36", "SSA 3 — Processo 2025", 36, "itens/36_sociologia_ssa3_2025.png", "Sociologia", 21, '', 8.4, "O pensamento político do mundo ocidental", "Cobrar liberalismo e neoliberalismo em uma política contemporânea.", "", false, false],
  ["SSA3V1-Q37", "SSA 3 — Processo 2025", 37, "itens/37_geografia_ssa3_2025.png", "Geografia", 213, 64, 29.8, "Economia global e suas articulações com o local e o regional", "", "", false, false],
  ["SSA3V1-Q38", "SSA 3 — Processo 2025", 38, "itens/38_geografia_ssa3_2025.png", "Geografia", 171, 61, 22.0, "Dinâmica dos territórios urbanos e rurais", "", "", true, false],
  ["SSA3V1-Q39", "SSA 3 — Processo 2025", 39, "itens/39_historia_ssa3_2025.png", "História", 4, '', 3.0, "Industrialização, revoluções tecnológicas e reestruturação do trabalho", "", "", true, false],
  ["SSA3V1-Q40", "SSA 3 — Processo 2025", 40, "itens/40_sociologia_ssa3_2025.png", "História", 101, '', 6.4, "Ditaduras e processos sociais nos séculos XX e XXI", "Cobrar repressão, resistência e disputa pela memória durante a ditadura brasileira.", "", true, false],
  ["SSA3V1-Q41", "SSA 3 — Processo 2025", 41, "itens/41_sociologia_ssa3_2025.png", "História", 147, '', 4.6, "Populismos, Estado e reformas políticas na América Latina", "Cobrar populismo e reformas políticas na Era Vargas em perspectiva latino-americana.", "", false, false],
  ["SSA3V1-Q42", "SSA 3 — Processo 2025", 42, "itens/42_sociologia_ssa3_2025.png", "Sociologia", 319, 161, 31.6, "Movimentos sociais negros e questões femininas nas Américas", "Cobrar racismo estrutural e ação coletiva.", "", false, false],
  ["SSA3V1-Q43", "SSA 3 — Processo 2025", 43, "itens/43_geografia_ssa3_2025.png", "Geografia", 129, 24, 21.0, "Atividades econômicas no campo e suas relações com a cidade", "Cobrar a Zona da Mata canavieira e seus impactos sociais.", "", true, false],
  ["SSA3V1-Q44", "SSA 3 — Processo 2025", 44, "itens/44_historia_ssa3_2025.png", "História", 108, 43, 13.0, "Conservadorismo e fascismos nos séculos XX e XXI", "", "", true, false],
  ["SSA3V1-Q45", "SSA 3 — Processo 2025", 45, "itens/45_geografia_ssa3_2025.png", "Geografia", 101, '', 9.6, "A relação entre migrações e processos culturais", "", "", true, false],
  ["SSA3V1-Q46", "SSA 3 — Processo 2025", 46, "itens/46_matematica_ssa3_2025.png", "Matemática", 126, 115, 2.2, "Razão e proporção: Escala", "", "", true, false],
  ["SSA3V1-Q47", "SSA 3 — Processo 2025", 47, "itens/47_matematica_ssa3_2025.png", "Matemática", 331, 211, 24.0, "Geometria analítica: equação da reta", "", "", true, false],
  ["SSA3V1-Q48", "SSA 3 — Processo 2025", 48, "itens/48_matematica_ssa3_2025.png", "Matemática", 97, 86, 2.2, "Funções seno, cosseno e tangente", "Cobrar amplitude e período em gráfico senoidal.", "", false, false],
  ["SSA3V1-Q49", "SSA 3 — Processo 2025", 49, "itens/49_matematica_ssa3_2025.png", "Matemática", 229, 202, 5.4, "Relações métricas e trigonométricas no triângulo retângulo", "Cobrar altura inacessível por tangente.", "", false, false],
  ["SSA3V1-Q50", "SSA 3 — Processo 2025", 50, "itens/50_matematica_ssa3_2025.png", "Matemática", 114, 94, 4.0, "Probabilidade da união, da intersecção e condicional", "Cobrar união de eventos não mutuamente exclusivos.", "", false, false],
  ["SSA3V1-Q51", "SSA 3 — Processo 2025", 51, "itens/51_matematica_ssa3_2025.png", "Matemática", 78, 66, 2.4, "Funções seno, cosseno e tangente", "", "", true, false],
  ["SSA3V1-Q52", "SSA 3 — Processo 2025", 52, "itens/52_matematica_ssa3_2025.png", "Matemática", 98, 71, 5.4, "Triângulos: congruência e semelhança de triângulos", "Cobrar semelhança de triângulos em uma medida indireta.", "", true, false],
  ["SSA3V1-Q53", "SSA 3 — Processo 2025", 53, "itens/53_matematica_ssa3_2025.png", "Matemática", 84, 67, 3.4, "Lei dos senos e lei dos cossenos em problemas de triangulação", "Exigir a escolha entre a lei dos senos e a lei dos cossenos.", "", true, false],
  ["SSA3V1-Q54", "SSA 3 — Processo 2025", 54, "itens/54_matematica_ssa3_2025.png", "Matemática", 201, 190, 2.2, "Razão e proporção", "Cobrar regra de três composta.", "", false, false],
  ["SSA3V1-Q55", "SSA 3 — Processo 2025", 55, "itens/55_matematica_ssa3_2025.png", "Matemática", 200, 177, 4.6, "Razão e proporção: Escala", "Cobrar cálculo de distância real em mapa de Pernambuco.", "", false, false],
  ["SSA3V1-Q56", "SSA 3 — Processo 2025", 56, "itens/56_matematica_ssa3_2025.png", "Matemática", 114, 99, 3.0, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V1-Q57", "SSA 3 — Processo 2025", 57, "itens/57_matematica_ssa3_2025.png", "Matemática", 74, 50, 4.8, "Geometria analítica: equação da circunferência", "Cobrar centro e raio pela equação reduzida.", "", false, false],
  ["SSA3V1-Q58", "SSA 3 — Processo 2025", 58, "itens/58_matematica_ssa3_2025.png", "Matemática", 112, 91, 4.2, "Funções seno, cosseno e tangente", "", "", false, false],
  ["SSA3V1-Q59", "SSA 3 — Processo 2025", 59, "itens/59_matematica_ssa3_2025.png", "Matemática", 55, 29, 5.2, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V1-Q60", "SSA 3 — Processo 2025", 60, "itens/60_matematica_ssa3_2025.png", "Matemática", 127, 34, 18.6, "Geometria analítica: representações algébricas e gráficas", "Cobrar distância entre dois pontos.", "", false, false],
  ["SSA3V1-Q61", "SSA 3 — Processo 2025", 61, "itens/61_matematica_ssa3_2025.png", "Matemática", 54, 18, 7.2, "Porcentagem: aumentos e descontos percentuais sucessivos", "Cobrar aumento e desconto sucessivos.", "", false, false],
  ["SSA3V1-Q62", "SSA 3 — Processo 2025", 62, "itens/62_matematica_ssa3_2025.png", "Matemática", 79, 57, 4.4, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V1-Q63", "SSA 3 — Processo 2025", 63, "itens/63_matematica_ssa3_2025.png", "Matemática", 80, 56, 4.8, "Transformações geométricas: reflexão e propriedades preservadas em dobraduras", "", "", true, false],
  ["SSA3V1-Q64", "SSA 3 — Processo 2025", 64, "itens/64_matematica_ssa3_2025.png", "Matemática", 79, 58, 4.2, "Probabilidade da união, da intersecção e condicional", "", "", true, false],
  ["SSA3V1-Q65", "SSA 3 — Processo 2025", 65, "itens/65_matematica_ssa3_2025.png", "Matemática", 176, 148, 5.6, "Razão e proporção", "", "", false, false],
  ["SSA3V1-Q66", "SSA 3 — Processo 2025", 66, "itens/66_matematica_ssa3_2025.png", "Matemática", 109, 79, 6.0, "Análise de gráficos e diagramas: histograma e box plot", "Comparar a distribuição de dados do Semiárido pernambucano em histograma ou box plot.", "", true, false],
  ["SSA3V1-Q67", "SSA 3 — Processo 2025", 67, "itens/67_matematica_ssa3_2025.png", "Matemática", 160, 134, 5.2, "Geometria analítica: equação da reta", "", "", false, false],
  ["SSA3V1-Q68", "SSA 3 — Processo 2025", 68, "itens/68_matematica_ssa3_2025.png", "Matemática", 187, 39, 29.6, "Relações métricas e trigonométricas no triângulo retângulo", "", "", false, false],
  ["SSA3V1-Q69", "SSA 3 — Processo 2025", 69, "itens/69_biologia_ssa3_2025.png", "Biologia", 170, 40, 26.0, "Padrões não mendelianos: interação gênica e alelos múltiplos", "", "", true, false],
  ["SSA3V1-Q70", "SSA 3 — Processo 2025", 70, "itens/70_quimica_ssa3_2025.png", "Química", 270, 248, 4.4, "Estrutura e classificação dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q71", "SSA 3 — Processo 2025", 71, "itens/71_fisica_ssa3_2025.png", "Física", 287, 132, 31.0, "Movimento harmônico simples", "", "", false, false],
  ["SSA3V1-Q72", "SSA 3 — Processo 2025", 72, "itens/72_fisica_ssa3_2025.png", "Física", 74, '', 4.0, "Força e indução magnética", "", "", true, false],
  ["SSA3V1-Q73", "SSA 3 — Processo 2025", 73, "itens/73_quimica_ssa3_2025.png", "Química", 120, 91, 5.8, "Propriedades dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q74", "SSA 3 — Processo 2025", 74, "itens/74_biologia_ssa3_2025.png", "Biologia", 191, 91, 20.0, "Problemas ambientais: mudanças climáticas, desmatamento e poluição", "", "", false, false],
  ["SSA3V1-Q75", "SSA 3 — Processo 2025", 75, "itens/75_biologia_ssa3_2025.png", "Biologia", 98, 82, 3.2, "Relações entre os seres vivos", "Cobrar relação ecológica a partir de uma situação concreta.", "", false, false],
  ["SSA3V1-Q76", "SSA 3 — Processo 2025", 76, "itens/76_quimica_ssa3_2025.png", "Química", 165, 140, 5.0, "Combustíveis e biocombustíveis: questões energéticas e impactos ambientais", "", "", false, false],
  ["SSA3V1-Q77", "SSA 3 — Processo 2025", 77, "itens/77_fisica_ssa3_2025.png", "Física", 107, 61, 9.2, "Movimento harmônico simples", "", "", false, false],
  ["SSA3V1-Q78", "SSA 3 — Processo 2025", 78, "itens/78_fisica_ssa3_2025.png", "Física", 159, 117, 8.4, "Lei de Coulomb e campo elétrico", "", "", true, false],
  ["SSA3V1-Q79", "SSA 3 — Processo 2025", 79, "itens/79_geografia_ssa3_2025.png", "Geografia", 180, 67, 22.6, "Aspectos socioambientais e relações de sustentabilidade", "Cobrar usos tradicionais do território e sustentabilidade no campo pernambucano.", "", false, false],
  ["SSA3V1-Q80", "SSA 3 — Processo 2025", 80, "itens/80_quimica_ssa3_2025.png", "Química", 149, 124, 5.0, "Eletroquímica: pilhas e eletrólise", "", "", false, false],
  ["SSA3V1-Q81", "SSA 3 — Processo 2025", 81, "itens/81_quimica_ssa3_2025.png", "Química", 156, 139, 3.4, "Estrutura e classificação dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q82", "SSA 3 — Processo 2025", 82, "itens/82_biologia_ssa3_2025.png", "Biologia", 161, 115, 9.2, "Mutações gênicas e alterações cromossômicas", "", "", true, false],
  ["SSA3V1-Q83", "SSA 3 — Processo 2025", 83, "itens/83_fisica_ssa3_2025.png", "Física", 113, 57, 11.2, "Indução magnética: Leis de Faraday e Lenz", "Cobrar sentido da corrente induzida pela Lei de Lenz.", "", false, false],
  ["SSA3V1-Q84", "SSA 3 — Processo 2025", 84, "itens/84_fisica_ssa3_2025.png", "Física", 158, 139, 3.8, "Relatividade Restrita: postulados e dilatação temporal", "Cobrar dilatação temporal em viagem relativística.", "", false, false],
  ["SSA3V1-Q85", "SSA 3 — Processo 2025", 85, "itens/85_biologia_ssa3_2025.png", "Biologia", 134, 89, 9.0, "Ciclos biogeoquímicos", "Cobrar ciclo do carbono e intensificação do efeito estufa.", "", false, false],
  ["SSA3V1-Q86", "SSA 3 — Processo 2025", 86, "itens/86_quimica_ssa3_2025.png", "Química", 111, 90, 4.2, "Eletroquímica: pilhas e eletrólise", "", "", true, false],
  ["SSA3V1-Q87", "SSA 3 — Processo 2025", 87, "itens/87_quimica_ssa3_2025.png", "Química", 132, 90, 8.4, "Reações Orgânicas: Substituição, Adição, Eliminação e Oxirredução", "Cobrar produto de uma reação de substituição.", "", false, false],
  ["SSA3V1-Q88", "SSA 3 — Processo 2025", 88, "itens/88_biologia_ssa3_2025.png", "Biologia", 500, 229, 54.2, "Noções de probabilidade e genética de populações", "", "", false, false],
  ["SSA3V1-Q89", "SSA 3 — Processo 2025", 89, "itens/89_fisica_ssa3_2025.png", "Física", 245, 219, 5.2, "Capacitores: associação de capacitores", "Cobrar capacitância equivalente em associação em série.", "", false, false],
  ["SSA3V1-Q90", "SSA 3 — Processo 2025", 90, "itens/90_biologia_ssa3_2025.png", "Biologia", 334, 153, 36.2, "Dinâmica de populações, conservação e recuperação de ecossistemas", "", "", true, false],
  ["SSA3V1-Q91", "SSA 3 — Processo 2025", 91, "itens/91_fisica_ssa3_2025.png", "Física", 135, 113, 4.4, "Natureza ondulatória da matéria e dualidade onda-partícula", "", "", false, false],
  ["SSA3V1-Q92", "SSA 3 — Processo 2025", 92, "itens/92_quimica_ssa3_2025.png", "Química", 183, 109, 14.8, "Eletroquímica: pilhas e eletrólise", "Cobrar pilhas e diferença de potencial.", "", false, false],
  ["SSA3V1-Q93", "SSA 3 — Processo 2025", 93, "itens/93_quimica_ssa3_2025.png", "Química", 276, 148, 25.6, "Química e meio ambiente: relações de sustentabilidade", "Cobrar transformação química associada a poluente atmosférico.", "", false, false],
  ["SSA3V1-Q94", "SSA 3 — Processo 2025", 94, "itens/94_quimica_ssa3_2025.png", "Química", 149, 54, 19.0, "Isomeria", "Cobrar isomeria plana de função.", "", false, false],
  ["SSA3V1-Q95", "SSA 3 — Processo 2025", 95, "itens/95_biologia_ssa3_2025.png", "Biologia", 325, 136, 37.8, "Biotecnologia e sistemática", "Cobrar cladograma pela ancestralidade compartilhada.", "", true, false],
  ["SSA3V1-RED", "SSA 3 — Processo 2025", '', "", "Redação", '', '', '', "", "", "", false, false],
  ["SSA3V2-Q01", "SSA 3 — Processo 2026", 1, "itens/01_portugues_ssa3_2026.png", "Português", 225, 78, 29.4, "Literatura contemporânea impressa e digital", "Usar texto de autoria recifense e cobrar voz narrativa ou efeito de sentido.", "", true, false],
  ["SSA3V2-Q02", "SSA 3 — Processo 2026", 2, "itens/02_portugues_ssa3_2026.png", "Português", 210, 75, 27.0, "Campo da vida pessoal: perfil profissional digital e seleção lexical", "", "", true, false],
  ["SSA3V2-Q03", "SSA 3 — Processo 2026", 3, "itens/03_portugues_ssa3_2026.png", "Português", 237, 139, 19.6, "Análise de obras e textos significativos da literatura brasileira", "", "Carolina Maria de Jesus — Quarto de despejo", false, false],
  ["SSA3V2-Q04", "SSA 3 — Processo 2026", 4, "itens/04_portugues_ssa3_2026.png", "Português", 539, 441, 19.6, "Campo da vida pública: argumentação em carta aberta", "", "", false, false],
  ["SSA3V2-Q05", "SSA 3 — Processo 2026", 5, "itens/05_portugues_ssa3_2026.png", "Português", 217, 154, 12.6, "Formação sociolinguística do português brasileiro", "", "", false, false],
  ["SSA3V2-Q06", "SSA 3 — Processo 2026", 6, "itens/06_portugues_ssa3_2026.png", "Português", 319, 105, 42.8, "Campo jornalístico-midiático: reconfiguração de gêneros entre impresso e rede social", "", "", false, false],
  ["SSA3V2-Q07", "SSA 3 — Processo 2026", 7, "itens/07_portugues_ssa3_2026.png", "Português", 360, 278, 16.4, "Literatura brasileira indígena e contemporânea", "", "Ailton Krenak — Futuro ancestral", true, false],
  ["SSA3V2-Q08", "SSA 3 — Processo 2026", 8, "itens/08_portugues_ssa3_2026.png", "Português", 425, 240, 37.0, "Análise de obras da literatura brasileira contemporânea", "", "Itamar Vieira Júnior — Torto arado", false, false],
  ["SSA3V2-Q09", "SSA 3 — Processo 2026", 9, "itens/09_portugues_ssa3_2026.png", "Português", 274, 216, 11.6, "Análise de obras significativas da literatura brasileira", "Cobrar o conto urbano pelo registro coloquial.", "Mário de Andrade — Vestida de preto e outros contos", false, false],
  ["SSA3V2-Q10", "SSA 3 — Processo 2026", 10, "itens/10_portugues_ssa3_2026.png", "Português", 318, 248, 14.0, "Visões de mundo e contexto de produção nas obras literárias", "Cobrar narrador e ponto de vista.", "Guimarães Rosa — Recado do morro", false, false],
  ["SSA3V2-Q11", "SSA 3 — Processo 2026", 11, "itens/11_portugues_ssa3_2026.png", "Português", 197, 144, 10.6, "Efeitos de sentido dos recursos linguísticos e multissemióticos", "", "", true, false],
  ["SSA3V2-Q12", "SSA 3 — Processo 2026", 12, "itens/12_portugues_ssa3_2026.png", "Português", 175, 94, 16.2, "Modo imperativo e estratégias de impessoalização em textos da vida pública", "", "", true, false],
  ["SSA3V2-Q13", "SSA 3 — Processo 2026", 13, "itens/13_portugues_ssa3_2026.png", "Português", 244, 193, 10.2, "Literatura contemporânea impressa e digital", "", "", false, false],
  ["SSA3V2-Q14", "SSA 3 — Processo 2026", 14, "itens/14_portugues_ssa3_2026.png", "Português", 345, 263, 16.4, "Checagem de fatos no jornalismo: transparência, objetividade e metodologia", "", "", false, false],
  ["SSA3V2-Q15", "SSA 3 — Processo 2026", 15, "itens/15_portugues_ssa3_2026.png", "Português", 194, 149, 9.0, "Aspectos estéticos, estilísticos e discursivos das obras", "Cobrar a estrutura fragmentária da narrativa.", "Clarice Lispector — A paixão segundo G.H.", false, false],
  ["SSA3V2-Q16", "SSA 3 — Processo 2026", 16, "itens/16_portugues_ssa3_2026.png", "Português", 437, 284, 30.6, "Discurso reportado e verbos de elocução em resenha", "", "", false, false],
  ["SSA3V2-Q17", "SSA 3 — Processo 2026", 17, "itens/17_portugues_ssa3_2026.png", "Português", '', '', 3.2, "Obras significativas e suas diferentes matrizes culturais", "Cobrar oralidade, ritmo e matrizes populares na poesia contemporânea pernambucana.", "Cida Pedrosa — Solo para vilarejo", true, false],
  ["SSA3V2-Q18I", "SSA 3 — Processo 2026", 18, "itens/18_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 77, 36, 8.2, "Modalização e posicionamento autoral em texto argumentativo", "Bloco de 3: um texto-base para Q18I–Q20I. Usar texto sobre inovação no Semiárido e cobrar a tese central.", "", false, false],
  ["SSA3V2-Q19I", "SSA 3 — Processo 2026", 19, "itens/19_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 130, 22, 21.6, "Marcadores discursivos de certeza e identificação de posicionamento", "", "", false, false],
  ["SSA3V2-Q20I", "SSA 3 — Processo 2026", 20, "itens/20_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 358, 20, 67.6, "Gramática em contexto: advérbios, conectores e relações lógico-semânticas", "", "", false, false],
  ["SSA3V2-Q21I", "SSA 3 — Processo 2026", 21, "itens/21_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 252, 20, 46.4, "Integração de textos multimodais e propósito comunicativo", "Bloco de 2: novo texto-base para Q21I–Q22I.", "", false, false],
  ["SSA3V2-Q22I", "SSA 3 — Processo 2026", 22, "itens/22_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 158, 18, 28.0, "Inferência e humor em tiras sobre inteligência artificial", "", "", false, false],
  ["SSA3V2-Q23I", "SSA 3 — Processo 2026", 23, "itens/23_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 397, 24, 74.6, "Falsos cognatos e sentido lexical em contexto", "", "", false, false],
  ["SSA3V2-Q18E", "SSA 3 — Processo 2026", 18, "itens/18_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 98, 14, 16.8, "Identificação do objetivo comunicativo em notícia", "", "", false, false],
  ["SSA3V2-Q19E", "SSA 3 — Processo 2026", 19, "itens/19_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 69, 19, 10.0, "Sentido contextual de locuções indefinidas", "", "", true, false],
  ["SSA3V2-Q20E", "SSA 3 — Processo 2026", 20, "itens/20_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 116, 13, 20.6, "Ironia e jogo interlinguístico em tira", "", "", false, false],
  ["SSA3V2-Q21E", "SSA 3 — Processo 2026", 21, "itens/21_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 148, 13, 27.0, "Gramática em contexto: pronomes complemento, classes de palavras e pontuação", "", "", true, false],
  ["SSA3V2-Q22E", "SSA 3 — Processo 2026", 22, "itens/22_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 81, 9, 14.4, "Leitura e interpretação de dados em gráfico", "", "", false, false],
  ["SSA3V2-Q23E", "SSA 3 — Processo 2026", 23, "itens/23_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 114, 18, 19.2, "Paráfrase de título e marcas de previsão", "", "", false, false],
  ["SSA3V2-Q24", "SSA 3 — Processo 2026", 24, "itens/24_sociologia_ssa3_2026.png", "Sociologia", 152, 31, 24.2, "A liberdade, direitos humanos e o pensamento filosófico", "", "", true, false],
  ["SSA3V2-Q25", "SSA 3 — Processo 2026", 25, "itens/25_sociologia_ssa3_2026.png", "Sociologia", 163, 63, 20.0, "Relações sociais e mundo do trabalho no sistema neoliberal", "Cobrar plataformização do trabalho no polo tecnológico do Recife.", "", false, false],
  ["SSA3V2-Q26", "SSA 3 — Processo 2026", 26, "itens/26_sociologia_ssa3_2026.png", "Sociologia", 81, 48, 6.6, "Movimentos sociais negros e questões femininas nas Américas", "", "", true, false],
  ["SSA3V2-Q27", "SSA 3 — Processo 2026", 27, "itens/27_sociologia_ssa3_2026.png", "Sociologia", 241, 178, 12.6, "Movimentos sociais negros e questões femininas nas Américas", "", "", false, false],
  ["SSA3V2-Q28", "SSA 3 — Processo 2026", 28, "itens/28_geografia_ssa3_2026.png", "Geografia", 204, 46, 31.6, "Aspectos socioambientais e relações de sustentabilidade", "Cobrar desertificação no Semiárido nordestino.", "", true, false],
  ["SSA3V2-Q29", "SSA 3 — Processo 2026", 29, "itens/29_geografia_ssa3_2026.png", "Geografia", 195, 94, 20.2, "Dinâmica dos territórios urbanos e rurais", "Cobrar metropolização do Recife e desigualdade socioespacial.", "", false, false],
  ["SSA3V2-Q30", "SSA 3 — Processo 2026", 30, "itens/30_sociologia_ssa3_2026.png", "Sociologia", 106, 71, 7.0, "Política, cultura e manifestações culturais no Brasil", "Cobrar maracatu, frevo ou coco como identidade e resistência.", "", false, false],
  ["SSA3V2-Q31", "SSA 3 — Processo 2026", 31, "itens/31_geografia_ssa3_2026.png", "Geografia", 121, 27, 18.8, "Bipolarização do mundo, Guerra Fria e os socialismos", "", "", true, false],
  ["SSA3V2-Q32", "SSA 3 — Processo 2026", 32, "itens/32_geografia_ssa3_2026.png", "Geografia", 174, 140, 6.8, "Aspectos socioambientais e relações de sustentabilidade", "", "", false, false],
  ["SSA3V2-Q33", "SSA 3 — Processo 2026", 33, "itens/33_geografia_ssa3_2026.png", "Geografia", 267, 87, 36.0, "Nova ordem mundial e processo de globalização", "", "", true, false],
  ["SSA3V2-Q34", "SSA 3 — Processo 2026", 34, "itens/34_historia_ssa3_2026.png", "História", 127, 82, 9.0, "Crise do Império e advento da República", "", "", false, false],
  ["SSA3V2-Q35", "SSA 3 — Processo 2026", 35, "itens/35_sociologia_ssa3_2026.png", "Sociologia", 68, 44, 4.8, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V2-Q36", "SSA 3 — Processo 2026", 36, "itens/36_sociologia_ssa3_2026.png", "História", 167, 117, 10.0, "Conservadorismo e fascismos nos séculos XX e XXI", "Cobrar autoritarismo, ultranacionalismo e construção do inimigo nos fascismos.", "", false, false],
  ["SSA3V2-Q37", "SSA 3 — Processo 2026", 37, "itens/37_sociologia_ssa3_2026.png", "História", 152, 135, 3.4, "As duas guerras mundiais e os conflitos do século XX", "Cobrar causas e consequências da Segunda Guerra Mundial a partir de documento histórico.", "", false, false],
  ["SSA3V2-Q38", "SSA 3 — Processo 2026", 38, "itens/38_geografia_ssa3_2026.png", "Geografia", 80, 23, 11.4, "Nova ordem mundial e processo de globalização", "", "", true, false],
  ["SSA3V2-Q39", "SSA 3 — Processo 2026", 39, "itens/39_sociologia_ssa3_2026.png", "Sociologia", 125, 53, 14.4, "O pensamento político do mundo ocidental", "", "", false, false],
  ["SSA3V2-Q40", "SSA 3 — Processo 2026", 40, "itens/40_historia_ssa3_2026.png", "História", 135, 84, 10.2, "Descolonização, movimentos de libertação nacional e conflitos globais", "", "", false, false],
  ["SSA3V2-Q41", "SSA 3 — Processo 2026", 41, "itens/41_geografia_ssa3_2026.png", "Geografia", 78, 38, 8.0, "Aspectos socioambientais e relações de sustentabilidade", "", "", true, false],
  ["SSA3V2-Q42", "SSA 3 — Processo 2026", 42, "itens/42_filosofia_ssa3_2026.png", "Filosofia", 215, 58, 31.4, "Ética no mundo contemporâneo", "", "", false, false],
  ["SSA3V2-Q43", "SSA 3 — Processo 2026", 43, "itens/43_historia_ssa3_2026.png", "História", 147, 91, 11.2, "Ditaduras e processos sociais nos séculos XX e XXI", "Cobrar resistência à ditadura em Pernambuco.", "", false, false],
  ["SSA3V2-Q44", "SSA 3 — Processo 2026", 44, "itens/44_geografia_ssa3_2026.png", "Geografia", 202, 62, 28.0, "Atividades econômicas no campo e suas relações com a cidade", "Cobrar fruticultura irrigada no Vale do São Francisco.", "", true, false],
  ["SSA3V2-Q45", "SSA 3 — Processo 2026", 45, "itens/45_sociologia_ssa3_2026.png", "Sociologia", 130, 89, 8.2, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", false, false],
  ["SSA3V2-Q46", "SSA 3 — Processo 2026", 46, "itens/46_matematica_ssa3_2026.png", "Matemática", 207, 69, 27.6, "Análise de gráficos e diagramas: histograma e box plot", "Comparar dados do Agreste e do Sertão pernambucano em histograma ou box plot.", "", false, false],
  ["SSA3V2-Q47", "SSA 3 — Processo 2026", 47, "itens/47_matematica_ssa3_2026.png", "Matemática", 38, 15, 4.6, "Geometria analítica: representações algébricas e gráficas", "", "", false, false],
  ["SSA3V2-Q48", "SSA 3 — Processo 2026", 48, "itens/48_matematica_ssa3_2026.png", "Matemática", 55, 32, 4.6, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q49", "SSA 3 — Processo 2026", 49, "itens/49_matematica_ssa3_2026.png", "Matemática", 46, 25, 4.2, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q50", "SSA 3 — Processo 2026", 50, "itens/50_matematica_ssa3_2026.png", "Matemática", 114, 81, 6.6, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V2-Q51", "SSA 3 — Processo 2026", 51, "itens/51_matematica_ssa3_2026.png", "Matemática", 238, 58, 36.0, "Análise de gráficos e diagramas: histograma e box plot", "", "", true, false],
  ["SSA3V2-Q52", "SSA 3 — Processo 2026", 52, "itens/52_matematica_ssa3_2026.png", "Matemática", 38, 22, 3.2, "Geometria analítica: equação da reta", "", "", false, false],
  ["SSA3V2-Q53", "SSA 3 — Processo 2026", 53, "itens/53_matematica_ssa3_2026.png", "Matemática", 28, 13, 3.0, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q54", "SSA 3 — Processo 2026", 54, "itens/54_matematica_ssa3_2026.png", "Matemática", 31, 9, 4.4, "Razão e proporção: Escala", "Cobrar cálculo de escala em mapa ou modelo.", "", false, false],
  ["SSA3V2-Q55", "SSA 3 — Processo 2026", 55, "itens/55_matematica_ssa3_2026.png", "Matemática", 109, 45, 12.8, "Funções seno, cosseno e tangente", "", "", true, false],
  ["SSA3V2-Q56", "SSA 3 — Processo 2026", 56, "itens/56_matematica_ssa3_2026.png", "Matemática", 116, 38, 15.6, "Análise de gráficos e diagramas: histograma e box plot", "", "", true, false],
  ["SSA3V2-Q57", "SSA 3 — Processo 2026", 57, "itens/57_matematica_ssa3_2026.png", "Matemática", 153, 127, 5.2, "Geometria analítica: representações algébricas e gráficas", "", "", true, false],
  ["SSA3V2-Q58", "SSA 3 — Processo 2026", 58, "itens/58_matematica_ssa3_2026.png", "Matemática", 115, 96, 3.8, "Geometria analítica: equação da circunferência", "", "", false, false],
  ["SSA3V2-Q59", "SSA 3 — Processo 2026", 59, "itens/59_matematica_ssa3_2026.png", "Matemática", 162, 89, 14.6, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V2-Q60", "SSA 3 — Processo 2026", 60, "itens/60_matematica_ssa3_2026.png", "Matemática", 27, 10, 3.4, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q61", "SSA 3 — Processo 2026", 61, "itens/61_matematica_ssa3_2026.png", "Matemática", 43, 11, 6.4, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q62", "SSA 3 — Processo 2026", 62, "itens/62_matematica_ssa3_2026.png", "Matemática", 91, 71, 4.0, "Probabilidade da união, da intersecção e condicional", "Cobrar independência entre eventos.", "", false, false],
  ["SSA3V2-Q63", "SSA 3 — Processo 2026", 63, "itens/63_matematica_ssa3_2026.png", "Matemática", 146, 68, 15.6, "Funções seno, cosseno e tangente", "", "", false, false],
  ["SSA3V2-Q64", "SSA 3 — Processo 2026", 64, "itens/64_matematica_ssa3_2026.png", "Matemática", 189, 91, 19.6, "Relações métricas e trigonométricas no triângulo retângulo", "Cobrar trigonometria em topografia do Sertão.", "", true, false],
  ["SSA3V2-Q65", "SSA 3 — Processo 2026", 65, "itens/65_matematica_ssa3_2026.png", "Matemática", 119, 99, 4.0, "Lei dos senos e lei dos cossenos em problemas de triangulação", "", "", false, false],
  ["SSA3V2-Q66", "SSA 3 — Processo 2026", 66, "itens/66_matematica_ssa3_2026.png", "Matemática", 205, 185, 4.0, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V2-Q67", "SSA 3 — Processo 2026", 67, "itens/67_matematica_ssa3_2026.png", "Matemática", 225, 127, 19.6, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q68", "SSA 3 — Processo 2026", 68, "itens/68_matematica_ssa3_2026.png", "Matemática", 122, 32, 18.0, "Razão e proporção", "", "", true, false],
  ["SSA3V2-Q69", "SSA 3 — Processo 2026", 69, "itens/69_biologia_ssa3_2026.png", "Biologia", 155, 57, 19.6, "Biotecnologia e sistemática", "", "", false, false],
  ["SSA3V2-Q70", "SSA 3 — Processo 2026", 70, "itens/70_quimica_ssa3_2026.png", "Química", 194, 61, 26.6, "Eletroquímica: pilhas e eletrólise", "Cobrar corrosão eletroquímica em ambiente litorâneo.", "", true, false],
  ["SSA3V2-Q71", "SSA 3 — Processo 2026", 71, "itens/71_fisica_ssa3_2026.png", "Física", 324, 303, 4.2, "Fenômenos oscilatórios e ondulatórios", "", "", true, false],
  ["SSA3V2-Q72", "SSA 3 — Processo 2026", 72, "itens/72_quimica_ssa3_2026.png", "Química", 114, 70, 8.8, "Reações Orgânicas: Substituição, Adição, Eliminação e Oxirredução", "", "", false, false],
  ["SSA3V2-Q73", "SSA 3 — Processo 2026", 73, "itens/73_biologia_ssa3_2026.png", "Biologia", 89, 38, 10.2, "Evidências da evolução e fatores evolutivos", "Cobrar seleção natural em um caso de resistência.", "", true, false],
  ["SSA3V2-Q74", "SSA 3 — Processo 2026", 74, "itens/74_biologia_ssa3_2026.png", "Biologia", 142, 104, 7.6, "Relações entre os seres vivos", "", "", false, false],
  ["SSA3V2-Q75", "SSA 3 — Processo 2026", 75, "itens/75_fisica_ssa3_2026.png", "Física", 136, 89, 9.4, "Energia potencial elétrica e potencial elétrico", "Cobrar trabalho elétrico entre pontos de potenciais diferentes.", "", true, false],
  ["SSA3V2-Q76", "SSA 3 — Processo 2026", 76, "itens/76_fisica_ssa3_2026.png", "Física", 274, 251, 4.6, "Circuitos elétricos: Lei de Ohm, potência e consumo de energia", "", "", false, false],
  ["SSA3V2-Q77", "SSA 3 — Processo 2026", 77, "itens/77_biologia_ssa3_2026.png", "Biologia", 268, 146, 24.4, "Evidências da evolução e fatores evolutivos", "", "", true, false],
  ["SSA3V2-Q78", "SSA 3 — Processo 2026", 78, "itens/78_quimica_ssa3_2026.png", "Química", 123, 86, 7.4, "Propriedades dos compostos orgânicos", "", "", false, false],
  ["SSA3V2-Q79", "SSA 3 — Processo 2026", 79, "itens/79_quimica_ssa3_2026.png", "Química", 144, 48, 19.2, "Propriedades dos compostos orgânicos", "", "", true, false],
  ["SSA3V2-Q80", "SSA 3 — Processo 2026", 80, "itens/80_fisica_ssa3_2026.png", "Física", 286, 262, 4.8, "Astronomia: teoria do Big Bang e expansão do Universo", "", "", false, false],
  ["SSA3V2-Q81", "SSA 3 — Processo 2026", 81, "itens/81_quimica_ssa3_2026.png", "Química", 180, 46, 26.8, "Isomeria", "", "", false, false],
  ["SSA3V2-Q82", "SSA 3 — Processo 2026", 82, "itens/82_biologia_ssa3_2026.png", "Biologia", 329, 209, 24.0, "Noções de probabilidade e genética de populações", "Calcular frequências alélicas em populações do bioma Caatinga.", "", false, false],
  ["SSA3V2-Q83", "SSA 3 — Processo 2026", 83, "itens/83_biologia_ssa3_2026.png", "Biologia", 224, 108, 23.2, "Tecnologia do DNA recombinante, células-tronco e aspectos éticos", "", "", true, false],
  ["SSA3V2-Q84", "SSA 3 — Processo 2026", 84, "itens/84_quimica_ssa3_2026.png", "Química", 201, 64, 27.4, "Eletroquímica: pilhas e eletrólise", "", "", false, false],
  ["SSA3V2-Q85", "SSA 3 — Processo 2026", 85, "itens/85_fisica_ssa3_2026.png", "Física", 295, 132, 32.6, "Relatividade Restrita: postulados e dilatação temporal", "", "", false, false],
  ["SSA3V2-Q86", "SSA 3 — Processo 2026", 86, "itens/86_quimica_ssa3_2026.png", "Química", 210, 93, 23.4, "Química e meio ambiente: relações de sustentabilidade", "", "", false, false],
  ["SSA3V2-Q87", "SSA 3 — Processo 2026", 87, "itens/87_biologia_ssa3_2026.png", "Biologia", 317, 192, 25.0, "Problemas ambientais: mudanças climáticas, desmatamento e poluição", "Relacionar dados de poluição do rio Capibaribe a causas e medidas de mitigação.", "", false, false],
  ["SSA3V2-Q88", "SSA 3 — Processo 2026", 88, "itens/88_fisica_ssa3_2026.png", "Física", 132, 101, 6.2, "Efeito fotoelétrico e quantização da energia", "Cobrar frequência de corte e energia do fóton no efeito fotoelétrico.", "", true, false],
  ["SSA3V2-Q89", "SSA 3 — Processo 2026", 89, "itens/89_biologia_ssa3_2026.png", "Biologia", 129, 70, 11.8, "Herança e determinação do sexo e cromossomos sexuais", "", "", false, false],
  ["SSA3V2-Q90", "SSA 3 — Processo 2026", 90, "itens/90_quimica_ssa3_2026.png", "Química", 194, 94, 20.0, "Isomeria", "", "", true, false],
  ["SSA3V2-Q91", "SSA 3 — Processo 2026", 91, "itens/91_biologia_ssa3_2026.png", "Biologia", 267, 169, 19.6, "Ciclos biogeoquímicos", "", "", false, false],
  ["SSA3V2-Q92", "SSA 3 — Processo 2026", 92, "itens/92_quimica_ssa3_2026.png", "Química", 188, 84, 20.8, "Eletroquímica: pilhas e eletrólise", "Cobrar eletrólise aquosa ou ígnea.", "", false, false],
  ["SSA3V2-Q93", "SSA 3 — Processo 2026", 93, "itens/93_fisica_ssa3_2026.png", "Física", 201, 172, 5.8, "Indução magnética: Leis de Faraday e Lenz", "", "", true, false],
  ["SSA3V2-Q94", "SSA 3 — Processo 2026", 94, "itens/94_quimica_ssa3_2026.png", "Química", 228, 102, 25.2, "Macromoléculas naturais e sintéticas: composição e função biológica", "", "", false, false],
  ["SSA3V2-Q95", "SSA 3 — Processo 2026", 95, "itens/95_fisica_ssa3_2026.png", "Física", 192, 182, 2.0, "Capacitores: associação de capacitores", "", "", false, false],
  ["SSA3V2-RED", "SSA 3 — Processo 2026", '', "", "Redação", '', '', '', "", "", "", false, false],
];


function preencherConteudoSSA3() {
  var ss = SpreadsheetApp.getActive();
  var aba = ss.getSheetByName('SSA3');
  if (!aba) throw new Error('Aba SSA3 não encontrada — rode antes o arquivo 02.');

  var cab = aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0]
    .map(function (v) { return String(v).trim(); });

  // Casamento de cabeçalho por normalização (sem acento, sem caixa, sem
  // pontuação): os rótulos reais da planilha divergem do texto do plano —
  // "LEVE SUGESTÃO do item" (não "Leve sugestão pro item") e "Imagem? " com
  // espaço no fim. Comparar string crua quebra a cada ajuste do coordenador.
  function normalizar(v) {
    return String(v || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }
  var indicePorNome = {};
  cab.forEach(function (h, i) { indicePorNome[normalizar(h)] = i + 1; });
  var mapa = {};
  ['ID', 'Prova-espelho', 'Item do espelho', 'Print do espelho', 'Matéria',
   'Palavras (total)', 'Palavras s/ alternativas', 'Média palavras/alternativa',
   'Conteúdo planejado', 'LEVE SUGESTÃO do item', 'Obra', 'Imagem?', '2 ou + textos'
  ].forEach(function (h) {
    var col = indicePorNome[normalizar(h)];
    if (!col) throw new Error('Cabeçalho equivalente a "' + h + '" não encontrado na aba SSA3: ' + JSON.stringify(cab));
    mapa[h] = col;
  });

  var ultimaLinha = aba.getLastRow();
  var ids = aba.getRange(2, mapa['ID'], ultimaLinha - 1, 1).getValues();
  var idParaLinha = {};
  for (var i = 0; i < ids.length; i++) {
    if (ids[i][0]) idParaLinha[String(ids[i][0]).trim()] = i + 2;
  }

  var naoEncontrados = [];
  C4_DADOS.forEach(function (d) {
    var linha = idParaLinha[d[0]];
    if (!linha) { naoEncontrados.push(d[0]); return; }
    // Escrita SEMPRE incondicional: a aba nasceu de um copyTo da SSA2, então a
    // célula "vazia" na verdade tem o dado da SSA2 por baixo. Um `if (d[x])`
    // aqui deixa o texto antigo aparecendo como se fosse do SSA3.
    aba.getRange(linha, mapa['Prova-espelho']).setValue(d[1]);
    aba.getRange(linha, mapa['Item do espelho']).setValue(d[2]);
    aba.getRange(linha, mapa['Print do espelho']).setValue(d[3]);
    aba.getRange(linha, mapa['Matéria']).setValue(d[4]);
    aba.getRange(linha, mapa['Palavras (total)']).setValue(d[5]);
    aba.getRange(linha, mapa['Palavras s/ alternativas']).setValue(d[6]);
    aba.getRange(linha, mapa['Média palavras/alternativa']).setValue(d[7]);
    aba.getRange(linha, mapa['Conteúdo planejado']).setValue(d[8]);
    aba.getRange(linha, mapa['LEVE SUGESTÃO do item']).setValue(d[9]);
    aba.getRange(linha, mapa['Obra']).setValue(d[10]);
    aba.getRange(linha, mapa['Imagem?']).setValue(d[11]);
    aba.getRange(linha, mapa['2 ou + textos']).setValue(d[12]);
  });

  SpreadsheetApp.flush();
  var msg = 'Conteúdo escrito em ' + (C4_DADOS.length - naoEncontrados.length) + ' de ' + C4_DADOS.length + ' linhas.';
  if (naoEncontrados.length) msg += ' IDs não encontrados na aba (rode o 02 de novo?): ' + naoEncontrados.join(', ');
  ss.toast(msg, 'SSA 3 — Etapa E-H', 10);
  Logger.log(msg);
}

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
function corrigirHerdadosSSA3Existente() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);
  var aba = control.getSheetByName('SSA3');
  if (!aba) throw new Error('SSA3 nao existe em control ainda.');
  var ultimaLinha = aba.getLastRow();
  ssa3_limparColunasHerdadas_(aba, ultimaLinha);
  SpreadsheetApp.flush();
  Logger.log('Colunas herdadas da SSA2 limpas em SSA3 (control), linhas 2 a ' + ultimaLinha + '.');
}


function reescreverConteudoSSA3() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  var idControl = m[1];
  RUN_CONTROL_SS = SpreadsheetApp.openById(idControl);
  preencherConteudoSSA3();
}


function auditarBleedThroughSSA3() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);
  var aba = control.getSheetByName('SSA3');
  var cab = aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0].map(function (v) { return String(v).trim(); });
  var mapa = {};
  cab.forEach(function (h, i) { mapa[h] = i + 1; });
  var idsEsperadosComObra = {};
  C4_DADOS.forEach(function (d) { if (d[10]) idsEsperadosComObra[d[0]] = true; });
  var ultimaLinha = aba.getLastRow();
  var dados = aba.getRange(2, 1, ultimaLinha - 1, aba.getLastColumn()).getValues();
  var problemas = [];
  dados.forEach(function (linha) {
    var id = linha[mapa['ID'] - 1];
    var obra = linha[mapa['Obra'] - 1];
    if (obra && !idsEsperadosComObra[id]) problemas.push(id + ': Obra inesperada = "' + obra + '"');
  });
  Logger.log(problemas.length ? problemas.join(String.fromCharCode(10)) : 'Nenhum resquicio de Obra fora do esperado.');
}


function auditarCompletudeCamposSSA3() {
  var pagamentos = SpreadsheetApp.getActive();
  var formulaSSA1 = pagamentos.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var m = formulaSSA1.match(/IMPORTRANGE\("([^"]+)"/);
  var idControl = m[1];
  var control = SpreadsheetApp.openById(idControl);
  var aba = control.getSheetByName('SSA3');
  var cab = aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0].map(function (v) { return String(v).trim(); });
  var mapa = {};
  cab.forEach(function (h, i) { mapa[h] = i + 1; });
  var CAMPOS_OBRIGATORIOS = ['ID', 'Prova-espelho', 'Item do espelho', 'Print do espelho', 'Matéria', 'Conteúdo planejado'];
  CAMPOS_OBRIGATORIOS.forEach(function (nome) {
    if (!mapa[nome]) throw new Error('Cabecalho nao encontrado: ' + nome);
  });
  var ultimaLinha = aba.getLastRow();
  var dados = aba.getRange(2, 1, ultimaLinha - 1, aba.getLastColumn()).getValues();
  var faltando = [];
  var idsRedacao = {};
  C4_DADOS.forEach(function (d) { if (String(d[0]).indexOf('-RED') >= 0) idsRedacao[d[0]] = true; });
  dados.forEach(function (linha) {
    var id = linha[mapa['ID'] - 1];
    if (!id) { faltando.push('(linha sem ID)'); return; }
    var ehRedacao = idsRedacao[id];
    CAMPOS_OBRIGATORIOS.forEach(function (nome) {
      var v = linha[mapa[nome] - 1];
      if (ehRedacao && nome !== 'ID' && nome !== 'Prova-espelho' && nome !== 'Matéria') return;
      if (v === '' || v === null || v === undefined) faltando.push(id + ': "' + nome + '" vazio');
    });
  });
  Logger.log(faltando.length ? (faltando.length + ' problema(s):' + String.fromCharCode(10) + faltando.join(String.fromCharCode(10))) : 'Todos os campos obrigatorios preenchidos nas ' + (ultimaLinha - 1) + ' linhas.');
}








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
