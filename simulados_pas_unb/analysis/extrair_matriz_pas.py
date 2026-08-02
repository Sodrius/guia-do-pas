# -*- coding: utf-8 -*-
import json, sys, re, csv, collections

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FONTE = r"C:\Users\João Aurélio\.claude\projects\C--davi-sousa-o-mestre\db1fd92d-9876-4344-9b51-2d132c64efe1\tool-results\mcp-claude_ai_Google_Drive-read_file_content-1785500426814.txt"
SAIDA = r"C:\Users\JOOAUR~1\AppData\Local\Temp\claude\C--davi-sousa-o-mestre\db1fd92d-9876-4344-9b51-2d132c64efe1\scratchpad\matriz_pas.csv"

lines = json.load(open(FONTE, encoding="utf-8"))["fileContent"].split("\n")
starts = [i for i, l in enumerate(lines) if l.startswith("| :-:")]

RE_MERGED = re.compile(r"\\?\[merged\\?\]")


def clean(x):
    return RE_MERGED.sub("", x).replace("\\", "").strip()


def cel(l):
    return [clean(x) for x in l.split("|")][1:-1]


# indices das colunas por subprograma dentro de cada tabela
BLOCOS = {"PAS 3": 0, "PAS 2": 5, "PAS 1": 10}

out = []
for k, s in enumerate(starts):
    end = starts[k + 1] - 2 if k + 1 < len(starts) else len(lines)
    titulo = cel(lines[s + 1])[0]
    m = re.search(r"(V\d)\s*-\s*\((.+?)\)", titulo)
    versao, periodo = (m.group(1), m.group(2)) if m else (titulo, "")
    vistos = set()
    for l in lines[s + 4 : end]:
        if not l.startswith("|"):
            continue
        r = cel(l)
        if len(r) < 14:
            continue
        for sub, off in BLOCOS.items():
            mat, fr, con, obra = r[off], r[off + 1], r[off + 2], r[off + 3]
            if mat in ("", "Matéria") and not con and not obra:
                continue
            if mat == "Matéria":
                continue
            chave = (sub, mat, fr, con, obra)
            if chave in vistos:
                continue
            vistos.add(chave)
            out.append(
                {
                    "versao": versao,
                    "periodo": periodo,
                    "subprograma": sub,
                    "materia": mat,
                    "frente": fr,
                    "conteudo": con,
                    "obra": obra,
                }
            )

campos = ["versao", "periodo", "subprograma", "materia", "frente", "conteudo", "obra"]
with open(SAIDA, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=campos)
    w.writeheader()
    w.writerows(out)

pas1 = [r for r in out if r["subprograma"] == "PAS 1"]
print(f"{len(out)} linhas ({len(pas1)} do PAS 1) -> {SAIDA}\n")

for ver in ["V1", "V2", "V3", "V4", "V5"]:
    sub = [r for r in pas1 if r["versao"] == ver]
    if not sub:
        continue
    con = [r for r in sub if r["conteudo"]]
    obr = [r for r in sub if r["obra"]]
    print(f"=== {ver} ({sub[0]['periodo']}) — {len(con)} conteúdos + {len(obr)} obras")
    c = collections.Counter(r["materia"] for r in con)
    print("    conteúdos:", ", ".join(f"{k} {v}" for k, v in c.most_common()))
    o = collections.Counter(r["materia"] for r in obr)
    print("    obras    :", ", ".join(f"{k} {v}" for k, v in o.most_common()))
    print()

# crescimento longitudinal: o que é novo em cada versão
acum = set()
print("--- novidade por versão (conteúdos, PAS 1) ---")
for ver in ["V1", "V2", "V3", "V4", "V5"]:
    atual = {(r["materia"], r["conteudo"]) for r in pas1 if r["versao"] == ver and r["conteudo"]}
    novos = atual - acum
    repetidos = atual & acum
    print(f"{ver}: {len(atual):3d} disponíveis | {len(novos):3d} novos | {len(repetidos):3d} já vistos antes")
    acum |= atual
print(f"\nuniverso acumulado do ano (PAS 1): {len(acum)} conteúdos distintos")
obras_tot = {r["obra"] for r in pas1 if r["obra"]}
print(f"obras distintas no PAS 1 ao longo do ano: {len(obras_tot)}")
