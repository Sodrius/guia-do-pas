#!/usr/bin/env python3
"""Os quatro alvos que compõem "dificuldade" e o que cada um mede.

"Dificuldade" não é uma coisa só, e os microdados permitem separar quatro
grandezas distintas que costumam ser confundidas:

- `taxa_acerto`: a dificuldade real. Quantos acertaram de fato.
- `taxa_omissao`: a dificuldade percebida. Quantos olharam e deixaram em branco,
  sem nem tentar. É a medida mais próxima de "o aluno bateu o olho e desistiu",
  e é independente de acertar: existe item que quase ninguém acerta mas todo
  mundo tenta, e item fácil que assusta pela aparência.
- `tri_b`: a dificuldade calibrada do Inep, na escala de proficiência. Não
  depende de quem fez a prova naquele ano, então é a mais comparável entre
  edições.
- `tri_a`: o poder de separação. Item com `a` alto distingue quem sabe de quem
  não sabe; com `a` baixo, acerto e erro se espalham por todos os níveis, o que
  costuma indicar item confuso ou com pegadinha de leitura.

Um estimador útil para montar prova precisa dos quatro, porque as decisões são
diferentes: `taxa_acerto` diz se a prova vai ficar dura demais, `taxa_omissao`
diz se o item vai desanimar o aluno, e `tri_a` diz se ele serve para diferenciar.
"""
from __future__ import annotations

ALVOS = {
    "taxa_acerto": {
        "rotulo": "dificuldade real",
        "descricao": "proporção de quem acertou entre quem respondeu",
        "faixa": (0.0, 1.0),
        "sentido": "maior é mais fácil",
    },
    "taxa_omissao": {
        "rotulo": "dificuldade percebida",
        "descricao": "proporção de quem deixou em branco sem tentar",
        "faixa": (0.0, 1.0),
        "sentido": "maior é mais intimidante",
    },
    "tri_b": {
        "rotulo": "dificuldade calibrada",
        "descricao": "parâmetro b oficial do Inep, na escala de proficiência",
        "faixa": (-4.0, 5.0),
        "sentido": "maior é mais difícil",
    },
    "tri_a": {
        "rotulo": "poder de separação",
        "descricao": "parâmetro a oficial do Inep",
        "faixa": (0.0, 6.0),
        "sentido": "maior separa melhor quem sabe de quem não sabe",
    },
}

PRINCIPAL = "taxa_acerto"
