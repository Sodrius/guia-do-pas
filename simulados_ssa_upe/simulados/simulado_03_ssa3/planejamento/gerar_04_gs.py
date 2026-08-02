#!/usr/bin/env python3
"""Gera templates/google_sheets/04_preencher_conteudo_ssa3.gs a partir de
conteudo_planejado_ssa3.csv — para não transcrever 204 linhas à mão."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CSV_PATH = Path(__file__).resolve().parent / "conteudo_planejado_ssa3.csv"
GS_PATH = ROOT / "templates/google_sheets/04_preencher_conteudo_ssa3.gs"

CAMPOS = ["id", "prova_espelho", "item_espelho", "print_espelho", "materia",
          "palavras_total", "palavras_sem_alt", "media_alt", "conteudo",
          "sugestao", "obra", "imagem", "textos_multiplos"]


def js_valor(v: str, numero: bool = False, booleano: bool = False):
    if booleano:
        return "true" if v == "True" else "false"
    if numero:
        return v if v else "''"
    return json.dumps(v, ensure_ascii=False)


def linha_js(row: dict) -> str:
    campos = [
        js_valor(row["id"]),
        js_valor(row["prova_espelho"]),
        js_valor(row["item_espelho"], numero=True) if row["item_espelho"] else "''",
        js_valor(row["print_espelho"]),
        js_valor(row["materia"]),
        js_valor(row["palavras_total"], numero=True) if row["palavras_total"] else "''",
        js_valor(row["palavras_sem_alt"], numero=True) if row["palavras_sem_alt"] else "''",
        js_valor(row["media_alt"], numero=True) if row["media_alt"] else "''",
        js_valor(row["conteudo"]),
        js_valor(row["sugestao"]),
        js_valor(row["obra"]),
        js_valor(row["imagem"], booleano=True),
        js_valor(row["textos_multiplos"], booleano=True),
    ]
    return "  [" + ", ".join(campos) + "],"


def main() -> None:
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    linhas_js = "\n".join(linha_js(r) for r in rows)

    template = '''/**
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
__LINHAS__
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
    return String(v || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '')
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
'''
    GS_PATH.write_text(template.replace("__LINHAS__", linhas_js), encoding="utf-8")
    print("gerado:", GS_PATH, "-", len(rows), "linhas de dados")


if __name__ == "__main__":
    main()
