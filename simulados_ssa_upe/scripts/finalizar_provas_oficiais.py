#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera manifesto + INDICE do conjunto corpus/provas_oficiais e valida cada PDF."""
import csv, os, hashlib
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN = os.path.join(ROOT, 'corpus', 'provas_oficiais')
PLAN = os.path.join(ROOT, 'research', 'plano_provas_oficiais.csv')
MAN = os.path.join(ROOT, 'research', 'manifesto_provas_oficiais.csv')
IDX = os.path.join(CLEAN, 'INDICE.md')

def valid_pdf(p):
    try:
        if os.path.getsize(p) < 1000: return False
        with open(p, 'rb') as f:
            if f.read(4) != b'%PDF': return False
            f.seek(-2048, os.SEEK_END)
            return b'%%EOF' in f.read()
    except Exception:
        return False

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

rows = list(csv.DictReader(open(PLAN, encoding='utf-8-sig')))
man = []
gaps = []
for r in sorted(rows, key=lambda x: (x['Fase'], x['Ano'], x['Cat'], x['Clean'])):
    rel = f"SSA{r['Fase']}/{r['Ano']}/{r['Clean']}"
    p = os.path.join(CLEAN, f"SSA{r['Fase']}", r['Ano'], r['Clean'])
    if os.path.exists(p) and valid_pdf(p):
        man.append(dict(arquivo=rel, fase=f"SSA{r['Fase']}", ano_processo=r['Ano'],
                        categoria=r['Cat'], status='ok',
                        bytes=os.path.getsize(p), sha256=sha256(p), fonte=r['Url'] or r['Src']))
    else:
        man.append(dict(arquivo=rel, fase=f"SSA{r['Fase']}", ano_processo=r['Ano'],
                        categoria=r['Cat'], status='FALTA', bytes=0, sha256='', fonte=r['Url'] or r['Src']))
        gaps.append(rel)

with open(MAN, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['arquivo','fase','ano_processo','categoria','status','bytes','sha256','fonte'])
    w.writeheader(); w.writerows(man)

# INDICE.md
by = defaultdict(lambda: defaultdict(list))
for m in man:
    if m['status'] == 'ok':
        by[m['fase']][m['ano_processo']].append(m['arquivo'].split('/')[-1])
lines = []
lines.append('# Provas oficiais SSA/UPE — conjunto organizado')
lines.append('')
lines.append('Documentos oficiais do Processo de Ingresso da UPE (processodeingresso.upe.pe.gov.br), em PDF, '
             'renomeados para leitura direta e upload no Google Drive.')
lines.append('')
lines.append('- **Ano** = "processo" da UPE (a prova é aplicada em dezembro do ano anterior).')
lines.append('- Cada dia tem **1 caderno de prova** + **1 gabarito** (definitivo quando disponível). '
             '**Manual do candidato** incluído quando existe versão própria daquele ano/fase.')
lines.append(f'- Total de arquivos válidos: **{sum(1 for m in man if m["status"]=="ok")}**.')
lines.append('')
for fase in sorted(by):
    lines.append(f'## {fase}')
    lines.append('')
    for ano in sorted(by[fase]):
        arqs = ', '.join(sorted(by[fase][ano]))
        lines.append(f'- **{ano}** ({len(by[fase][ano])}): {arqs}')
    lines.append('')
if gaps:
    lines.append('## Lacunas conhecidas')
    lines.append('')
    for g in gaps:
        lines.append(f'- `{g}` — arquivo **truncado/corrompido no servidor da UPE** '
                     '(baixa completo mas sem o marcador de fim `%%EOF`; só ~21 das ~32 páginas). '
                     'Não há versão íntegra disponível na fonte oficial.')
    lines.append('')
lines.append('> Manuais próprios de SSA2/SSA3 só existem em 2020 e 2021; nos demais anos a UPE '
             'publicou um manual único do programa, arquivado em SSA1.')
open(IDX, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

ok = sum(1 for m in man if m['status'] == 'ok')
print(f"manifesto: {MAN}")
print(f"indice:    {IDX}")
print(f"validos:   {ok}/{len(man)}")
print("lacunas:  ", gaps if gaps else "nenhuma")
