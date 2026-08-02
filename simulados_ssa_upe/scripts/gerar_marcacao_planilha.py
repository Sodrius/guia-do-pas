"""Converte a analise dos espelhos nas duas colunas da planilha mestra
("Imagem?" e "2 ou + textos") e gera o Apps Script que as preenche por ID.

Regra da coluna Imagem?:  0 figuras -> FALSE | 1 figura -> TRUE | n>=2 -> n
Regra da coluna 2 ou + textos: TRUE quando o item exige 2 ou mais textos.

As duas colunas ficam com caixa de selecao real, para leitura rapida. Na coluna
Imagem? a validacao aceita valor invalido (setAllowInvalid), entao os itens com
2+ figuras mostram o numero com o alerta laranja no canto -- que e' exatamente o
que se quer destacar.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRADA = ROOT / "analysis/recursos_espelhos.csv"
CSV_OUT = ROOT / "analysis/marcacao_imagens_textos_por_id.csv"
GS_OUT = ROOT / "templates/google_sheets/marcar_imagens_textos.gs"

# aba da planilha -> simulados que moram nela
ABAS = {"SSA1": ["SIM1", "SIM2"], "SSA2": ["SSA2V1", "SSA2V2"]}


def valor_imagem(figuras: str):
    if figuras == "":
        return ""
    n = int(figuras)
    return False if n == 0 else True if n == 1 else n


def main():
    linhas = []
    with ENTRADA.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            gn = int(r["numero_global"])
            linhas.append({
                "aba": next(a for a, sims in ABAS.items() if r["simulado"] in sims),
                "id": f"{r['simulado']}-Q{gn:02d}",
                "simulado": r["simulado"],
                "numero_global": gn,
                "imagem": valor_imagem(r["figuras"]),
                "figuras": r["figuras"],
                "textos": r["textos"],
                "dois_ou_mais_textos": (r["textos"] != "" and int(r["textos"]) >= 2),
                "origem": r["origem"],
                "nota": r.get("nota", ""),
            })

    with CSV_OUT.open("w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        wr.writeheader()
        wr.writerows(linhas)

    dados = {aba: {l["id"]: [l["imagem"], l["dois_ou_mais_textos"]]
                   for l in linhas if l["aba"] == aba}
             for aba in ABAS}
    GS_OUT.parent.mkdir(parents=True, exist_ok=True)
    # uma linha por ID: o arquivo fica legivel no editor do Apps Script
    blocos = []
    for aba, d in dados.items():
        itens = ",\n  ".join(f'"{k}": {json.dumps(v)}' for k, v in d.items())
        blocos.append(' "%s": {\n  %s\n }' % (aba, itens))
    GS_OUT.write_text(
        GS_TEMPLATE.replace("__DADOS__", "{\n" + ",\n".join(blocos) + "\n}"),
        encoding="utf-8")
    print(CSV_OUT)
    print(GS_OUT)
    for aba, d in dados.items():
        print(f"  {aba}: {len(d)} itens")


GS_TEMPLATE = """/**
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
var DADOS = __DADOS__;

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
  SpreadsheetApp.getUi().alert(resumo.join('\\n'));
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
  return String(s).replace(/\\s+/g, ' ').trim().toLowerCase();
}
"""


if __name__ == "__main__":
    main()
