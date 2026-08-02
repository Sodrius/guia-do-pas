/**
 * Fecha a cota de obras indicadas dos simulados em producao: SIM2 (SSA 1),
 * SSA2V1 e SSA2V2. Escreve SO a coluna "Obra", casando pelo ID da coluna A.
 *
 * Regra de seguranca: **nunca sobrescreve celula ja preenchida**. Se voce ja
 * tiver posto a obra em outro item, o script pula e avisa no resumo.
 *
 * A obra entra como texto-base: nao e' preciso mexer no "Conteudo planejado",
 * que continua nomeado pela matriz. Basta a obra aparecer no item.
 *
 * Gerado a partir de analysis/plano_obras_indicadas_simulados.csv.
 */
var OBRAS = {
 "SSA1": {
  "SIM2-Q13": "VICENTE, Gil. Autos e farsas de Gil Vicente. São Paulo: Editora Melhoramentos, 2012.",
  "SIM2-Q15": "MIRANDA, Ana. Boca do inferno. São Paulo: Companhia das Letras, 2019.",
  "SIM2-Q19": "MUNDURUKU, Daniel. O Karaíba: uma História do pré-Brasil. São Paulo: Editora Melhoramentos, 2018."
 },
 "SSA2": {
  "SSA2V1-Q04": "REIS, Maria Firmina dos. Úrsula. São Paulo: Penguin Classics - Companhia das Letras, 2018.",
  "SSA2V1-Q08": "ARRAES, Jarid. Poetas negras brasileiras: uma antologia. Editora de Cultura - Ferina, 2021.",
  "SSA2V1-Q11": "ALENCAR, José de. Senhora. São Paulo: Ática, 2019.",
  "SSA2V1-Q14": "ASSIS, Machado de. Dom Casmurro. São Paulo: Ática, 2019.",
  "SSA2V2-Q07": "BRAGANÇA, Albertino et al. Contos africanos dos países de língua portuguesa. São Paulo: Ática, 2021.",
  "SSA2V2-Q14": "ASSIS, Machado de. Dom Casmurro. São Paulo: Ática, 2019.",
  "SSA2V2-Q16": "REIS, Maria Firmina dos. Úrsula. São Paulo: Penguin Classics - Companhia das Letras, 2018."
 }
};

function preencherObras() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var resumo = [];
  Object.keys(OBRAS).forEach(function (nomeAba) {
    var aba = ss.getSheetByName(nomeAba);
    if (!aba) { resumo.push(nomeAba + ': aba nao encontrada'); return; }

    var linhaCab = acharLinhaCabecalho_(aba);
    var cab = aba.getRange(linhaCab, 1, 1, aba.getLastColumn()).getValues()[0];
    var cObra = indiceColuna_(cab, 'Obra');
    if (cObra < 0) { resumo.push(nomeAba + ': coluna Obra nao encontrada'); return; }

    var n = aba.getLastRow() - linhaCab;
    var ids = aba.getRange(linhaCab + 1, 1, n, 1).getValues();
    var faixa = aba.getRange(linhaCab + 1, cObra + 1, n, 1);
    var valores = faixa.getValues();

    var escritos = [], pulados = [], pendentes = {};
    Object.keys(OBRAS[nomeAba]).forEach(function (k) { pendentes[k] = true; });

    for (var i = 0; i < n; i++) {
      var id = String(ids[i][0]).trim();
      var obra = OBRAS[nomeAba][id];
      if (!obra) continue;
      delete pendentes[id];
      if (String(valores[i][0]).trim() !== '') { pulados.push(id); continue; }
      valores[i][0] = obra;
      escritos.push(id);
    }
    faixa.setValues(valores);

    var naoAchados = Object.keys(pendentes);
    resumo.push(nomeAba + ': ' + escritos.length + ' preenchidas'
      + (escritos.length ? ' (' + escritos.join(', ') + ')' : '')
      + (pulados.length ? '; ' + pulados.length + ' ja tinham obra: ' + pulados.join(', ') : '')
      + (naoAchados.length ? '; ID nao encontrado: ' + naoAchados.join(', ') : ''));
  });
  SpreadsheetApp.getUi().alert(resumo.join('\n\n'));
}

/** Cabecalho = primeira linha das 5 primeiras que tenha a celula 'ID'. */
function acharLinhaCabecalho_(aba) {
  var topo = aba.getRange(1, 1, Math.min(5, aba.getLastRow()), 1).getValues();
  for (var i = 0; i < topo.length; i++) {
    if (String(topo[i][0]).trim().toUpperCase() === 'ID') return i + 1;
  }
  return 1;
}

function indiceColuna_(cab, nome) {
  var alvo = normalizar_(nome);
  for (var i = 0; i < cab.length; i++) {
    if (normalizar_(cab[i]) === alvo) return i;
  }
  return -1;
}

function normalizar_(s) {
  return String(s).replace(/\s+/g, ' ').trim().toLowerCase();
}
