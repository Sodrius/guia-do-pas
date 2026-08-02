# Estudo geral — SSA 3 (2017–2026)

Escrito em 31/07/2026. Organiza o documento por **ano do processo** (não ano de
aplicação nem triênio), no mesmo critério de `ESTUDO_GERAL_SSA1_2017_2026.md`.
Espelha o roteiro fechado em `docs/PLANO_ESQUELETO_SSA3.md`, Etapa 0.

## Resumo executivo

- O SSA 3 teve **dois regimes** na janela 2017–2026: **2017–2024**, disciplinar,
  100 questões (42+58); **2025–2026**, por área BNCC, 95 questões (45+50). A
  virada aconteceu no processo **2025**, não em 2023 como no SSA 1/SSA 2 — o
  SSA 3 ficou dois anos atrás dos irmãos na reforma curricular.
- **2025 e 2026 são os únicos espelhos válidos** para qualquer simulado novo:
  espelhar 2024 ou antes seria copiar um formato que a UPE não aplica mais.
- O corpus oficial (provas, gabaritos, manuais) está completo e íntegro para
  **2017–2027** (o manual 2027 é o programa vigente, não uma prova aplicada).
  A única lacuna de camada de texto é o **caderno de 2025 Dia 1**, escaneado —
  a segmentação por âncoras dele está em curso e travada em 17 posições sem
  âncora manual (ver `corpus/processed/ssa_upe/ssa3/processo_2025/diagnosticos/`).
- Isso limita o alcance deste estudo: as medições **item a item** (densidade,
  Pernambuco, obras) cobrem hoje **145 dos 190 itens dos dois espelhos**
  (2025 Dia 2 completo + 2026 Dia 1 e Dia 2 completos); **2025 Dia 1 (45 itens:
  Linguagens, Língua Estrangeira, Humanas) fica pendente** até a segmentação
  fechar. As seções abaixo marcam isso a cada ponto onde pesa.
- Dois fatos redesenham o espelho em relação ao SSA 1/SSA 2: o **Dia 2 domina**
  a prova (Matemática 23 + Natureza 27 = 50 dos 95 itens) e a densidade textual
  do SSA 3 é **mais alta e mais concentrada em Linguagens/Humanas** do que em
  Matemática/Natureza — o oposto do que a intuição "prova de vestibular" sugere.
- O SSA 3 usa a lista de obras indicadas de um jeito muito mais intenso do que
  o SSA 1/SSA 2: no espelho 2026, **7 das 10 obras indicadas aparecem citadas
  em oito itens seguidos** (Q3–Q17), não "1 a 4 por prova" como nos irmãos.

## Escopo e confiabilidade

Segue a mesma escala de evidência do estudo do SSA 1:

- **dado objetivo**: extraído diretamente do PDF oficial local (contagem de
  questões no gabarito, presença de "NULA", cabeçalhos de área/dia na prova,
  texto do manual/edital).
- **classificação automática**: produzida por script sobre o corpus local,
  conferida por amostragem ou por regra determinística (contagem de palavras
  por âncora, busca por palavra-chave de obra/Pernambuco, padrão de comando).
  Sujeita a revisão pontual — não é leitura humana item a item.
- **leitura humana**: item lido e confirmado neste estudo (poucos casos,
  citados nominalmente).
- **lacuna**: dado que este estudo não cobre ainda, por corpus incompleto
  (2025 Dia 1) ou por estar fora do escopo da Etapa 0 (matriz completa,
  cotas por matéria — isso é Etapa D, de outra conversa/etapa do plano).

Corpus local conferido em 31/07/2026: `corpus/provas_oficiais/SSA3/2017` a
`2026` (prova Dia 1, prova Dia 2, gabarito Dia 1, gabarito Dia 2 — completos
em todos os anos) + `SSA3/2020`, `2021`, `2026` (manuais históricos) + `2027`
(manual vigente). Nenhum arquivo `.part` encontrado nesta árvore.

## 1. Estrutura histórica — a virada de 2025

**Dado objetivo**, lido nos 20 gabaritos oficiais (2017–2026, 2 dias cada) e
nos 4 manuais extraídos (2020, 2021, 2026, 2027):

