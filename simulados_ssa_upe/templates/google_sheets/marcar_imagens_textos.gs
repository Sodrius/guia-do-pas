/**
 * Preenche as colunas "Imagem?" e "2 ou + textos" da planilha mestra a partir
 * da leitura dos espelhos (scripts/analisar_recursos_espelhos.py).
 *
 * Casa linha por linha pelo ID da coluna A, entao respeita linhas extras
 * (as versoes em espanhol da lingua estrangeira recebem o mesmo valor do item).
 * Nao mexe em nenhuma outra coluna.
 *
 * Se a aba nao tiver as duas colunas, elas sao criadas logo depois de "Obra".
 * As duas ficam com caixa de selecao real. Na coluna Imagem? a validacao aceita
 * valor invalido, entao o item com 2+ figuras mostra o numero (2, 3, ...) com o
 * alerta laranja no canto, em vez de virar caixa marcada.
 */
var DADOS = {
 "SSA1": {
  "SIM1-Q01": [true, false],
  "SIM1-Q02": [false, false],
  "SIM1-Q03": [true, false],
  "SIM1-Q04": [false, false],
  "SIM1-Q05": [false, false],
  "SIM1-Q06": [false, true],
  "SIM1-Q07": [false, true],
  "SIM1-Q08": [true, false],
  "SIM1-Q09": [false, false],
  "SIM1-Q10": [false, true],
  "SIM1-Q11": [false, true],
  "SIM1-Q12": [2, false],
  "SIM1-Q13": [true, false],
  "SIM1-Q14": [true, false],
  "SIM1-Q15": [true, false],
  "SIM1-Q16": [true, false],
  "SIM1-Q17": [true, false],
  "SIM1-Q18": [3, false],
  "SIM1-Q19": [2, false],
  "SIM1-Q20": [true, false],
  "SIM1-Q21": [false, false],
  "SIM1-Q22": [false, false],
  "SIM1-Q23": [true, false],
  "SIM1-Q24": [true, false],
  "SIM1-Q25": [true, false],
  "SIM1-Q26": [true, false],
  "SIM1-Q27": [true, false],
  "SIM1-Q28": [true, false],
  "SIM1-Q29": [true, false],
  "SIM1-Q30": [false, false],
  "SIM1-Q31": [true, false],
  "SIM1-Q32": [false, false],
  "SIM1-Q33": [true, false],
  "SIM1-Q34": [true, false],
  "SIM1-Q35": [true, false],
  "SIM1-Q36": [true, false],
  "SIM1-Q37": [true, false],
  "SIM1-Q38": [true, false],
  "SIM1-Q39": [true, false],
  "SIM1-Q40": [false, false],
  "SIM1-Q41": [false, false],
  "SIM1-Q42": [true, false],
  "SIM1-Q43": [true, false],
  "SIM1-Q44": [false, false],
  "SIM1-Q45": [false, false],
  "SIM1-Q46": [true, false],
  "SIM1-Q47": [false, false],
  "SIM1-Q48": [false, false],
  "SIM1-Q49": [true, false],
  "SIM1-Q50": [false, false],
  "SIM1-Q51": [true, false],
  "SIM1-Q52": [true, false],
  "SIM1-Q53": [false, false],
  "SIM1-Q54": [true, false],
  "SIM1-Q55": [4, false],
  "SIM1-Q56": [true, false],
  "SIM1-Q57": [false, false],
  "SIM1-Q58": [false, false],
  "SIM1-Q59": [true, true],
  "SIM1-Q60": [false, false],
  "SIM1-Q61": [false, false],
  "SIM1-Q62": [false, false],
  "SIM1-Q63": [false, false],
  "SIM1-Q64": [false, false],
  "SIM1-Q65": [false, false],
  "SIM1-Q66": [true, true],
  "SIM1-Q67": [false, false],
  "SIM1-Q68": [true, false],
  "SIM1-Q69": [5, false],
  "SIM1-Q70": [true, false],
  "SIM1-Q71": [false, false],
  "SIM1-Q72": [false, false],
  "SIM1-Q73": [true, false],
  "SIM1-Q74": [true, false],
  "SIM1-Q75": [true, false],
  "SIM1-Q76": [true, false],
  "SIM1-Q77": [true, false],
  "SIM1-Q78": [false, false],
  "SIM1-Q79": [false, false],
  "SIM1-Q80": [true, false],
  "SIM1-Q81": [true, false],
  "SIM1-Q82": [false, false],
  "SIM1-Q83": [false, false],
  "SIM1-Q84": [false, false],
  "SIM1-Q85": [false, false],
  "SIM1-Q86": [true, false],
  "SIM1-Q87": [false, false],
  "SIM1-Q88": [true, false],
  "SIM1-Q89": [false, false],
  "SIM1-Q90": [true, false],
  "SIM2-Q01": [2, false],
  "SIM2-Q02": [false, false],
  "SIM2-Q03": [false, false],
  "SIM2-Q04": [true, false],
  "SIM2-Q05": [2, false],
  "SIM2-Q06": [false, false],
  "SIM2-Q07": [false, false],
  "SIM2-Q08": [true, false],
  "SIM2-Q09": [false, true],
  "SIM2-Q10": [true, false],
  "SIM2-Q11": [false, false],
  "SIM2-Q12": [false, true],
  "SIM2-Q13": [false, false],
  "SIM2-Q14": [true, false],
  "SIM2-Q15": [true, true],
  "SIM2-Q16": [false, false],
  "SIM2-Q17": [false, false],
  "SIM2-Q18": [4, false],
  "SIM2-Q19": [true, false],
  "SIM2-Q20": [true, false],
  "SIM2-Q21": [false, false],
  "SIM2-Q22": [true, false],
  "SIM2-Q23": [false, false],
  "SIM2-Q24": [true, false],
  "SIM2-Q25": [true, false],
  "SIM2-Q26": [true, false],
  "SIM2-Q27": [2, false],
  "SIM2-Q28": [true, false],
  "SIM2-Q29": [false, false],
  "SIM2-Q30": [true, false],
  "SIM2-Q31": [2, false],
  "SIM2-Q32": [false, false],
  "SIM2-Q33": [5, false],
  "SIM2-Q34": [true, false],
  "SIM2-Q35": [true, false],
  "SIM2-Q36": [true, false],
  "SIM2-Q37": [false, false],
  "SIM2-Q38": [false, false],
  "SIM2-Q39": [true, false],
  "SIM2-Q40": [false, false],
  "SIM2-Q41": [true, false],
  "SIM2-Q42": [false, false],
  "SIM2-Q43": [false, false],
  "SIM2-Q44": [false, false],
  "SIM2-Q45": [false, false],
  "SIM2-Q46": [false, false],
  "SIM2-Q47": [false, false],
  "SIM2-Q48": [true, false],
  "SIM2-Q49": [false, false],
  "SIM2-Q50": [2, false],
  "SIM2-Q51": [false, false],
  "SIM2-Q52": [true, false],
  "SIM2-Q53": [true, false],
  "SIM2-Q54": [false, false],
  "SIM2-Q55": [false, false],
  "SIM2-Q56": [false, false],
  "SIM2-Q57": [false, false],
  "SIM2-Q58": [false, false],
  "SIM2-Q59": [false, false],
  "SIM2-Q60": [false, false],
  "SIM2-Q61": [false, false],
  "SIM2-Q62": [false, false],
  "SIM2-Q63": [false, false],
  "SIM2-Q64": [true, false],
  "SIM2-Q65": [false, false],
  "SIM2-Q66": [false, false],
  "SIM2-Q67": [false, false],
  "SIM2-Q68": [false, false],
  "SIM2-Q69": [false, true],
  "SIM2-Q70": [false, false],
  "SIM2-Q71": [true, false],
  "SIM2-Q72": [3, false],
  "SIM2-Q73": [false, false],
  "SIM2-Q74": [true, false],
  "SIM2-Q75": [true, false],
  "SIM2-Q76": [2, false],
  "SIM2-Q77": [true, false],
  "SIM2-Q78": [true, false],
  "SIM2-Q79": [false, false],
  "SIM2-Q80": [true, false],
  "SIM2-Q81": [false, false],
  "SIM2-Q82": [true, false],
  "SIM2-Q83": [false, false],
  "SIM2-Q84": [false, false],
  "SIM2-Q85": [false, false],
  "SIM2-Q86": [false, false],
  "SIM2-Q87": [true, false],
  "SIM2-Q88": [true, false],
  "SIM2-Q89": [true, false],
  "SIM2-Q90": [false, false]
 },
 "SSA2": {
  "SSA2V1-Q01": [true, false],
  "SSA2V1-Q02": [false, false],
  "SSA2V1-Q03": [false, false],
  "SSA2V1-Q04": [true, false],
  "SSA2V1-Q05": [false, true],
  "SSA2V1-Q06": [false, false],
  "SSA2V1-Q07": [false, true],
  "SSA2V1-Q08": [true, true],
  "SSA2V1-Q09": [false, false],
  "SSA2V1-Q10": [true, false],
  "SSA2V1-Q11": [false, false],
  "SSA2V1-Q12": [false, true],
  "SSA2V1-Q13": [false, false],
  "SSA2V1-Q14": [false, true],
  "SSA2V1-Q15": [true, false],
  "SSA2V1-Q16": [false, false],
  "SSA2V1-Q17": [false, false],
  "SSA2V1-Q18": [true, false],
  "SSA2V1-Q19": [false, false],
  "SSA2V1-Q20": [false, false],
  "SSA2V1-Q21": [false, false],
  "SSA2V1-Q22": [false, false],
  "SSA2V1-Q23": [true, false],
  "SSA2V1-Q24": [true, false],
  "SSA2V1-Q25": [false, false],
  "SSA2V1-Q26": [true, false],
  "SSA2V1-Q27": [2, false],
  "SSA2V1-Q28": [false, false],
  "SSA2V1-Q29": [true, false],
  "SSA2V1-Q30": [true, false],
  "SSA2V1-Q31": [false, false],
  "SSA2V1-Q32": [true, false],
  "SSA2V1-Q33": [false, false],
  "SSA2V1-Q34": [false, false],
  "SSA2V1-Q35": [false, true],
  "SSA2V1-Q36": [true, false],
  "SSA2V1-Q37": [false, true],
  "SSA2V1-Q38": [2, false],
  "SSA2V1-Q39": [false, false],
  "SSA2V1-Q40": [true, false],
  "SSA2V1-Q41": [true, false],
  "SSA2V1-Q42": [true, false],
  "SSA2V1-Q43": [true, false],
  "SSA2V1-Q44": [false, false],
  "SSA2V1-Q45": [true, false],
  "SSA2V1-Q46": [false, false],
  "SSA2V1-Q47": [true, false],
  "SSA2V1-Q48": [true, false],
  "SSA2V1-Q49": [false, false],
  "SSA2V1-Q50": [true, false],
  "SSA2V1-Q51": [true, false],
  "SSA2V1-Q52": [false, false],
  "SSA2V1-Q53": [true, false],
  "SSA2V1-Q54": [false, false],
  "SSA2V1-Q55": [false, false],
  "SSA2V1-Q56": [false, false],
  "SSA2V1-Q57": [false, false],
  "SSA2V1-Q58": [false, false],
  "SSA2V1-Q59": [true, false],
  "SSA2V1-Q60": [false, false],
  "SSA2V1-Q61": [false, false],
  "SSA2V1-Q62": [true, false],
  "SSA2V1-Q63": [false, false],
  "SSA2V1-Q64": [false, false],
  "SSA2V1-Q65": [false, false],
  "SSA2V1-Q66": [false, false],
  "SSA2V1-Q67": [true, false],
  "SSA2V1-Q68": [true, false],
  "SSA2V1-Q69": [true, false],
  "SSA2V1-Q70": [false, false],
  "SSA2V1-Q71": [false, false],
  "SSA2V1-Q72": [true, false],
  "SSA2V1-Q73": [false, false],
  "SSA2V1-Q74": [false, false],
  "SSA2V1-Q75": [true, false],
  "SSA2V1-Q76": [false, false],
  "SSA2V1-Q77": [false, false],
  "SSA2V1-Q78": [false, false],
  "SSA2V1-Q79": [false, false],
  "SSA2V1-Q80": [false, false],
  "SSA2V1-Q81": [true, false],
  "SSA2V1-Q82": [true, false],
  "SSA2V1-Q83": [false, false],
  "SSA2V1-Q84": [false, false],
  "SSA2V1-Q85": [2, false],
  "SSA2V1-Q86": [false, false],
  "SSA2V1-Q87": [true, false],
  "SSA2V1-Q88": [true, false],
  "SSA2V1-Q89": [false, false],
  "SSA2V1-Q90": [true, false],
  "SSA2V2-Q01": [true, false],
  "SSA2V2-Q02": [false, false],
  "SSA2V2-Q03": [false, false],
  "SSA2V2-Q04": [false, false],
  "SSA2V2-Q05": [false, true],
  "SSA2V2-Q06": [false, false],
  "SSA2V2-Q07": [false, false],
  "SSA2V2-Q08": [false, false],
  "SSA2V2-Q09": [false, false],
  "SSA2V2-Q10": [2, false],
  "SSA2V2-Q11": [true, false],
  "SSA2V2-Q12": [false, false],
  "SSA2V2-Q13": [true, false],
  "SSA2V2-Q14": [false, true],
  "SSA2V2-Q15": [false, false],
  "SSA2V2-Q16": [true, true],
  "SSA2V2-Q17": [true, false],
  "SSA2V2-Q18": [true, false],
  "SSA2V2-Q19": [false, false],
  "SSA2V2-Q20": [false, false],
  "SSA2V2-Q21": [false, false],
  "SSA2V2-Q22": [2, false],
  "SSA2V2-Q23": [true, false],
  "SSA2V2-Q24": [true, false],
  "SSA2V2-Q25": [false, false],
  "SSA2V2-Q26": [2, false],
  "SSA2V2-Q27": [false, false],
  "SSA2V2-Q28": [true, false],
  "SSA2V2-Q29": [false, false],
  "SSA2V2-Q30": [true, false],
  "SSA2V2-Q31": [false, false],
  "SSA2V2-Q32": [true, false],
  "SSA2V2-Q33": [false, false],
  "SSA2V2-Q34": [true, false],
  "SSA2V2-Q35": [true, false],
  "SSA2V2-Q36": [true, false],
  "SSA2V2-Q37": [true, false],
  "SSA2V2-Q38": [true, false],
  "SSA2V2-Q39": [true, false],
  "SSA2V2-Q40": [true, false],
  "SSA2V2-Q41": [true, false],
  "SSA2V2-Q42": [true, false],
  "SSA2V2-Q43": [true, false],
  "SSA2V2-Q44": [true, false],
  "SSA2V2-Q45": [false, false],
  "SSA2V2-Q46": [false, false],
  "SSA2V2-Q47": [true, false],
  "SSA2V2-Q48": [2, false],
  "SSA2V2-Q49": [true, false],
  "SSA2V2-Q50": [false, false],
  "SSA2V2-Q51": [false, false],
  "SSA2V2-Q52": [false, false],
  "SSA2V2-Q53": [false, false],
  "SSA2V2-Q54": [false, false],
  "SSA2V2-Q55": [true, false],
  "SSA2V2-Q56": [true, false],
  "SSA2V2-Q57": [false, false],
  "SSA2V2-Q58": [true, false],
  "SSA2V2-Q59": [false, false],
  "SSA2V2-Q60": [true, false],
  "SSA2V2-Q61": [true, false],
  "SSA2V2-Q62": [true, false],
  "SSA2V2-Q63": [false, false],
  "SSA2V2-Q64": [true, false],
  "SSA2V2-Q65": [false, false],
  "SSA2V2-Q66": [true, false],
  "SSA2V2-Q67": [false, false],
  "SSA2V2-Q68": [true, false],
  "SSA2V2-Q69": [false, false],
  "SSA2V2-Q70": [false, false],
  "SSA2V2-Q71": [false, false],
  "SSA2V2-Q72": [true, false],
  "SSA2V2-Q73": [true, false],
  "SSA2V2-Q74": [true, false],
  "SSA2V2-Q75": [true, false],
  "SSA2V2-Q76": [true, false],
  "SSA2V2-Q77": [false, false],
  "SSA2V2-Q78": [true, false],
  "SSA2V2-Q79": [true, false],
  "SSA2V2-Q80": [false, false],
  "SSA2V2-Q81": [false, false],
  "SSA2V2-Q82": [true, false],
  "SSA2V2-Q83": [false, false],
  "SSA2V2-Q84": [false, false],
  "SSA2V2-Q85": [false, false],
  "SSA2V2-Q86": [false, false],
  "SSA2V2-Q87": [true, false],
  "SSA2V2-Q88": [false, false],
  "SSA2V2-Q89": [true, false],
  "SSA2V2-Q90": [false, false]
 }
};

