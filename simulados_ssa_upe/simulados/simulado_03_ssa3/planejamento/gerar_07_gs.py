#!/usr/bin/env python3
"""Gera templates/google_sheets/07_preencher_palavras_ssa3.gs.

Preenche SÓ a coluna F ("Total de palavras por item") da aba SSA3, casando por
ID. Existe separado do 04 porque o 04 é anterior à recalibração de 2026-08-01 e
reescreveria o Conteúdo planejado, a Leve sugestão e as obras — que já estão
certos na planilha viva. Aqui não se toca em mais nada.

Fonte: corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv (Etapa C),
medido por medir_recursos_ssa3.py. As linhas de redação ficam de fora.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REC = ROOT / "corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv"
GS_PATH = ROOT / "templates/google_sheets/07_preencher_palavras_ssa3.gs"

CABECALHO = '''/**
 * Preenche a coluna F ("Total de palavras por item") da aba SSA3.
 *
 * Gerado por simulados/simulado_03_ssa3/planejamento/gerar_07_gs.py a partir de
 * corpus/processed/ssa_upe/ssa3/recursos_palavras_ssa3.csv — não editar o array
 * à mão; corrija a medição e regenere.
 *
 * Escreve EXCLUSIVAMENTE a coluna F, casando pelo ID da coluna A. Não mexe em
 * Conteúdo planejado, Leve sugestão, Obra, Imagem?, criador, Feito/Pronto nem
 * formatação — o 04 é anterior à recalibração de 2026-08-01 e não deve mais ser
 * rodado nesta aba. As duas linhas de redação ficam vazias, como já estavam.
 *
 * Idempotente: rodar duas vezes escreve o mesmo valor.
 */

var F7_PALAVRAS = {
%(pares)s
};

function preencherPalavrasSSA3() {
  var aba = SpreadsheetApp.getActive().getSheetByName('SSA3');
  if (!aba) throw new Error('Aba SSA3 nao encontrada nesta planilha.');

  var ultima = aba.getLastRow();
  var ids = aba.getRange(2, 1, ultima - 1, 1).getValues();
  var coluna = aba.getRange(2, 6, ultima - 1, 1).getValues();

  var escritos = 0;
  var semDado = [];
  for (var i = 0; i < ids.length; i++) {
    var id = String(ids[i][0]).trim();
    if (!id) continue;
    if (Object.prototype.hasOwnProperty.call(F7_PALAVRAS, id)) {
      coluna[i][0] = F7_PALAVRAS[id];
      escritos++;
    } else if (id.indexOf('-RED') === -1) {
      semDado.push(id);           // objetivo sem medicao: nao deveria acontecer
      coluna[i][0] = '';
    } else {
      coluna[i][0] = '';          // redacao: sem contagem, de proposito
    }
  }

  aba.getRange(2, 6, ultima - 1, 1).setValues(coluna);
  aba.getRange(2, 6, ultima - 1, 1).setNumberFormat('0');

  Logger.log('Coluna F preenchida em ' + escritos + ' itens.');
  if (semDado.length) Logger.log('SEM MEDICAO: ' + semDado.join(', '));
}
'''


def id_do_item(ano: str, dia: str, rotulo: str) -> str:
    prova = "1" if ano == "2025" else "2"
    if dia == "1":
        if rotulo.endswith("i"):
            q = rotulo[:-1].zfill(2) + "I"
        elif rotulo.endswith("e"):
            q = rotulo[:-1].zfill(2) + "E"
        else:
            q = rotulo.zfill(2)
    else:
        q = str(45 + int(rotulo)).zfill(2)
    return f"SSA3V{prova}-Q{q}"


def main() -> None:
    with REC.open(encoding="utf-8-sig", newline="") as handle:
        linhas = list(csv.DictReader(handle))

    pares = []
    for row in linhas:
        total = row["palavras_total"]
        if total == "":
            raise SystemExit(
                f"{id_do_item(row['ano'], row['dia'], row['rotulo'])} sem "
                "palavras_total — rode medir_recursos_ssa3.py antes."
            )
        pares.append(f'  "{id_do_item(row["ano"], row["dia"], row["rotulo"])}": {int(total)}')

    if len(pares) != 202:
        raise SystemExit(f"esperava 202 itens objetivos, vieram {len(pares)}")

    GS_PATH.write_text(CABECALHO % {"pares": ",\n".join(pares)}, encoding="utf-8")
    print(f"{len(pares)} itens -> {GS_PATH}")


if __name__ == "__main__":
    main()