| | **2017–2024** | **2025–2026 (formato atual)** |
|---|---|---|
| Organização do programa | 12 disciplinas isoladas, cada uma com seu bloco no edital (ANEXO III) | 4 áreas BNCC, sem cabeçalho de disciplina dentro da área (ANEXO IV/V) |
| Dia 1 | **42 questões**: Língua Portuguesa 1–12 · Matemática 13–24 · Língua Estrangeira 25–34 · Filosofia 35–42 | **45 questões**: Linguagens e suas Tecnologias 1–23 (Português/Gramática/Literatura 1–17 + Língua Estrangeira 18–23) · Ciências Humanas e Sociais Aplicadas 24–45 |
| Dia 2 | **58 questões**: Biologia 1–10 · Química 11–20 · Física 21–30 · História 31–40 · Geografia 41–50 · Sociologia 51–58 | **50 questões**: Matemática e suas Tecnologias 1–23 · Ciências da Natureza e suas Tecnologias 24–50 |
| Total | **100** | **95** |
| Alternativas | 5 (A–E) | 5 (A–E) |
| Redação | sim, 0–10, 20–30 linhas, mín. 3 parágrafos | sim, mesmo formato |
| Duração | não confirmada nesta rodada (manuais de 2020/2021 não trazem a carga horária explícita no trecho extraído) | **4h30 por dia**, confirmada no texto do manual 2026 e 2027 (item 11.2) |

A obra "Sociologia" em 2017–2024 recebia só **8 questões** (35–42 seria
Filosofia isolada, mas o edital soma Filosofia+Sociologia em "08 questões
para as disciplinas de Filosofia e Sociologia" — na prática Filosofia fica
inteira no Dia 1 (35–42) e Sociologia inteira no Dia 2 (51–58, também 8),
sobrando os outros 5 blocos de Dia 2 com 10 cada). Confirmado batendo total:
12+12+10+8 = 42 (Dia 1); 10+10+10+10+10+8 = 58 (Dia 2).

**A virada estrutural (100→95, disciplinas→áreas) e a mudança da lista de
obras indicadas aconteceram juntas**, entre o manual de 2021 (última geração
do formato antigo lido) e o manual de 2026: a UPE reorganizou o programa por
Resolução curricular na mesma leva em que trocou a lista de leitura — ver
seção 9.

Nenhum dos 20 gabaritos, nem 2025 nem 2026, tem redação (a redação é aplicada
mas não gerou item objetivo — está fora do escopo de gabarito/contagem de
questões).

## 2. Decomposição operacional dos espelhos 2025 e 2026

**Classificação automática, curada por matéria conferida no gabarito**
(`corpus/processed/ssa_upe/ssa3/classificacao_raiox_ssa3.csv`, 189 de 190
posições qualificadas — a exceção é Matemática #23/2026, que tem matéria
recuperada pela posição do caderno mas conteúdo pendente porque está ausente
do raio-x bruto):

| Área | Itens por prova (2025 e 2026) |
|---|---|
| Linguagens (Português/Gramática/Literatura) | 17 |
| Língua Estrangeira (Inglês *ou* Espanhol) | 6 (posições 18–23, uma imagem cobre as duas opções de idioma) |
| Ciências Humanas e Sociais Aplicadas | 22 |
| Matemática e suas Tecnologias | 23 |
| Ciências da Natureza e suas Tecnologias | 27 |
| **Total** | **95** |

Idêntico nos dois anos — é a mesma grade oficial, só o conteúdo interno muda.
`metadados_itens.csv` confirma **95/95 recortes prontos para 2026** (ambos os
dias) e **50/50 para 2025 Dia 2**; **2025 Dia 1 não tem recortes nem
metadados ainda** (ver Escopo, acima) — a distribuição por área de 2025 Dia 1
é conhecida pelo cabeçalho do gabarito (Linguagens/Humanas), mas a matéria
fina por item (Português vs. Gramática vs. Literatura, ou qual bloco de
Humanas) ainda não está classificada posição a posição.

## 3. Extensão e densidade — quanto o elaborador precisa escrever

