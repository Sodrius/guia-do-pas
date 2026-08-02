# Imagens, textos e obras indicadas nos espelhos — 2026-07-27

Dois assuntos, uma mesma leitura item a item das quatro provas-espelho
(SSA 1 processos 2025 e 2026; SSA 2 processos 2025 e 2026).

Scripts: `scripts/analisar_recursos_espelhos.py` e `scripts/analisar_obras_indicadas.py`.
Saídas: `analysis/recursos_espelhos.csv`, `analysis/marcacao_imagens_textos_por_id.csv`,
`analysis/obras_indicadas_historico.csv`, `analysis/plano_obras_indicadas_simulados.csv`.

---

## 1. Coluna "Imagem?" e coluna "2 ou + textos"

### Como foi medido

Para cada item reconstruí o intervalo real do espelho — do fim da alternativa `e)`
do item anterior até o fim da alternativa `e)` do próprio item. Esse intervalo é o
que o elaborador precisa reproduzir: inclui o estímulo (texto, figura, tabela) que
vem **antes** do número da questão.

Dentro do intervalo:

- **figuras** = imagens raster embutidas no PDF + manchas de tinta que sobram
  depois de apagar todas as palavras da página (é o que pega figura vetorial:
  gráfico, figura geométrica, esquema);
- **textos** = textos numerados citados pelo item ("Texto 3", "nos textos 1 e 2");
  quando a prova não numera, o número de fontes distintas no estímulo
  ("Disponível em", "Fonte:"), descontando crédito colado em figura, que é legenda.

### O que foi conferido a olho

A leitura automática erra de forma previsível: confunde tabela e tarja de seção
com figura, e ora funde ora reparte desenhos vetoriais. Por isso **82 itens foram
conferidos a olho** (74 por causa das figuras e mais 8 na revisão dos textos) e o
resultado da conferência manda sobre o automático
(`analysis/recursos_espelhos_conferencia_manual.csv`):

- todos os itens em que o detector acusou 2 ou mais figuras;
- todos os itens em que a única figura era vetorial (onde mora a confusão com tabela);
- os 45 itens do **SSA 2 / 2026 / Dia 2**, que é 100% escaneado e não tem camada
  de texto — nesses só a olho mesmo.

Correções típicas encontradas: tabela contada como imagem (SIM2-Q46, SIM2-Q59,
SSA2V2-Q84), tarja "CIÊNCIAS DA NATUREZA" contada como figura (SIM2-Q68,
SSA2V1-Q46), e sobra do item anterior no topo do recorte (SIM1-Q35, SIM2-Q15,
SIM2-Q34, SSA2V2-Q39).

### Regra de preenchimento

| figuras no espelho | valor na coluna Imagem? |
| --- | --- |
| 0 | `FALSE` |
| 1 | `TRUE` |
| 2 ou mais | o número (`2`, `3`, `4`, `5`) |

`2 ou + textos` = `TRUE` quando o item exige 2 ou mais textos distintos. **Conta
como texto todo bloco verbal autônomo do estímulo** — inclusive tirinha, charge e
letra de música, que têm conteúdo verbal próprio. Figura sem texto verbal (foto,
mapa, gráfico) entra só na coluna `Imagem?`, mesmo quando a prova a rotula como
"Texto N".

Na planilha, as duas colunas são caixa de seleção. Na `Imagem?` a validação aceita
valor inválido, então os itens com 2+ figuras mostram o número com o alerta laranja
no canto — que é justamente o caso que merece atenção.

### Resultado

| simulado | sem imagem | 1 imagem | 2 | 3 | 4 | 5 | itens com 2+ textos |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SIM1 (SSA 1 – 2025) | 39 | 46 | 2 | 1 | 1 | 1 | 6 |
| SIM2 (SSA 1 – 2026) | 49 | 32 | 6 | 1 | 1 | 1 | 4 |
| SSA2V1 (SSA 2 – 2025) | 52 | 35 | 3 | – | – | – | 7 |
| SSA2V2 (SSA 2 – 2026) | 43 | 43 | 4 | – | – | – | 3 |

### Revisão da coluna "2 ou + textos"

