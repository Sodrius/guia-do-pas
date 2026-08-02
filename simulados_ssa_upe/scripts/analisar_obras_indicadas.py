"""Mede a incidencia historica das OBRAS INDICADAS pelo manual nas provas do
SSA 1 e do SSA 2, item a item, ano a ano e dia a dia.

Serve para responder duas perguntas do planejamento dos simulados:
  1. quantas questoes por prova costumam cobrar obra indicada (e quais obras);
  2. as obras aparecem no 2o dia?

Metodo: para cada prova, reconstroi o intervalo de cada item (estimulo + enunciado
+ alternativas) e procura, no texto do intervalo, as chaves de cada obra da lista
vigente naquele triennio (titulo distintivo ou sobrenome exclusivo do autor).
A lista vigente sai dos proprios manuais oficiais quando existem no corpus; para
os anos sem manual arquivado vale a lista do triennio mais proximo.
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
import unicodedata
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
PROVAS = ROOT / "corpus/provas_oficiais"
OUT = ROOT / "analysis/obras_indicadas_historico.csv"

_spec = importlib.util.spec_from_file_location(
    "_rec", ROOT / "scripts/analisar_recursos_espelhos.py")
_rec = importlib.util.module_from_spec(_spec)
sys.modules["_rec"] = _rec
_spec.loader.exec_module(_rec)


def norm(s: str) -> str:
    """Sem acento, minusculo e com toda pontuacao virando espaco.

    As referencias bibliograficas das provas vem com espacamento irregular
    ("MATOS,Gregorio de."); achatar a pontuacao faz a chave casar do mesmo
    jeito na forma direta e na invertida.
    """
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s))


# --------------------------------------------------------------- as listas ---
# (rotulo curto, chaves de titulo, chaves de autor exclusivas)
OBRAS = {
    # SSA 1 -- triennio 2016/2018, valeu das provas 2017 a 2022
    "S1A": [
        ("Cartas Chilenas (Gonzaga)", ["cartas chilenas"], ["gonzaga"]),
        ("Antologia (Gregorio de Matos)",
         ["gregorio de matos", "matos gregorio"], []),
        ("Cronistas do Descobrimento", ["cronistas do descobrimento"], ["olivieri"]),
        ("Terra Papagalli", ["terra papagalli"], ["papagalli", "torero"]),
        ("Auto da Barca do Inferno (Gil Vicente)",
         ["barca do inferno"], ["gil vicente", "vicente gil"]),
    ],
    # SSA 1 -- lista nova, provas 2023 em diante
    "S1B": [
        ("Marilia de Dirceu / Cartas Chilenas (Gonzaga)",
         ["marilia de dirceu", "cartas chilenas"], ["gonzaga"]),
        ("Poemas Escolhidos (Gregorio de Matos)",
         ["poemas escolhidos", "gregorio de matos", "matos gregorio"], []),
        ("Boca do Inferno (Ana Miranda)",
         ["boca do inferno"], ["ana miranda", "miranda ana"]),
        ("O Karaiba (Munduruku)", ["karaiba"], ["munduruku"]),
        ("Cronistas do Descobrimento", ["cronistas do descobrimento"], ["olivieri"]),
        ("Autos e farsas de Gil Vicente",
         ["autos e farsas", "barca do inferno"], ["gil vicente", "vicente gil"]),
    ],
    # SSA 2 -- lista antiga (manuais 2020/2021), valeu ate 2023
    "S2A": [
        ("Antologia de poesia brasileira: Romantismo",
         ["antologia de poesia brasileira"], ["castro alves", "alves castro"]),
        ("Senhora (Jose de Alencar)", [], ["alencar"]),
        ("Memorias Postumas de Bras Cubas", ["memorias postumas", "bras cubas"], []),
        ("O cortico (Aluisio Azevedo)",
         ["cortico"], ["aluisio azevedo", "azevedo aluisio"]),
        ("Memorias de um Sargento de Milicias",
         ["sargento de milicias"], ["manoel antonio de almeida"]),
    ],
    # SSA 2 -- lista nova (manual 2027; assumida de 2024 em diante)
    "S2B": [
        ("Senhora (Jose de Alencar)", [], ["alencar"]),
        ("Poetas negras brasileiras (Jarid Arraes)",
         ["poetas negras brasileiras"], ["jarid arraes", "arraes jarid"]),
        ("Dom Casmurro", ["dom casmurro"], []),
        ("Memorias Postumas de Bras Cubas", ["memorias postumas", "bras cubas"], []),
        ("O cortico (Aluisio Azevedo)",
         ["cortico"], ["aluisio azevedo", "azevedo aluisio"]),
        ("Contos africanos dos paises de lingua portuguesa",
         ["contos africanos"], ["braganca"]),
        ("Antologia de poesia brasileira: Romantismo",
         ["antologia de poesia brasileira"], ["goncalves de magalhaes", "magalhaes goncalves"]),
        ("Ursula (Maria Firmina dos Reis)", ["ursula"], ["firmina"]),
    ],
}


def lista_vigente(fase: str, ano: int) -> str:
    if fase == "SSA1":
        return "S1A" if ano <= 2022 else "S1B"
    return "S2A" if ano <= 2023 else "S2B"


# --------------------------------------------------------------- ancoragem ---
def anchors_genericos(doc: fitz.Document):
    """Marcadores 1..45 na margem esquerda, validados pela sequencia editorial.

    A validacao por sequencia descarta numeros de tabela, formula e lista. Nos
    dias com bloco bilingue a segunda versao (espanhol) e' naturalmente pulada,
    o que nao afeta a contagem de obras (que ficam em Portugues/Literatura).
    """
    cands = []
    for pi in range(1, len(doc) - 1):
        for w in doc[pi].get_text("words"):
            m = re.fullmatch(r"(\d{1,2})\.", w[4])
            # Ate 200pt para alcancar item em coluna direita; o filtro de
            # verdade e' a sequencia.
            if m and w[0] < 200 and 1 <= int(m.group(1)) <= 45:
                cands.append({"n": int(m.group(1)), "page": pi, "y": w[1]})
    cands.sort(key=lambda c: (c["page"], c["y"]))
    # Subsequencia crescente em ordem de leitura: aceita o candidato quando ele
    # e' o proximo numero esperado (ou pula no maximo um marcador ausente, que
    # acontece quando o numero vem sem ponto ou dentro de uma imagem).
    sel, esperado = [], 1
    for c in cands:
        if esperado > 45:
            break
        if c["n"] in (esperado, esperado + 1):
            sel.append((str(c["n"]), c["n"], c["page"], c["y"]))
            esperado = c["n"] + 1
    return sel


def texto_do_span(doc, rects):
    partes = []
    for pi, r in rects:
        partes.append(doc[pi].get_text(clip=r))
    return norm(" ".join(partes))


def obras_no_texto(txt: str, lista: str):
    achadas = []
    for rotulo, titulos, autores in OBRAS[lista]:
        if any(t in txt for t in titulos) or any(a in txt for a in autores):
            achadas.append(rotulo)
    return achadas


def main(anos=range(2017, 2027), fases=("SSA1", "SSA2")):
    linhas = []
    for fase in fases:
        for ano in anos:
            lista = lista_vigente(fase, ano)
            for dia in (1, 2):
                pdf = PROVAS / fase / str(ano) / f"{fase}_{ano}_Prova_Dia{dia}.pdf"
                if not pdf.exists():
                    print(f"  (sem arquivo) {fase} {ano} dia {dia}")
                    continue
                doc = fitz.open(pdf)
                if sum(len(p.get_text()) for p in doc) < 5000:
                    print(f"  (sem camada de texto) {fase} {ano} dia {dia}")
                    linhas.append(dict(fase=fase, ano=ano, dia=dia, numero_no_dia="",
                                       numero_global="", obras="",
                                       situacao="prova_escaneada_sem_texto"))
                    continue
                anchors = anchors_genericos(doc)
                if len(anchors) < 45:
                    print(f"  (ancoras {len(anchors)}/45) {fase} {ano} dia {dia}")
                spans = _rec.spans_for(doc, anchors)
                for (_, n, _, _), rects in zip(anchors, spans):
                    achadas = obras_no_texto(texto_do_span(doc, rects), lista)
                    if achadas:
                        linhas.append(dict(
                            fase=fase, ano=ano, dia=dia, numero_no_dia=n,
                            numero_global=n if dia == 1 else n + 45,
                            obras=" | ".join(achadas), situacao="ok"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        wr.writeheader()
        wr.writerows(linhas)
    print("->", OUT, len(linhas), "linhas")


if __name__ == "__main__":
    main()
