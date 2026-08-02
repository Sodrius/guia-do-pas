# -*- coding: utf-8 -*-
"""
Gera os blocos TSV das colunas G (Ideia do item), H (Obra) e I (Habilidades BNCC)
para colar na planilha mestra.

Destinos:
  paste_GHI_SIM2.tsv    -> aba SSA1, colar em G96   (94 linhas)
  paste_GHI_SSA2V1.tsv  -> aba SSA2, colar em G2    (96 linhas)
  paste_GHI_SSA2V2.tsv  -> aba SSA2, colar em G98   (96 linhas)

Fonte: ideias_*.py (uma ideia por linha da planilha), com os ajustes de
ajustes_ssa.py aplicados por cima para aproximar da cara real da prova
(ver ANATOMIA_ITEM_SSA.md).
"""
import csv
import io
import os

import ajustes_ssa as AJ
import ideias_sim2
import ideias_ssa2v1
import ideias_ssa2v2

AQUI = os.path.dirname(os.path.abspath(__file__))

BLOCOS = [
    ("SIM2", "SSA1", 96, ideias_sim2.IDEIAS),
    ("SSA2V1", "SSA2", 2, ideias_ssa2v1.IDEIAS),
    ("SSA2V2", "SSA2", 98, ideias_ssa2v2.IDEIAS),
]

AREA_POR_MATERIA = {
    "Português": "Linguagens", "Arte": "Linguagens", "Educação Física": "Linguagens",
    "Inglês": "Linguagens", "Espanhol": "Linguagens",
    "Geografia": "Humanas", "História": "Humanas", "Filosofia": "Humanas",
    "Sociologia": "Humanas",
    "Matemática": "Matematica",
    "Física": "Natureza", "Química": "Natureza", "Biologia": "Natureza",
}


def materias_do_bloco(bloco):
    caminho = os.path.join(AQUI, "conteudo_planejado_%s.csv" % bloco)
    return {int(r["linha"]): r["materia"]
            for r in csv.DictReader(io.open(caminho, encoding="utf-8"))}


def ids_do_bloco(bloco):
    caminho = os.path.join(AQUI, "conteudo_planejado_%s.csv" % bloco)
    return {int(r["linha"]): r["id"]
            for r in csv.DictReader(io.open(caminho, encoding="utf-8"))}


def hash_estavel(*partes):
    h = 0
    for p in partes:
        for ch in str(p):
            h = (h * 131 + ord(ch)) % 1000003
    return h


def campo(ideia, nome):
    """Extrai um campo (ESTÍMULO/COMANDO/FOCO/ARMADILHA) da ideia."""
    marcas = ["ESTÍMULO:", "COMANDO:", "FOCO:", "ARMADILHA:"]
    i = ideia.find(nome + ":")
    if i < 0:
        return ""
    ini = i + len(nome) + 1
    fim = len(ideia)
    for m in marcas:
        j = ideia.find(m, ini)
        if j >= 0:
            fim = min(fim, j)
    return ideia[ini:fim].strip().rstrip(".").strip()


def aplicar_pares(bloco, banco, ids):
    """Reescreve os dois itens de cada par para dividirem o mesmo texto-base."""
    for (blk, a, b), (base, lado_a, lado_b) in AJ.PARES.items():
        if blk != bloco:
            continue
        for linha, lado, outro in ((a, lado_a, b), (b, lado_b, a)):
            comando, foco, armadilha = lado
            _, obra, hab = banco[linha]
            banco[linha] = (
                "ESTÍMULO: %s — texto-base compartilhado com o item %s. "
                "COMANDO: %s. FOCO: %s. ARMADILHA: %s." % (
                    base, ids[outro], comando, foco, armadilha),
                obra, hab)


def aplicar(bloco, banco_original):
    banco = dict(banco_original)
    ids = ids_do_bloco(bloco)
    materias = materias_do_bloco(bloco)

    # 2. estímulos reescritos (charges e itens que perdem a obra)
    for (blk, linha), nova in AJ.REESCRITAS.items():
        if blk == bloco:
            _, obra, hab = banco[linha]
            banco[linha] = (nova, obra, hab)

    # 1. textos-base compartilhados (depois das reescritas, para herdar o texto novo)
    aplicar_pares(bloco, banco, ids)

    # 3. obras excedentes
    for (blk, linha) in AJ.SEM_OBRA:
        if blk == bloco:
            ideia, _, hab = banco[linha]
            banco[linha] = (ideia, "", hab)

    for linha in sorted(banco):
        ideia, obra, hab = banco[linha]
        area = AREA_POR_MATERIA[materias[linha]]
        h = hash_estavel(bloco, linha, materias[linha])

        # 4. formato das alternativas
        if (bloco, linha) in AJ.JUSTIFICATIVA:
            fmt = AJ.FMT_JUSTIFICA
        elif area != "Matematica" and h % 5 in (0, 1):
            fmt = AJ.FMT_COMPLETA
        else:
            fmt = AJ.FMT_DIRETA
        ideia = ideia.rstrip() + " " + fmt

        # 5. habilidades: 3 a 5 códigos
        troca = AJ.HABILIDADES_SUBSTITUIDAS.get((bloco, linha), {})
        cods = [troca.get(c.strip(), c.strip()) for c in hab.split(";") if c.strip()]
        if h % 4 == 0 and len(cods) > 3:
            cods = cods[:3]
        elif h % 4 == 1:
            for extra in AJ.QUINTO_CODIGO[area]:
                if extra not in cods:
                    cods.append(extra)
                    break
        banco[linha] = (ideia, obra, "; ".join(cods))
    return banco


def main():
    for nome, aba, ini, base in BLOCOS:
        banco = aplicar(nome, base)
        linhas = sorted(banco)
        if linhas != list(range(ini, ini + len(linhas))):
            raise SystemExit("%s: linhas nao contiguas a partir de %d" % (nome, ini))
        out = []
        for l in linhas:
            campos = banco[l]
            for c in campos:
                if "\t" in c or "\n" in c or '"' in c:
                    raise SystemExit("%s L%d: caractere que quebra o TSV" % (nome, l))
            out.append("\t".join(campos))
        destino = os.path.join(AQUI, "paste_GHI_%s.tsv" % nome)
        io.open(destino, "w", encoding="utf-8", newline="").write("\n".join(out))
        print("%-8s -> aba %s, colar em G%d (%d linhas)" % (nome, aba, ini, len(out)))


if __name__ == "__main__":
    main()