**Classificação automática**, medida sobre os **145 itens com recorte e
camada de texto disponíveis** (2025 Dia 2 completo, 2026 Dia 1 e Dia 2
completos — 2025 Dia 1 é lacuna, ver Escopo). Método: para cada item, o texto
entre a âncora do seu número e a âncora do próximo (as mesmas âncoras que
`scripts/segmentar_ssa3.py` usa para recortar a imagem), com a linha de fonte
("Disponível em... Acesso em...") removida e as 5 alternativas separadas pelo
marcador `a)`…`e)`. Um item (**2026, Dia 1, Q17**) foi **excluído por
contaminação de fronteira**: o intervalo entre a âncora "17" e a âncora "18"
inclui, além do item 17, a instrução "As questões de 18 a 23 avaliam..." e o
texto-base inteiro (~700 palavras, em inglês) que pertence à Língua
Estrangeira 18–20 — um bloco sem número próprio que o método simples de
âncora-a-âncora atribui erradamente ao item anterior. Isso é o mesmo problema
que a seção 5 (blocos de texto compartilhado) discute — **a medição fina de
palavras por item só fecha de verdade depois que a Etapa C tratar esses
blocos com fronteira própria**, não por âncora crua. Os números abaixo são
alvo de calibração, não limite rígido (mesma ressalva do estudo do SSA 1).

**Palavras totais por item** (texto-motivador + comando + as 5 alternativas,
excluída a linha de fonte), 144 itens válidos:

| | Todas as 3 provas medidas | 2025 Dia 2 | 2026 Dia 1 (sem Q17) | 2026 Dia 2 |
|---:|---:|---:|---:|---:|
| Média | 165,8 | 148,4 | 200,8 | 152,3 |
| Mediana | 146,0 | 133,0 | 178,0 | 143,0 |
| Mínimo | 19 | 43 | 54 | 19 |
| Máximo | 522 | 482 | 522 | 319 |

**Por matéria** (palavras totais, as 3 provas medidas juntas — Português
inclui o item 17 contaminado excluído do cálculo):

| Matéria | n | Média | Mediana |
|---|---:|---:|---:|
| Português | 16 | 275,9 | 245,5 |
| Língua Estrangeira | 6 | 212,8 | 185,5 |
| Biologia | 17 | 213,2 | 182,0 |
| Física | 16 | 183,2 | 169,5 |
| Química | 20 | 162,9 | 159,5 |
| Geografia | 9 | 157,7 | 173,0 |
| Filosofia | 1 | 204,0 | 204,0 |
| Sociologia | 10 | 130,7 | 137,0 |
| História | 3 | 127,3 | 128,0 |
| Matemática | 46 | 109,8 | 103,0 |

**Leitura**: Matemática é a matéria mais enxuta por item de longe (mediana
103, muitos itens sob 50 palavras — o enunciado é curto e o "peso" está na
conta, não no texto), enquanto Português/Língua Estrangeira/Biologia
carregam os itens mais longos (textos-base extensos). Isso é o oposto do
perfil do SSA 1 (onde Natureza tende a ser mais enxuta e Humanas mais densa,
mas sem essa distância tão grande) — no SSA 3, o Dia 2 tem duas faces bem
diferentes: Matemática enxuta convivendo com Biologia/Física/Química mais
verbosas dentro do mesmo dia.

**Palavras sem alternativas** (texto-motivador + comando): média 102,8,
mediana 89,5 (n=142, itens em que a separação automática das alternativas
funcionou). **Média de palavras por alternativa**: média 13,1, mediana 7,8
(n=138) — a maioria das alternativas é curta (número, palavra, frase curta);
a cauda longa vem de itens com alternativas em frase completa longa
(ver seção 4/anatomia).

**Distribuição por faixa** (palavras totais, 144 itens válidos):

| Faixa | Itens |
|---|---:|
| < 75 | 19 |
| 75–124 | 35 |
| 125–174 | 33 |
| 175–224 | 27 |
| 225–299 | 15 |
| 300+ | 15 |

**Pendência explícita**: 2025 Dia 1 (Linguagens 1–17, Língua Estrangeira
18–23, Humanas 24–45 — 45 itens) fica de fora dessas médias até a
segmentação fechar. Como esse bloco é justamente onde o texto costuma ser
mais longo (Português/LE), a média geral real do espelho 2025 completo
provavelmente fica **acima** dos 148,4 medidos hoje só com o Dia 2.

## 4. Anatomia do item

Tratada em documento próprio: `analysis/ANATOMIA_ITEM_SSA3.md`. Aqui fica só
o resumo que amarra com a extensão: os comandos mais comuns nos 145 itens
medidos são variações de "Considerando/Considere" (22 ocorrências) e "é
CORRETO afirmar" (13) — nenhuma ocorrência de comando negativo
("INCORRETA", "EXCETO") nos itens medidos, o mesmo padrão documentado para
SSA 1/SSA 2 em `ANATOMIA_ITEM_SSA.md`.