A primeira contagem estava errada em 8 itens, e o coordenador desconfiou disso
antes de qualquer conferência. Reli o enunciado dos 335 itens com camada de texto
procurando o comando do item ("Leia os textos", "os dois textos", "ambos os
Textos 4 e 5") em vez de confiar no rótulo `Texto N` que cai dentro do recorte.

Duas falhas sistemáticas apareceram:

- **falso positivo por vizinhança** — o rótulo ou a citação de um texto cai no
  recorte do item errado. As alternativas da Q7 do SIM1 citam "(Texto 4)" e
  "(Texto 5)", e isso vazou para a Q8, que usa só o Texto 6;
- **falso negativo sem numeração** — quando a prova não numera os textos, a
  contagem caía no número de marcadores de fonte, e um item que traz dois trechos
  sob uma única fonte (ou sem fonte) passava como um texto só.

| item | antes | depois | motivo |
| --- | ---: | ---: | --- |
| SIM1-Q08 | 3 | 1 | usa só o Texto 6; os ids 4 e 5 vieram das alternativas da Q7 |
| SIM1-Q59 | 1 | 2 | "Leia os textos": notícia do fractal + texto do Triângulo de Sierpinski |
| SIM1-Q66 | 1 | 2 | verbete sobre pixel + tirinha; o enunciado cobra "a tirinha e o texto" |
| SIM2-Q09 | 0 | 2 | "trechos de dois romances"; o enunciado fala em "dois excertos" |
| SIM2-Q10 | 2 | 1 | "O texto e as imagens": há um único texto verbal |
| SIM2-Q12 | 1 | 2 | "Observe os dois textos a seguir" (letra de música + soneto) |
| SSA2V1-Q15 | 2 | 1 | o "Texto 8" é uma foto de baile funk — 1 texto + 1 imagem |
| SSA2V2-Q11 | 2 | 1 | usa só o Texto 4; o rótulo do Texto 5 pertence ao item 12 |

O total geral não mudou (20 itens), mas quatro itens que estavam marcados não são
de dois textos e quatro que precisavam de marcação estavam de fora. As correções
ficaram em `recursos_espelhos_conferencia_manual.csv`, então uma nova rodada do
script as preserva.

Limite que continua de pé: os **45 itens do SSA 2 / 2026 / Dia 2** não têm camada
de texto e não passaram por esta releitura — valem a conferência a olho anterior.

Os itens com 4 e 5 figuras são sempre o mesmo desenho editorial: uma imagem em
cada alternativa (SIM1-Q69, SIM2-Q33) ou uma sequência numerada
(SIM1-Q55 "Figura 1 a 4", SIM2-Q18 quatro *slides*).

Ressalva na língua estrangeira: inglês e espanhol são duas versões do mesmo
número. A contagem usa o maior valor entre as duas versões, e as duas linhas
recebem o mesmo valor.

---

## 2. Obras indicadas

### Listas vigentes (manuais das provas aplicadas em 2026)

**SSA 1 – manual 2027 (SSA 1/2028, triênio 2025/2027) — 6 obras**

1. GONZAGA, Tomás Antônio. *Marília de Dirceu & Cartas Chilenas*
2. MATOS, Gregório de. *Poemas Escolhidos*
3. MIRANDA, Ana. *Boca do inferno*
4. MUNDURUKU, Daniel. *O Karaíba: uma História do pré-Brasil*
5. OLIVIERI; VILLA (Orgs.). *Cronistas do Descobrimento*
6. VICENTE, Gil. *Autos e farsas de Gil Vicente*

**SSA 2 – manual 2027 (SSA 2/2027, triênio 2024/2026) — 8 obras**

1. ALENCAR, José de. *Senhora*
2. ARRAES, Jarid. *Poetas negras brasileiras: uma antologia*
3. ASSIS, Machado de. *Dom Casmurro*
4. ASSIS, Machado de. *Memórias Póstumas de Brás Cubas*
5. AZEVEDO, Aluísio. *O cortiço*
6. BRAGANÇA, Albertino et al. *Contos africanos dos países de língua portuguesa*
7. MAGALHÃES, Gonçalves de et al. *Antologia de poesia brasileira: Romantismo*
8. REIS, Maria Firmina dos. *Úrsula*

### Quantas questões por prova cobram obra indicada (2017–2026)

| ano | SSA 1 dia 1 | SSA 1 dia 2 | SSA 2 dia 1 | SSA 2 dia 2 |
| --- | ---: | ---: | ---: | ---: |
| 2017 | 2 | 0 | 3 | 0 |
| 2018 | 3 | 0 | 3 | 0 |
| 2019 | 3 | 0 | 3 | 0 |
| 2020 | 2 | 0 | 3 | 1 |
| 2021 | 3 | 0 | 4 | 0 |
| 2022 | 6 | 0 | 3 | (sem arquivo) |
| 2023 | 3 | 0 | 6 | 0 |
| 2024 | 2 | 0 | 5 | 0 |
| 2025 | 1 | 0 | 0 | 0 |
| 2026 | 1 | 0 | 5 | (escaneada) |

**Média: SSA 1 = 2,6 questões por prova. SSA 2 = 3,6 questões por prova.**
O SSA 2 de 2025 é o único ano sem nenhuma obra da lista (usou Gonçalves Dias,
Mafalda, Fanon, Lélia Gonzalez).

### As obras caem no 2º dia?

**Praticamente nunca.** Em dez anos: zero ocorrências no 2º dia do SSA 1, e uma
única no SSA 2 — SSA 2/2020, Dia 2, Q25 (Biologia), que usou a adaptação em
quadrinhos de *O Cortiço*. É 1 em 36 questões com obra, ~3%.

**Consequência para os simulados: as questões de obra ficam todas no 1º dia**, no
bloco de Português/Linguagens. Uma aparição isolada no 2º dia seria fiel ao
histórico, mas não vale o custo de planejamento.

### Frequência por obra, nas listas atuais

SSA 1, provas 2023–2026 (4 provas, lista nova):

| obra | questões | média/prova |
| --- | ---: | ---: |
| Marília de Dirceu / Cartas Chilenas | 3 | 0,75 |
| Poemas Escolhidos (Gregório de Matos) | 2 | 0,50 |
| O Karaíba (Munduruku) | 2 | 0,50 |
| Cronistas do Descobrimento | 1 | 0,25 |
| Boca do inferno (Ana Miranda) | 0 | 0 |
| Autos e farsas de Gil Vicente | 0 | 0 |

SSA 2, provas 2024–2026 (3 provas, lista nova):

| obra | questões | média/prova |
| --- | ---: | ---: |
| Úrsula (Maria Firmina dos Reis) | 4 | 1,33 |
| O cortiço | 2 | 0,67 |
| Contos africanos | 2 | 0,67 |
| Dom Casmurro | 2 | 0,67 |
| Senhora | 1 | 0,33 |
| Memórias Póstumas de Brás Cubas | 1 | 0,33 |
| Antologia de poesia brasileira: Romantismo | 0 | 0 |
| Poetas negras brasileiras | 0 | 0 |

Nenhuma obra do SSA 1 chega a 1 questão por prova, e no SSA 2 só *Úrsula* passa.
Pela regra combinada — obra que cai menos de uma vez por prova entra assim mesmo
uma vez, para o aluno treinar todas —, cada simulado leva **uma questão por obra**:
6 questões no SIM2 e 8 em cada SSA 2. Fica acima do histórico (2,6 e 3,6), o que é
proposital: cobertura de estudo ganha da fidelidade estatística aqui.

Se quiser um reforço além do piso, o único caso com histórico que o justifica é
*Úrsula*, que poderia levar 2 questões em um dos dois simulados de SSA 2.

### Onde alocar (plano completo em `plano_obras_indicadas_simulados.csv`)

O espelho manda: cada prova tem poucos itens declaradamente literários (o SIM2 tem
três: Q4, Q7 e Q19). Com 6 e 8 obras para colocar, parte delas entra como
**texto-base** de um item não literário — o conteúdo planejado continua sendo o da
matriz, e a obra é o texto que sustenta o item.

**SIM2 (SSA 1 — espelho 2026)** — já tem Q4 (Gregório de Matos) e Q7 (Gonzaga).

| item | obra | conteúdo da linha (mantido) | função |
| --- | --- | --- | --- |
| Q19 | O Karaíba (Munduruku) | macrossistema literário em língua portuguesa | objeto de estudo |
| Q6 | Cronistas do Descobrimento | campo das práticas de estudo e pesquisa | texto-base (relato como fonte histórica) |
| Q13 | Autos e farsas de Gil Vicente | campo de atuação na vida pública | texto-base (sátira de poder e costumes) |
| Q15 | Boca do inferno (Ana Miranda) | elementos lexicais e relações de sentido | texto-base |

**SSA2V1 (SSA 2 — espelho 2025)** — já tem Q2, Q3, Q6, Q12.

| item | obra | conteúdo da linha (mantido) | função |
| --- | --- | --- | --- |
| Q4 | Úrsula | campo de atuação na vida pública | texto-base |
| Q8 | Poetas negras brasileiras (Arraes) | relações lógico-semânticas e coesão | texto-base |
| Q11 | Senhora (Alencar) | campo da vida pessoal | texto-base |
| Q14 | Dom Casmurro | coordenação e subordinação | texto-base |

**SSA2V2 (SSA 2 — espelho 2026)** — já tem Q2, Q4, Q8, Q9 e **Q13**.

A leitura da planilha pelo conector do Drive trunca a aba SSA2 na linha do
SSA2V2-Q10. Baixando a aba inteira em CSV (`gviz/tq?tqx=out:csv&sheet=SSA2`)
apareceu o que faltava, e o quadro mudou: o coordenador já pôs **O cortiço** no
**Q13, de Geografia** ("Planejamento urbano, desigualdade socioespacial e aspectos
ambientais"), e já reescreveu os conteúdos do Q8 e do Q9. Com isso o Q5 volta a
ficar livre e sobram três obras para alocar, não duas.

| item | obra | conteúdo da linha (mantido) | função |
| --- | --- | --- | --- |
| Q16 | Úrsula (Maria Firmina dos Reis) | estética romântica (foco do 2º ano) | objeto de estudo |
| Q7 | Contos africanos | marcadores discursivos, coesão e coerência | texto-base |
| Q14 | Dom Casmurro | texto argumentativo: tese, argumentos e contra-argumentos | texto-base |

Por que esses slots:

- **Úrsula no Q16** porque o espelho do V2 tem *dois* itens de estética romântica,
  Q2 e Q16. O Q2 já é de poesia (Antologia do Romantismo); o Q16 fica com o romance
  de 1859, e a obra entra como objeto de estudo, não como texto-base. É também o
  recorte oposto ao do SSA2V1-Q4, onde *Úrsula* sustenta um item de vida pública.
- **Contos africanos no Q7** porque conto curto é o texto ideal para marcadores
  discursivos e progressão de sentido. No V1 a mesma obra é objeto de estudo
  literário (Q3), então o enquadramento não se repete.
- **Dom Casmurro no Q14** porque a acusação de Bentinho é uma construção
  argumentativa completa — tese, indícios e contra-argumento silenciado. No V1 a
  obra serve à sintaxe (Q14 de lá), o que mantém os dois usos distintos.

### Auditoria do plano

- **Cobertura:** SIM2 6/6 obras do SSA 1; SSA2V1 8/8; **SSA2V2 8/8**. O SIM1, já
  fechado, tem só 3 das 6 (Matos, Cronistas, Miranda).
- **Repetição entre as duas provas de SSA 2:** dentro de cada prova não há obra
  repetida. Entre V1 e V2, as oito obras se repetem por construção — é a regra de
  cobertura. O que **não** pode repetir é o enquadramento, e depois desta rodada
  seis das oito obras têm recorte claramente diferente em cada versão (*O cortiço*
  chega a mudar de disciplina: literatura no V1, geografia no V2). Sobra **um** par
  com obra e conteúdo idênticos, V1-Q2 / V2-Q2 (Antologia do Romantismo, "estética
  romântica"), onde a diferenciação tem de vir do recorte do item. O par de Brás
  Cubas (V1-Q12 / V2-Q9) deixou de ser idêntico quando o coordenador detalhou o
  conteúdo do V2-Q9.
- **Disciplina:** todos os itens propostos são de **Português** no espelho, nos
  três simulados. A única obra em disciplina não-linguística é *O cortiço* no
  V2-Q13, alocação do próprio coordenador, e ela se sustenta: cortiço como objeto
  de urbanização e desigualdade socioespacial.
- **Dia:** todos são itens globais ≤ 45, ou seja, 1º dia.
- **Conteúdo pela matriz:** os itens propostos preservam o conteúdo já planejado,
  que é nome de matriz. Das três linhas que fugiam disso, duas já foram corrigidas
  pelo coordenador — SSA2V2-Q08 (era "Feminismo, não tá na matriz") e SSA2V2-Q09.
  **Resta o SSA2V1-Q12**, ainda com "Obra indicada: Memórias Póstumas de Brás Cubas
  (Machado de Assis)", que nomeia a obra e não o conteúdo; o V2-Q09 corrigido serve
  de modelo de redação.

### Pontos para o coordenador decidir

1. **SIM1-Q65 e SIM1-Q66 estão com *O Karaíba* na coluna Obra, e são questões de
   Matemática.** Ou a obra foi parar na linha errada, ou é resto de uma edição
   anterior. O SIM1 já está com os 90 itens feitos, então não mexi.
2. **SSA2V2-Q08 está com a referência informal "Senhora, jose de alencar"** na
   coluna Obra. Vale padronizar para "ALENCAR, José de. *Senhora*. São Paulo:
   Ática, 2019.", como nas demais linhas.
3. **SSA2V1-Q12** precisa do conteúdo renomeado pela matriz (ver acima).
4. O plano cobre **SIM2, SSA2V1 e SSA2V2** — os três simulados em produção. O SIM1
   entrou na medição de imagens/textos como referência, mas não recebeu proposta de
   obra por já estar fechado.