var COL_IMAGEM = 'Imagem?';
var COL_TEXTOS = '2 ou + textos';

function marcarImagensETextos() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var resumo = [];
  Object.keys(DADOS).forEach(function (nomeAba) {
    var aba = ss.getSheetByName(nomeAba);
    if (!aba) { resumo.push(nomeAba + ': aba nao encontrada'); return; }

    var linhaCab = acharLinhaCabecalho_(aba);
    var cab = aba.getRange(linhaCab, 1, 1, aba.getLastColumn()).getValues()[0];
    var cImg = indiceColuna_(cab, COL_IMAGEM);
    var cTxt = indiceColuna_(cab, COL_TEXTOS);
    if (cImg < 0 || cTxt < 0) {
      var depoisDeObra = indiceColuna_(cab, 'Obra');
      var base = depoisDeObra >= 0 ? depoisDeObra + 1 : cab.length;
      aba.insertColumnsAfter(base, (cImg < 0 ? 1 : 0) + (cTxt < 0 ? 1 : 0));
      if (cImg < 0) { cImg = base; aba.getRange(linhaCab, cImg + 1).setValue(COL_IMAGEM); }
      if (cTxt < 0) { cTxt = cImg + 1; aba.getRange(linhaCab, cTxt + 1).setValue(COL_TEXTOS); }
    }

    var nLinhas = aba.getLastRow() - linhaCab;
    if (nLinhas < 1) { resumo.push(nomeAba + ': sem itens'); return; }
    var ids = aba.getRange(linhaCab + 1, 1, nLinhas, 1).getValues();
    var faixaImg = aba.getRange(linhaCab + 1, cImg + 1, nLinhas, 1);
    var faixaTxt = aba.getRange(linhaCab + 1, cTxt + 1, nLinhas, 1);
    // caixa de selecao nas duas colunas; em Imagem? o numero passa como
    // "valor invalido" e aparece com o alerta laranja, que e' o destaque util.
    faixaImg.setDataValidation(
      SpreadsheetApp.newDataValidation().requireCheckbox().setAllowInvalid(true).build());
    faixaTxt.setDataValidation(
      SpreadsheetApp.newDataValidation().requireCheckbox().setAllowInvalid(true).build());

    var img = faixaImg.getValues();
    var txt = faixaTxt.getValues();
    var escritos = 0, semDado = 0;
    for (var i = 0; i < nLinhas; i++) {
      var id = String(ids[i][0]).trim();
      var v = DADOS[nomeAba][id];
      if (!v) { if (id) semDado++; continue; }
      img[i][0] = v[0];
      txt[i][0] = v[1];
      escritos++;
    }
    faixaImg.setValues(img);
    faixaTxt.setValues(txt);
    resumo.push(nomeAba + ': ' + escritos + ' linhas preenchidas, ' + semDado + ' sem dado');
  });
  SpreadsheetApp.getUi().alert(resumo.join('\n'));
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