## 5. Blocos de texto compartilhado

**Classificação automática parcial + achado instrutivo.** O plano já tinha
uma medição preliminar (D1, feita sobre as 20 provas por busca textual de
chamadas explícitas como "Questões 01 e 02"): faixa de 0 a 4 blocos no Dia 1
e 0 a 1 no Dia 2, quase sempre pares, concentrados em Linguagens, com meta
adotada de 3 pares no Dia 1 + 1 par no Dia 2 + o bloco de LE dividido em
pares (ver `docs/PLANO_ESQUELETO_SSA3.md`, seção D.D1).

Este estudo soma um achado item a item, vindo do próprio processo de medir
palavras (seção 3): **2026, Dia 1, entre os itens 17 e 18, existe um bloco
sem número de questão próprio** — a instrução "As questões de 18 a 23 avaliam
o conhecimento de língua estrangeira..." seguida do texto-base em inglês
("The fundamental clash between artificial intelligence and teaching the
humanities") que sustenta os itens 18, 19 e 20. Ou seja, o SSA 3 tem pelo
menos uma classe de bloco compartilhado que **não carrega o próprio texto
dentro do primeiro item do grupo** (diferente do padrão "Texto 1 (para as
questões 2 e 3)" citado no plano) — o texto-base vem **depois** da instrução
e **antes** do primeiro item que o usa, como um bloco "solto" entre dois
números. Isso é uma armadilha real para qualquer script de recorte por
âncora-a-âncora (inclusive o `segmentar_ssa3.py`, que recorta imagem do
mesmo jeito: o crop do item 17 provavelmente está inflado com esse texto de
LE junto — vale conferir visualmente no PNG
`corpus/processed/ssa_upe/ssa3/processo_2026/itens/17_portugues_ssa3_2026.png`
quando for revisar os recortes).

**Pendência**: contagem fina de blocos por matéria/posição nos 145 itens
medidos não foi fechada nesta rodada — a Etapa D do plano é o lugar
combinado para essa medição completa, com decisão de meta.

## 6. Pernambuco item a item

**Classificação automática por palavra-chave** (Pernambuco, Recife, Olinda,
Petrolina, Capibaribe, Nordeste, frevo, maracatu, mamulengo, cordel, Zona da
Mata, Agreste, Sertão, Caruaru, Garanhuns, Jaboatão, Fernando de Noronha,
Confederação do Equador, Quilombo dos Palmares, Zumbi), rodada sobre os 145
itens com camada de texto (2025 Dia 2 + 2026 Dia 1 + 2026 Dia 2). **10
itens** com pelo menos uma marca:

| Ano | Dia | Item global | Matéria | Marca(s) |
|---|---|---:|---|---|
| 2025 | 2 | 55 | Matemática | Pernambuco |
| 2025 | 2 | 66 | Matemática | Nordeste |
| 2025 | 2 | 79 | Geografia | Recife |
| 2026 | 1 | 1 | Português | Recife (autora "recifense") |
| 2026 | 1 | 15 | Português | Recife, Petrolina, Sertão |
| 2026 | 1 | 43 | História | Recife, Olinda |
| 2026 | 1 | 44 | Geografia | Zona da Mata, Agreste |
| 2026 | 2 | 46 | Matemática | Nordeste |
| 2026 | 2 | 82 | Biologia | Pernambuco, Nordeste |
| 2026 | 2 | 87 | Biologia | Pernambuco, Capibaribe |

**Leitura**: 10 em 145 (6,9%) na amostra medida, espalhados por Humanas
(Geografia, História), Português e — de forma notável — **Matemática e
Natureza usam Pernambuco como pano de fundo de contexto** (enunciado de
problema ambientado em PE), não como o assunto do item. Bate com o que o
plano já registrava em D2 a partir de leitura textual das 20 provas
completas ("5 a 14 por prova, presentes em todos os anos, concentrados nas
Humanas, entrando na Natureza como contexto") — este estudo confirma o
padrão com atribuição de matéria e posição, ainda que só para os 145 itens
já processados. **Pendência**: 2025 Dia 1 fica de fora; como Humanas está
inteira nesse bloco (24–45), a contagem real de Pernambuco em Humanas
provavelmente está subestimada aqui.

## 7. O que cai no SSA 3 e não cai no ENEM

Este ponto já tinha lista-semente fechada no plano (seção D3, apurada sobre
o raio-x dos últimos 5 processos — não refeita neste estudo, só referenciada
aqui porque o roteiro da Etapa 0 pede o mesmo conteúdo):

| Área | Tópico | Evidência (itens em 5 anos, raio-x) |
|---|---|---|
| Química | Eletroquímica, reações orgânicas por mecanismo, isomeria, propriedades dos orgânicos | 12 · 11 · 6 · 7 |
| Matemática | Trigonometria no triângulo retângulo e funções trigonométricas | 10 · 7 |
| Física | Relatividade, indução eletromagnética com cálculo | 4 · 4 |
| Gramática | Gramática normativa (tempos e modos verbais, concordância, regência) | 3 + correlatos |
| Literatura | Escola literária com autor/obra (Modernismo, Vanguardas) | 11 · 2 |
| Filosofia/Sociologia | Autor e escola nomeados (Escola de Frankfurt, contratualismo) | 4 · 4 |
| Humanas | História e geografia de Pernambuco/Nordeste | ver seção 6 |

Todos são recortes que o ENEM raramente cobra com essa profundidade — o
próprio programa da UPE reforça isso: o manual 2027 tem um bloco de Química
inteiro (item 11 do Anexo V) chamado "Transformações químicas e energia —
eletroquímica" como tópico isolado, e Matemática tem "funções seno/cosseno/
tangente" como conteúdo próprio dentro do bloco de Números e Álgebra —
ambos nomeados explicitamente no programa vigente, não são inferência.

## 8. Dificuldade e anulações/mudanças de gabarito

**Dado objetivo**, lido nos 20 gabaritos definitivos oficiais (2017–2026,
título "GABARITO DEFINITIVO" em todos — ou seja, já pós-recurso):

| Processo | Nulas Dia 1 | Nulas Dia 2 | Total | % sobre o total de itens |
|---:|---|---|---:|---:|
| 2017 | Q17 (Matemática) | Q39 (História) | 2 | 2,0% |
| 2018 | — | Q2 (Biologia), Q26 (Física), Q43 (Geografia) | 3 | 3,0% |
| 2019 | — | Q20 (Química) | 1 | 1,0% |
| 2020 | Q15 (Matemática) | Q34 (História) | 2 | 2,0% |
| 2021 | Q16, Q23 (Matemática) | Q27 (Física) | 3 | 3,0% |
| 2022 | — | Q21 (Física) | 1 | 1,0% |
| 2023 | Q17, Q18 (Matemática) | Q8 (Biologia), Q27 (Física) | 4 | 4,0% |
| 2024 | — | Q17 (Química), Q22 (Física) | 2 | 2,0% |
| 2025 | Q34 (Ciências Humanas) | Q47 (Ciências da Natureza) | 2 | 2,1% |
| 2026 | — | Q36 (Ciências da Natureza) | 1 | 1,1% |

Nenhum dos 20 arquivos de gabarito traz texto de errata, nota de rodapé ou
narrativa de "anulação"/"alteração" fora da própria célula "NULA" na tabela —
o sinal de nulidade é só a substituição do valor da resposta por "NULA" no
gabarito já definitivo. Isso é diferente do que o estudo do SSA 1 encontrou
(que tinha "casos instrutivos" nomeados com o defeito específico de cada
questão, vindos de documentos de recurso à parte) — **para o SSA 3, os
documentos de resposta a recursos não foram baixados/lidos nesta rodada**;
esta tabela é só a contagem objetiva do gabarito. Física puxa a lista de
disciplinas mais anuladas (4 ocorrências em 10 anos), seguida de Matemática
(4, mas concentradas: 2 sozinha em 2023) — consistente com Física ser a
matéria de cauda mais longa e Matemática ter blocos de cálculo onde um dado
errado invalida a questão inteira.

**Publicação**: os gabaritos de 2025 (ambos os dias) trazem um rodapé
"Publicado em 11 de dezembro de 2024" — ausente em todos os outros anos;
não investigado o motivo nesta rodada (pode ser só o carimbo de emissão do
PDF, não uma mudança de processo).

## 9. Obras indicadas

**Dado objetivo (listas do manual) + classificação automática (uso nos
itens medidos).**

A lista de obras mudou completamente entre o regime disciplinar e o regime
por área, na mesma virada de formato:

| | 2020 e 2021 (idênticas) | 2026 e 2027 (idênticas) |
|---|---|---|
| Nome da seção no manual | "Literatura Brasileira" (dentro do ANEXO III, disciplina isolada) | "Leituras indicadas para o componente de Língua Portuguesa" |
| Nº de obras | 6 | 10 |
| Lista | Carrero, *A História de Bernarda Soledade* · Lispector, *A Hora da Estrela* · Melo Neto, *Morte e Vida Severina* · Ramos, *Vidas Secas* · Rosa, *Primeiras Estórias* · Suassuna, *A Farsa da Boa Preguiça* | Almeida, *A visão das plantas* · Andrade, *Vestida de preto e outros contos* · Evaristo, *Ponciá Vicêncio* · Rosa, *Recado do morro* · Jesus, *Quarto de despejo* · Krenak, *Futuro ancestral* · Lispector, *A paixão segundo G.H.* · Pedrosa, *Solo para vilarejo* · Pessoa, *Mensagem* · Vieira Júnior, *Torto arado* |
| Perfil | canône brasileiro clássico, 100% nacional, sem contemporâneos | mistura clássico (Pessoa, Lispector) com contemporâneo/afro-brasileiro/indígena/regional (Evaristo, Krenak, Jesus, Vieira Júnior, Pedrosa) |
| Extra só em 2020/2021 | "Sugestão de filmes" (4 títulos: *Baile Perfumado*, *Diários de Motocicleta*, *A Hora da Estrela*, *O Auto da Compadecida*) — não existe no manual 2026/2027 | — |

A lista de 2026/2027 é **idêntica** entre os dois manuais — não muda de novo
para quem presta em dezembro de 2026. Nota de qualidade do PDF: os dois
manuais grafam "PREDROSA, Cida" (a autora é **Cida Pedrosa**) — erro
tipográfico do próprio edital da UPE, repetido nos dois anos; vale manter o
nome certo nos materiais do simulado e não herdar o erro.

**Uso real nos itens medidos**: nos 45 itens de 2026 Dia 1 (Linguagens),
**7 das 10 obras indicadas aparecem citadas ou referenciadas em 7 itens
distintos, todos entre Q3 e Q17**:

| Item | Obra citada |
|---:|---|
| Q3 | Clarice Lispector, *A paixão segundo G.H.* |
| Q7 | Itamar Vieira Júnior, *Torto arado* |
| Q8 | Conceição Evaristo, *Ponciá Vicêncio* |
| Q9 | Carolina Maria de Jesus, *Quarto de despejo* |
| Q10 | Guimarães Rosa, *Recado do morro* |
| Q15 | Cida Pedrosa, *Solo para vilarejo* |
| Q17 | Ailton Krenak, *Futuro ancestral* (o texto-base do item, confirmado por leitura humana ao investigar a seção 5) |

Faltam nessa amostra: Djaimilia Pereira de Almeida, Mário de Andrade e
Fernando Pessoa — podem estar em 2025 Dia 1 (lacuna) ou simplesmente não
usadas neste espelho. **Nenhuma marca de obra em 2025 Dia 2 nem 2026 Dia 2**
(Matemática/Natureza) — bate com a regra "obra só entra no Dia 1" já
registrada no plano a partir do padrão do SSA 1/SSA 2.

Isso muda o que se espera do SSA 3 frente aos irmãos: `ANATOMIA_ITEM_SSA.md`
registra "de 1 a 4 obras por prova" para SSA 1/SSA 2; **o SSA 3 2026 usa 7
das 10 obras num único caderno**, quase uma obra por item na faixa Q3–Q17.
A leitura automática por palavra-chave não confirma se cada item é *sobre* a
obra ou só *usa a obra como pretexto* para outro conteúdo (a mesma distinção
que a decisão de 2026-07-31 sobre a cota do simulado já antecipa, ver plano
seção G) — os sete casos merecem conferência de 1 minuto cada antes de virar
"leitura humana" no lugar de "classificação automática".

## 10. Programa 2027 × raio-x — o que mudou frente ao que caía

**Dado objetivo (manual) cruzado com dado já apurado no plano (raio-x
2022–2026).** O manual vigente (SSA3/2027, Anexo V) organiza tudo em 4 áreas
BNCC sem cabeçalho de disciplina — a Química, por exemplo, aparece só como
os itens 9–11 dentro do bloco de Ciências da Natureza ("CTS e meio ambiente
das substâncias químicas", "Química orgânica — estrutura e reatividade",
"Transformações químicas e energia — eletroquímica"). Comparando com os
campeões do raio-x já levantados no plano (seção 1):

- **Química**: o programa nomeia exatamente os 3 blocos que dominam o
  raio-x (eletroquímica 12, reações orgânicas 11, propriedades dos
  orgânicos 7 em 5 anos) — o programa não é mais amplo que o que
  historicamente cai; **Química é a matéria mais previsível do SSA 3**
  (9 conteúdos distintos, raio-x do plano).
- **Matemática**: o bloco "Geometria, Grandezas e Medidas" nomeia
  explicitamente "relações métricas/trigonométricas" e "lei dos senos/
  cossenos" — bate com o campeão do raio-x (triângulo retângulo/
  trigonometria, 10 itens em 5 anos). O bloco de "Probabilidade, Estatística
  e Pensamento Computacional" é mais amplo no manual (histograma, box plot,
  fluxogramas, simulações computacionais) do que o que o raio-x mostra
  batendo com frequência (Probabilidade lidera com 9, o resto é mais raro) —
  **cauda longa real dentro do próprio bloco de Matemática, não só entre
  blocos**, o que reforça a leitura do plano de que Matemática (24 conteúdos
  distintos) é onde a camada de rotação (Etapa E) rende mais.
- **Ciências Humanas**: o manual não separa História/Geografia/Sociologia/
  Filosofia — são 23 blocos numerados misturando as quatro. O bloco 20
  ("Ética no mundo contemporâneo: biotecnologia e ética; Antropoceno") e o
  bloco 19 ("liberdade, direitos humanos e pensamento filosófico") são
  Filosofia disfarçada de Humanas genérica — **o programa oficial já não
  rotula Filosofia como disciplina**, o que explica por que o raio-x mostra
  Filosofia com só 25 itens em 5 anos (o menor volume entre as Humanas): não
  é que caia pouco, é que está fatiada dentro de blocos "Humanas" mais largos
  no BNCC e pode estar sendo subclassificada nas ferramentas que seguem
  rótulo de disciplina, não de área.
- **Artes**: o manual 2027 **não tem seção própria de Artes** — o único
  bloco correlato é "Desafios Artísticos e Culturais Globais: arte e cultura
  nos séculos XX e XXI, do eurocentrismo ao multiculturalismo", dentro de
  Humanas. Bate com o raio-x, que mostra Artes Visuais com **1 item em 5
  anos** — não é ruído de amostragem, é que o programa oficial não reserva
  espaço para a disciplina.
- **Sem obra fora de Português**: o manual não vincula as obras indicadas a
  nenhum bloco de Humanas ou Linguagens além do "componente de Língua
  Portuguesa" — mas a seção 9 mostra obra sendo usada como estímulo para
  itens de outras habilidades (ver Q7/*Torto arado*, cujo item cobra
  interpretação, não conhecimento da obra em si — a confirmar por leitura).

## Limitações e continuidade

- Este estudo cobre plenamente **2025 Dia 2 e 2026 (Dia 1 e Dia 2)** para as
  análises item a item (seções 3, 5, 6, 9); **2025 Dia 1 é lacuna** até a
  segmentação de `scripts/segmentar_ssa3.py` fechar as 17 âncoras manuais
  pendentes — quando isso acontecer, as seções 3, 6 e 9 devem ser
  recalculadas com os 190 itens completos, não só 145.
- A medição de palavras (seção 3) usa fronteira âncora-a-âncora simples;
  onde há bloco de texto sem número próprio (seção 5), ela superestima o
  item anterior. Um caso confirmado e excluído (2026 Q17); pode haver outros
  não detectados nas 3 provas medidas, e certamente há mais quando 2025
  Dia 1 entrar — a Etapa C do plano precisa de fronteira mais cuidadosa que
  esta, não só reaproveitar os números daqui.
- Anulações (seção 8) vêm só do gabarito definitivo; não foram lidos
  documentos de resposta a recursos para o SSA 3 nesta rodada — diferente do
  estudo do SSA 1, que tinha "casos instrutivos" com o defeito nomeado.
- A seção 7 (o que cai no SSA e não no ENEM) reaproveita a lista-semente já
  fechada no plano (raio-x de 5 anos apurado por outra etapa/conversa); este
  estudo não reprocessou o raio-x do zero.
- Dificuldade calibrada pelo modelo oficial (`calibracao_dificuldade/`) não
  foi rodada nesta etapa — fica para quando a Etapa H do plano precisar do
  alvo por item.
