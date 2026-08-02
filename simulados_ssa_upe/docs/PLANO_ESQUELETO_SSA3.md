# Plano — Esqueleto do SSA 3 (SSA3V1 e SSA3V2)

Escrito em 2026-07-31, revisado no mesmo dia com as decisões do coordenador.
Nada foi executado além do levantamento e do download do corpus faltante
(seção 1). Este documento é o combinado antes de agir.

## Contexto

Hoje estão em produção SIM2 (SSA 1), SSA2V1 e SSA2V2. O coordenador quer abrir
mais **duas provas do SSA 3**, no mesmo molde: espelho de uma prova real, uma
aba própria na planilha mestra, encomenda por item.

Mudanças de método pedidas para este ciclo:

1. **Não repetir item entre as duas provas.** Quando o conteúdo repetir (e vai
   repetir, porque prova de verdade repete campeão), a *Leve sugestão pro item*
   carrega o diferenciador.
2. **Abordagem longitudinal/transversal.** As duas provas juntas cobrem uma gama
   maior da matriz, sem virar decalque uma da outra. A régua continua o raio-x.
3. **Nova métrica de tamanho do item** (3 colunas, que passam a existir daqui
   pra frente): palavras totais, palavras sem alternativas, média por alternativa.
4. **Blocos de um texto para vários itens**, na dose que o SSA usa, com as células
   de sugestão **mescladas** no bloco.
5. **Corrigir o viés de amostragem da equipe**, que conhece ENEM melhor que SSA.
6. **Nada de redação neste ciclo** — fica para depois.

## 1. O que já foi levantado (fatos, não suposição)

**O SSA 3 mudou de formato no processo 2025.** Conferido nos gabaritos oficiais:

| | até 2024 | **2025 e 2026 (formato atual)** |
|---|---|---|
| Dia 1 | 42 itens, por disciplina | **45**: Linguagens Q1–17 · LE bilíngue Q18–23 · Humanas Q24–45 |
| Dia 2 | 58 itens | **50**: Matemática Q1–23 · Natureza Q24–50 |
| Total | 100 | **95** |

Sem redação em nenhum dos dois dias (conferido no texto dos cadernos).
Consequência: **os únicos espelhos válidos são Processo 2025 e Processo 2026** —
exatamente as duas provas pedidas. Espelhar 2024 seria copiar prova que não existe mais.

**Corpus:** o SSA3 2026 não estava no repositório (os links ficam em
`arquivos/ssa3_2026`, na raiz do site, não na página do processo2026 — por isso o
crawler passou batido). **Baixados e validados em 2026-07-31** para
`corpus/provas_oficiais/SSA3/2026/` (cadernos dia 1 e 2, gabaritos definitivos,
manual) e `SSA3/2027/` (**manual do SSA 3 2027**, atualizado em 22/07/2026 — é o
programa de quem faz a prova em dezembro, logo é ele a régua de conteúdo e de
obras, não o de 2026). O gabarito de 2026 confirma o formato atual: **45 + 50 = 95**.

**Camada de texto (define quanto OCR vai doer):**

| Prova | Páginas sem texto |
|---|---|
| SSA3 2025 Dia 1 | **24 de 32** — escaneada |
| SSA3 2025 Dia 2 | 0 |
| SSA3 2026 Dia 1 | 0 |
| SSA3 2026 Dia 2 | 0 |

Só o Dia 1 de 2025 exige OCR + âncoras manuais, como no SSA2.

**Raio-x:** cobre SSA 3 até o processo 2026. Janela de 5 processos (2022–2026) =
**531 itens, 150 conteúdos distintos**:

| Matéria | Itens (5 anos) | Conteúdos distintos | Campeões |
|---|---|---|---|
| Matemática | 81 | 24 | Triângulo retângulo/trigonometria (10), Probabilidade (9), Funções trigonométricas (7) |
| Geografia | 51 | 18 | Questão ambiental e saneamento (9), Nova ordem mundial/globalização (7) |
| Biologia | 48 | 17 | Desequilíbrios ambientais (7), Biotecnologia (5), Evolução (5) |
| Química | 48 | 9 | Eletroquímica (12), Reações orgânicas (11), Propriedades dos orgânicos (7) |
| Física | 46 | 24 | cauda longa — nenhum acima de 4 |
| Sociologia | 45 | 11 | Desigualdade, inclusão e trabalho (16) |
| Gramática | 44 | 12 | Compreensão e interpretação textual (21) |
| Inglês / Espanhol | 42 + 42 | — | interpretação |
| História | 32 | 13 | Ditadura Militar (8) |
| Filosofia | 25 | 9 | Ética e moral (5), Filosofia contemporânea (5) |
| Literatura | 23 | 8 | Modernismo (11) |
| Obras textuais | 3 | 2 | — |
| Artes Visuais | 1 | 1 | — |

Dois fatos que mudam o desenho em relação ao SSA 1/2: **o Dia 2 domina**
(Matemática 22–23 + Natureza 27 = metade da prova) e **Química é rasa e
concentrada** (9 conteúdos em 48 itens) enquanto **Física é cauda longa pura**
(24 conteúdos em 46). Não dá para tratar as duas do mesmo jeito.

**Planilha mestra** (`1_IjWTjLubIrClwGcfAMWYYDT2CHE3af9OgSUOzDUHbE`,
"Pagamentos das questões"): abas **SSA1**, **SSA2**, **PESSOAS**. Colunas dos
itens: `ID · Prova-espelho · Item do espelho · Print do espelho · Matéria ·
Conteúdo planejado · Leve sugestão pro item · Obra · Imagem? · 2 ou + textos ·
Habilidades BNCC · Nível (0 a 10) · Nº do criador · Criador · Feito · Pronto ·
R$ · Observações`. A PESSOAS tem pares "Itens feitos / Valor" para SSA1 V1, SSA1
V2, SSA2 V1 e SSA2 V2, *Total base* somando os quatro e linha de TOTAIS.

## 2. Números da encomenda — fechado

95 itens × 2 provas = 190 posições, mais o Espanhol como linhas próprias (6 por
prova): **202 itens objetivos** (101 por prova).

Mais **1 redação por prova**, como item extra: **204 linhas na aba** (102 por
prova). A redação vale **R$ 50**, contra R$ 30 do item objetivo — logo a conta da
prova deixa de ser "nº de itens × 30" e passa a somar os valores linha a linha
(ver J2). O SSA 3 real **não tem redação**: essas duas linhas são acréscimo do
simulado, não do espelho, e não entram na contagem de 95.

## 3. Etapas

### 0. Estudo aprofundado do SSA 3 — **em conversa própria**

Primeiro passo do ciclo, e o único que roda fora daqui: o coordenador vai abrir
**outra conversa** só para isso. O esqueleto inteiro se apoia neste estudo — a
Etapa D o consome e as Etapas E/F/G dependem das conclusões dele.

**Objetivo:** ter para o SSA 3 o que já existe para o SSA 1 — hoje há
`analysis/ESTUDO_GERAL_SSA1_2017_2026.md`, os recortes `ssa1_2017_2021.md` e
`ssa1_2022_2026.md` com as métricas em CSV, e a
`ANATOMIA_ITEM_SSA.md`. Para o SSA 3 não existe nada equivalente, e é por isso
que este plano ainda tem afirmação apoiada só no raio-x.

**O que o estudo precisa responder** (roteiro mínimo, espelhando o do SSA 1 mais o
que este ciclo exige):

1. **Estrutura histórica** ano a ano, 2017–2026, com a virada do processo 2025
   (42+58 = 100 → 45+50 = 95) documentada: o que mudou, quando e por quê.
2. **Decomposição dos dois espelhos** (2025 e 2026): matéria e área por item, por dia.
3. **Extensão e densidade**: palavras por item nas três medidas da Etapa C,
   imagens e textos por item — o perfil de tamanho que o elaborador tem que imitar.
4. **Anatomia do item do SSA 3**: comandos, estrutura das alternativas, gêneros de
   estímulo, tom por área — e o que **não** caracteriza (o SSA não usa comando
   negativo e quase não usa I/II/III nem V-F).
5. **Blocos de texto compartilhado** — a medição preliminar da D1 refeita item a
   item, com os anos escaneados resolvidos por OCR.
6. **Pernambuco item a item** — a proporção da D2 virando cota por matéria e posição.
7. **O que cai no SSA e não no ENEM** — a lista D3 fechada e justificada.
8. **Dificuldade** (pelo modelo de calibração) e **anulações / mudanças de gabarito**,
   com a taxonomia de falhas que serve de checklist de revisão.
9. **Obras**: como o SSA 3 cobra obra indicada, histórico de uso por prova.
10. **Programa 2027 × raio-x**: o que o manual novo mudou em relação ao que vinha caindo.

**Entregáveis:** `analysis/ESTUDO_GERAL_SSA3_2017_2026.md`,
`analysis/ssa3_metricas.csv` e `analysis/ANATOMIA_ITEM_SSA3.md`.

**O que a outra conversa já encontra pronto** (para não recomeçar do zero):
corpus oficial completo `corpus/provas_oficiais/SSA3/2017…2026` + manual 2027;
o raio-x com SSA 3 até o processo 2026; este plano; e os estudos do SSA 1 como
modelo de formato.

**Dependência real:** os itens 1, 2, 9 e 10 não dependem de nada. Os itens 3, 5 e
6 são **por item** e ficam muito melhores depois dos recortes da Etapa A — o ideal
é a Etapa A rodar em paralelo com o começo do estudo, e o estudo fechar antes da
Etapa E.

### A. Corpus e prints em `processed`

- Fechar downloads, validar `%%EOF` e atualizar `research/fontes.csv`,
  `links_ssa3_descobertos.tsv`, manifesto e `INDICE.md`
  (`scripts/finalizar_provas_oficiais.py`).
- Conferir o total de 2026 contra o gabarito (o raio-x tem 94 de 95 itens de
  2026 — falta um de Matemática; o gabarito baixado resolve).
- `scripts/segmentar_ssa3.py`, adaptado de `segmentar_ssa2.py` (âncoras em
  espaço de pixel, texto quando existe, OCR quando não). Saída:
  `corpus/processed/ssa_upe/ssa3/processo_{2025,2026}/itens/NN_materia_ssa3_ANO.png`
  + `metadados_itens.csv`.

### B. Matéria por item

Curadoria do raio-x → `corpus/processed/ssa_upe/ssa3/classificacao_raiox_ssa3.csv`,
conferida contra os cabeçalhos de área do gabarito. É o bloco fixo da aba (A–E).

### C. Recursos do espelho + métricas de palavras

- `Imagem?` e `2 ou + textos` pelas regras já fechadas: conta foto, gráfico, mapa,
  charge, tirinha, esquema e figura geométrica; **não** conta tabela, quadro de
  texto nem fórmula em linha. Blocos verbais contados **pelo comando do
  enunciado**, nunca pelo rótulo "Texto N" que cai no recorte.
- **Três colunas novas** (`Palavras (total)`, `Palavras s/ alternativas`,
  `Média palavras/alternativa`), medidas no item real do espelho, como alvo de
  tamanho para o elaborador:
  - *total* = texto-motivador + comando + as cinco alternativas;
  - *s/ alternativas* = texto-motivador + comando;
  - *média* = média das alternativas A–E;
  - token separado por espaço; **fora da conta**: número da questão, rótulos
    `A)`…`E)` e a **linha de fonte** ("Disponível em… Acesso em…") — decidido;
  - nas páginas sem texto (2025 Dia 1) o número vem de OCR e sai marcado como
    estimativa no relatório.

### D. Pesquisa ampla do que cai no SSA 3

Documento `analysis/PESQUISA_SSA3.md`, cruzando **raio-x 2022–2026** (frequência
real), **manual do SSA 3 2027** (programa vigente + obras) e **matriz**
(`1kOMuufMz5A-RK3yeTtNpbL9YzInCihXFcT_H0iQUdDw`, o universo do que pode cair).
Saída por matéria: **campeões**, **frequência média**, **está na matriz e quase
não cai**. Além disso, três recortes específicos deste ciclo:

**D1. Blocos de um texto para vários itens.** Medição nas 20 provas de SSA3
(2017–2026), contando as chamadas explícitas ("Questões 01 e 02", "para as
questões…"):

| | Dia 1 | Dia 2 |
|---|---|---|
| Faixa observada | 0 a 4 blocos | 0 a 1 bloco |
| Anos mais ricos | 2021 (4), 2022 (3), 2018 e 2023 (2) | 2022, 2023, 2024, 2025 (1) |

Quase sempre **pares** (dois itens por texto), concentrados em Linguagens; o
bloco de LE roda sobre poucos textos comuns. Nos anos escaneados a contagem
é piso, não teto. **Meta adotada: 3 pares no Dia 1 + 1 par no Dia 2 por prova,
mais o bloco de LE dividido em pares** — em linha com o que já foi adotado no
SSA 1/2 (4 pares por prova). Os pares de V1 e V2 caem em **posições diferentes**
e sobre **conteúdos diferentes** dos do espelho.

**D2. Conteúdo de Pernambuco.** Menções regionais (Pernambuco, Recife, Olinda,
Petrolina, Capibaribe, Nordeste, frevo/maracatu, Revolução Pernambucana…) por
prova, nas que têm camada de texto: **de 5 a 14 por prova**, presentes em
**todos** os anos. Concentram-se nas Humanas (Geografia, História, Sociologia),
aparecem em Literatura/Linguagens e entram na Natureza como contexto
(semiárido, Capibaribe, Fernando de Noronha). A contagem fina **por item** sai na
Etapa C, quando os recortes existirem — aí vira cota: mesma proporção do
histórico, distribuída nas mesmas matérias e posições em que o SSA costuma pôr.

**D3. O que cai no SSA e não cai no ENEM** (o viés de amostragem da equipe).
Lista-semente já sustentada pelo próprio raio-x dos últimos 5 processos:

| Área | Tópico | Evidência (itens em 5 anos) |
|---|---|---|
| Química | Eletroquímica, reações orgânicas por mecanismo, isomeria, propriedades dos orgânicos | 12 · 11 · 6 · 7 |
| Matemática | Trigonometria no triângulo retângulo e funções trigonométricas | 10 · 7 |
| Física | Relatividade, indução eletromagnética com cálculo | 4 · 4 |
| Gramática | Gramática normativa (tempos e modos verbais, concordância, regência) | 3 + correlatos |
| Literatura | Escola literária com autor/obra (Modernismo, Vanguardas) | 11 · 2 |
| Filosofia/Sociologia | Autor e escola nomeados (Escola de Frankfurt, contratualismo) | 4 · 4 |
| Humanas | História e geografia de Pernambuco/Nordeste | ver D2 |

Todos são coisas que o ENEM praticamente não cobra e o SSA cobra com
regularidade — é exatamente onde um elaborador com repertório de ENEM entrega
item fora do alvo. Vira aviso explícito na *Leve sugestão* desses itens.

### E. Conteúdo planejado com cobertura transversal

A distribuição de matérias por item é fixa (vem do espelho). Dentro de cada
matéria, os slots das duas provas são preenchidos em três camadas:

| Camada | Fatia | Regra |
|---|---|---|
| **Âncora** | ~55% | conteúdo com 4+ aparições em 5 anos. Entra **nas duas** provas — é o que faz parecer SSA de verdade — com recorte obrigatoriamente diferente. |
| **Rotação** | ~30% | conteúdo de frequência média (2–3 aparições). Entra em **uma só** das provas. É o que dobra a cobertura sem descaracterizar. |
| **Transversal** | ~15% | conteúdo da matriz/manual com 0–1 aparição no raio-x. 1–2 por matéria, dividido entre V1 e V2. É o curinga previsível. |

Ajuste por matéria: **Química** (9 conteúdos só) fica quase toda em âncora —
forçar variedade ali seria inventar prova que a UPE não faz; **Física** e
**Matemática** (24 conteúdos cada) é onde a rotação rende mais.

Metas verificáveis (o gerador não emite o TSV se falhar qualquer uma):
- **≥ 110 conteúdos distintos** somando V1 + V2 (contra ~65 se as duas fossem só campeões);
- **sobreposição V1 ∩ V2 ≤ 35%** dos slots;
- **zero** par (conteúdo + recorte) repetido entre as provas.

Gerador auditável em `simulados/simulado_03_ssa3/planejamento/`, no molde de
`gerar_conteudo_planejado.py` + `catalogo_manual.py` (nomenclatura do manual, não
o rótulo cru do raio-x), fontes congeladas em `planejamento/fontes/`, racional em
`RACIONAL_CONTEUDO_SSA3.md`.

### F. Leve sugestão pro item — curta e seletiva

Formato **curto**, no estilo que já está na planilha ("interpretação de poema",
"ironia e tirinha"). **Não** é preenchida em todo item: só onde muda o resultado.
Três gatilhos, usados com parcimônia:

1. **Risco real de colisão** — só nas poucas âncoras ou obras repetidas em que
   dois elaboradores poderiam entregar praticamente o mesmo recorte.
2. **Bloco de texto compartilhado** — apenas quando a coordenação precisar fixar
   a função comum do suporte; a nota estrutural não deve virar roteiro do item.
3. **Cota de Pernambuco** — nos itens escolhidos pela proporção histórica, na
   matéria e na posição em que o SSA costuma colocar.

Não preencher a coluna apenas porque existe um ângulo possível. A criatividade é
responsabilidade do elaborador: construir uma cobrança inovadora, com operação de
vestibular e sem copiar a perspectiva do espelho. Quando houver sugestão, ela é
uma frase curta de conteúdo — nunca uma explicação do planejamento.

### G. Obra — a cota precisa mudar

O **manual do SSA 3 2027 indica 10 obras** (lidas do manual baixado):

> Djaimilia Pereira de Almeida, *A visão das plantas* · Mário de Andrade,
> *Vestida de preto e outros contos* · Conceição Evaristo, *Ponciá Vicêncio* ·
> Guimarães Rosa, *Recado do morro* · Carolina Maria de Jesus, *Quarto de
> despejo* · Ailton Krenak, *Futuro ancestral* · Clarice Lispector, *A paixão
> segundo G.H.* · Cida Pedrosa, *Solo para vilarejo* · Fernando Pessoa,
> *Mensagem* · Itamar Vieira Júnior, *Torto arado*

São **10**, contra 6 no SSA 1 e 8 no SSA 2. A regra antiga ("1 questão por obra
em cada simulado") colocaria 10 itens de obra em 95 — mais de 10% da prova,
quando o SSA real usa de 1 a 4 por prova. Ficaria com cara de prova de literatura.

**Decidido (2026-07-31): 7 obras por prova**, 14 slots nas duas. As 10 obras são
cobertas (cada uma pelo menos uma vez) e as 4 repetições vão para as mais
importantes. Só no Dia 1 (histórico: zero obra no dia 2).

**Nem toda questão de obra é *sobre* a obra.** Na repetição, a obra entra como
**contextualização**: o texto-base sai dela, mas o item cobra outro tema —
compreensão textual, gramática, ou até Humanas. Isso vira regra no gerador:

- coluna `Obra` preenchida **+** `Conteúdo planejado` de outro tema;
- a `Leve sugestão` explicita o arranjo (ex.: *"trecho de Torto arado como base
  para item de coesão referencial"*);
- as duas ocorrências da mesma obra nunca cobram a mesma coisa — cai na mesma
  regra de não-repetição da Etapa E.

Critério de "mais importantes" para as 4 repetições: cruzar o peso no programa do
3º ano com a frequência do raio-x — Modernismo é o campeão de Literatura (11
itens em 5 anos) e o contemporâneo/afro-brasileiro vem logo atrás, o que puxa
Mário de Andrade, Guimarães Rosa, Clarice, Torto arado e Ponciá Vicêncio. Cida
Pedrosa (*Solo para vilarejo*, CEPE, Recife) conversa direto com a cota de
Pernambuco da D2 e é forte candidata a repetição por esse motivo. A lista final
sai no `RACIONAL_CONTEUDO_SSA3.md` para você aprovar.

### H. Habilidades BNCC e Nível

- Habilidades: **3–5 códigos BNCC por item**, só os códigos separados por `; `.
- Nível 0–10 pelo modelo oficial (`calibracao_dificuldade/scripts/calibrar.py`),
  como alvo, ancorado em itens reais já calibrados, com selo de estimativa provisória.

**Fora deste ciclo:** o planejamento da redação (proposta, texto motivador,
critérios de correção) fica para uma leva posterior. Só existe a **linha na
planilha** para atribuir criador e pagar (Etapa I).

### I. Planilha

- `templates/google_sheets/adicionar_ssa3.gs` **duplica a aba SSA2** para nascer
  com formatação idêntica (cores, larguras, congelamento, caixas de seleção,
  formatação condicional verde/roxa, validação do Nº do criador, fórmula do R$),
  limpa as linhas e escreve os 202 itens.
- **Antes de gerar**, auditar a formatação viva da SSA1/SSA2 pelo próprio Apps
  Script (larguras, fórmulas, regras condicionais, validações) — para a SSA3 sair
  igual de verdade, não "parecida".
- **Três colunas novas** de palavras, com o tratamento visual das colunas de
  referência (cálculo automático, não campo de digitação).
- **Uma linha de redação por prova** (`SSA3V1-RED` e `SSA3V2-RED`), no fim de cada
  bloco: `Matéria` = *Redação*, `Prova-espelho` e `Item do espelho` vazios (não vem
  do espelho), colunas de recurso e de palavras em branco. Serve só para atribuir
  criador e pagar — o planejamento da redação em si fica para depois. Vale
  **R$ 50**, lido da `_CONFIG` como preço próprio do tipo *Redação*.
- **Mesclagem** da coluna *Leve sugestão pro item* nas linhas de cada bloco de
  texto compartilhado. Atenção: célula mesclada atravessa linhas, e a formatação
  condicional de *Feito*/*Pronto* pinta linha inteira — conferir na releitura que
  o verde/roxo continua legível no bloco.
- Entrego o `.gs` para você rodar (dirigir a UI do Sheets pelo navegador não
  funciona neste ambiente; leitura ao vivo continua pelo gviz).

### J. Arrumar a aba de pagamentos (PESSOAS)

Estado atual: `Nº · Nome · Chave/forma de pagamento · Itens feitos SSA1 V1 ·
Valor S1 · Itens feitos SSA1 V2 · Valor S2 · Itens feitos SSA2 V1 · Valor SSA2 V1 ·
Itens feitos SSA2 V2 · Valor SSA2 V2 · Total base · Haverá bônus? · Percentual do
bônus · Valor bônus · Total com bônus · Pago`. 10 pessoas preenchidas, linhas 11–30
vazias, TOTAIS no rodapé (94 · 94 · 96 · 75 itens, R$ 10.770 de base).

#### J1. O que está quebrado (lido na aba, 2026-07-31)

**O bônus é três colunas contando três histórias diferentes.** As contas não fecham:

| Pessoa | Total base | Haverá bônus? | Percentual | Valor bônus | Deveria ser |
|---|---|---|---|---|---|
| Arthur Dioclecio | R$ 4.200 | FALSE | 0 | **R$ 300** | R$ 0 |
| Luiz Pedro | R$ 3.300 | FALSE | 12% | **R$ 372** | R$ 396 |
| Mariana Kaori | R$ 150 | FALSE | 25% | R$ 0 | R$ 37,50 |
| Gabriel Barros | R$ 450 | FALSE | 8% | R$ 0 | R$ 36 |
| Iago Cardoso | R$ 180 | FALSE | 0 | **R$ 20** | R$ 0 |

Ou seja: `Haverá bônus?` está **FALSE em todo mundo** e mesmo assim três pessoas
têm bônus; onde há percentual o valor não corresponde (12% de 3.300 = 396, está
372); onde há valor não há percentual. O `Valor bônus` está sendo **digitado à
mão** e o TOTAIS (R$ 692) só soma o que foi digitado. Do jeito que está, a
planilha não sabe quanto ela mesma deve — e isso é o que dá briga na hora de pagar.

**Outros pontos:**

1. **Nomes inconsistentes.** `Itens feitos SSA1 V1` está pareado com `Valor S1`
   (e `SSA1 V2` com `Valor S2`), enquanto o SSA2 usa `Valor SSA2 V1/V2`. Padronizar
   tudo em `SSA1 V1 · SSA1 V2 · SSA2 V1 · SSA2 V2 · SSA3 V1 · SSA3 V2`.
2. **`Pago` é uma caixa só para o acumulado.** Arthur tem R$ 4.500 de **duas**
   provas numa linha só: se você pagar o SSA1 V1 e ainda não o V2, não há onde
   registrar. Falta pagamento por lote e falta **data**.
3. **Duas pessoas sem chave de pagamento** — Luiz Pedro (R$ 3.672) e Caio Macabu
   (R$ 1.950) já acumulam valor e a coluna está vazia. A coluna também mistura CPF,
   telefone e e-mail sem dizer o tipo da chave PIX.
4. **O valor do item (R$ 30) está fixo dentro da fórmula de cada linha** das abas
   de itens. Reajustar o preço hoje significa mexer em 200+ fórmulas.
5. **Linhas 11–30 vazias** carregando `FALSE`/`0`, entrando nas somas e na leitura.
6. **A conta por simulado não aparece por prova** — o TOTAIS mostra o agregado,
   mas não "quanto custou o SIM2", que é o número de fechar mês.

> **Passo zero:** um `.gs` só de leitura que despeja fórmulas, formatos e regras
> condicionais da PESSOAS. O que está acima veio dos **valores** (é o que o export
> entrega); antes de reescrever qualquer fórmula eu quero ver as que existem, para
> não apagar algo seu que eu não enxerguei.

#### J2. O conserto

- **Bônus vira um cálculo só:** `Valor bônus = SE(Haverá bônus?; Total base ×
  Percentual; 0)`, célula cinza (não editável), e o percentual continua na lista
  (0% · 8% · 12% · 25%). Os três valores digitados hoje (300 · 372 · 20) eu trago
  para a aba nova de ajustes manuais, com o motivo — não somem, ficam explícitos.
- **Coluna `Ajuste manual (R$)` + `Motivo`**, para o caso legítimo de pagar algo
  fora da regra sem quebrar a fórmula.
- **Nomes padronizados** e o `Total base` somando os **seis** simulados.
- **Preço numa aba `_CONFIG`** (R$ por item, por simulado, mais o preço da
  **redação = R$ 50**), com as fórmulas das abas de itens lendo dela. Reajuste
  vira uma célula.
- **`Valor <prova>` na PESSOAS passa a ser `SOMASE` do R$ real da aba de itens**,
  não `nº de itens × 30`. É o que faz a redação de R$ 50 (e qualquer preço
  diferente no futuro) entrar certo na conta sem gambiarra.
- **Pagamento por lote na criação também:** o `Pago` único vira **seis caixas**
  (`Pago SSA1 V1` … `Pago SSA3 V2`), na mesma lógica do bloco de revisão que você
  montou — dá para quitar uma prova e deixar a outra em aberto.
- **Chave de pagamento** ganha coluna `Tipo de chave` (CPF · Telefone · E-mail ·
  Aleatória) e realce amarelo quando houver valor a pagar e a chave estiver vazia.
- **Subtotal por simulado** na linha de TOTAIS, separando criação e revisão.

#### J3. Os dois simulados novos

Pares `Itens feitos SSA3 V1` / `Valor SSA3 V1 (R$)` e `SSA3 V2`, com o *Total base*
passando a somar os seis.

#### J4. Bloco de revisão — no formato que o coordenador montou

Em 2026-07-31 ele criou o bloco no rodapé da própria PESSOAS. **Adotar esse
formato** (a aba separada que eu tinha proposto fica descartada):

| revisões | valor pagamento | ssa1 v1 pt1 | ssa1 v1 pt2 | ssa1 v2 pt1 | ssa1 v2 pt2 | … | ssa3 v2 pt2 | total |
|---|---|---|---|---|---|---|---|---|
| raquel | 300,00 | ☐ | ☐ | ☐ | ☐ | … | ☐ | *(fórmula)* |
| augusto | 150,00 | ☐ | ☐ | ☐ | ☐ | … | ☐ | *(fórmula)* |

Uma linha por revisor · **valor fechado por parte**, que varia por pessoa (Raquel
R$ 300, Augusto R$ 150) · 12 caixas = **6 provas × 2 partes** · total à direita.
Já contempla `ssa3 v1` e `ssa3 v2`. As abas de itens **não mudam** — nada de
coluna de revisor linha a linha.

O que falta para ele funcionar:

- **Corrigir o 4º cabeçalho:** está `ssa1 v1 pt2` repetido, deveria ser
  `ssa1 v2 pt2`. Como é a 4ª caixa da Raquel e do Augusto, hoje ela marca a parte
  errada.
- **Fórmula do `total`** (hoje vazio): `valor pagamento × CONT.SE(faixa das 12
  caixas; VERDADEIRO)`, célula cinza.
- **`Já pago (R$)`** (manual) e **`Saldo (R$)`** (automático) no fim da linha, para
  separar o que é devido do que já foi quitado — a caixa marca *revisado*, não
  *pago*.
- **Linha de TOTAIS** do bloco, no mesmo padrão da de cima.
- **`pt1`/`pt2` são o Dia 1 e o Dia 2** (confirmado em 2026-07-31). Renomear os
  12 rótulos para `SSA1 V1 · Dia 1`, `SSA1 V1 · Dia 2`, … `SSA3 V2 · Dia 2`.
  Vale lembrar na hora de combinar valor: no SSA3 os dias são **desiguais** —
  45 itens no Dia 1 e 50 no Dia 2.
- Aplicar a paleta: amarelo no que se digita, cinza no calculado, verde nas caixas.

#### J5. O agregado

Bloco de fechamento embaixo dos dois, com o que você olha para fechar o mês:

- `Total criação (R$)` — soma do bloco de cima (já existe como TOTAIS);
- `Total revisão (R$)` — soma da coluna `total` do bloco de revisão;
- `Total geral (R$)` = criação + bônus + ajuste manual + revisão;
- e a mesma quebra **por simulado**, separando criação e revisão — inclusive
  SSA3 V1 e V2, que hoje ainda não existem no bloco de cima.

Assim a mesma pessoa pode ser criadora numa prova e revisora em outra sem
duplicar linha, e o número de "quanto custou o SIM2" passa a existir.

### K. Subir tudo para o GitHub

**Estado hoje:** repositório `Sodrius/guia-do-pas` (**privado**), branch `main`,
último commit `be0aee1` de **2026-07-20**. Ou seja: tudo o que foi feito de lá
para cá — SSA 2 inteiro, as análises, a calibração, o SSA 3 — está **fora do
controle de versão**. São **789 entradas pendentes, 687 MB**.

**O peso está quase todo em arquivo reconstruível:**

| | MB | arquivos |
|---|---|---|
| `corpus/provas_oficiais` (PDFs oficiais) | 448,6 | 107 |
| `corpus/processed` (PNGs dos recortes) | 142,9 | 363 |
| `simulados/simulado_01_ssa1` (.docx intermediários) | 78,8 | 11 |
| **todo o resto** (scripts, análises, planejamento, docs, templates) | **~17** | ~200 |

**Proposta: não versionar o que se reconstrói sozinho.** Os PDFs saem do site da
UPE pelo `montar_provas_oficiais.ps1` + `links_ssa*_descobertos.tsv`, e o
`manifesto_provas_oficiais.csv` tem o **sha256** de cada um — quem clonar
reconstrói idêntico e comprovadamente. Os PNGs saem dos `segmentar_*.py`. Então:

- `.gitignore` para `corpus/provas_oficiais/**/*.pdf`, `corpus/processed/**/*.png`
  e os `.docx` intermediários do SIM1 (fica a versão final);
- **versionar** `INDICE.md`, o manifesto com sha256, os `links_ssa*.tsv` e os
  scripts que reconstroem tudo.

Resultado: o push cai de **687 MB para ~17 MB**, e o histórico não carrega para
sempre um corpus que a UPE já hospeda.

**Commits temáticos, não um commit gigante:** (1) `.gitignore` + docs e infra ·
(2) ferramental de corpus + manifestos · (3) SSA 1 (SIM1 e SIM2) · (4) SSA 2 ·
(5) SSA 3 + este plano · (6) calibração de dificuldade.

**Antes do push:** conferir que o repositório **continua privado**. Há nomes de
elaboradores em `analysis/AUDITORIA_SIM1_CADERNO_EXTRAIDO.json` e
`simulados/simulado_01_ssa1/planilha_mestra_sim1.json`. Varri os arquivos
versionáveis em 2026-07-31 e **não há CPF nem chave de pagamento** entre eles —
esses dados vivem só na planilha do Google. O `git push` sai só com o seu ok.

### L. Guardar o método (para os próximos ciclos)

O que fizemos em SSA 1, SSA 2 e SSA 3 é a mesma receita, redescoberta três vezes.
Registrar isso é o que faz a quarta vez ser rápida.

**`docs/COMO_MONTAMOS_UM_SIMULADO.md`** — o playbook do ciclo, do espelho ao
caderno pronto:

1. **Escolher o espelho** e conferir se o formato da prova mudou (o SSA 3 mudou
   em 2025 e quase passou batido).
2. **Corpus**: baixar prova + gabarito + manual, validar `%%EOF`, manifesto com
   sha256. Onde ficam os links de cada fase (inclusive a pegadinha de o SSA 3
   ficar na raiz do site).
3. **Segmentar** em 1 print por item; quando a prova é escaneada, OCR + âncoras manuais.
4. **Matéria por item** pelo raio-x, conferida no gabarito.
5. **Conteúdo planejado**: frequência dos últimos 5 processos, nomenclatura do
   manual, campeões repetidos e cauda longa cortada — e, quando são duas provas
   no mesmo ciclo, as três camadas (âncora/rotação/transversal).
6. **Recursos**: `Imagem?`, `2 ou + textos`, blocos de texto compartilhado,
   contagem de palavras.
7. **Obra, habilidades BNCC, nível** — quando entram e em que formato.
8. **Planilha**: aba nova por duplicação, colunas na ordem do coordenador,
   PESSOAS e pagamento.
9. **Encomenda e recebimento**: leve sugestão, elaborador, revisão, caderno.

Junto vão as **armadilhas já pagas** (separador `;` no Apps Script, truncamento de
~116 linhas na leitura do Drive, gviz para ler ao vivo e o tipo único por coluna,
OCR, quebra `U+000B` no Word COM) e os **números de referência** por fase
(frequências, blocos por prova, obras, proporção de Pernambuco).

Também nesta etapa: atualizar `docs/DECISOES.md` e corrigir as referências
penduradas a `corpus/raw` (apagado em 2026-07-22) em `README.md`, `AGENTS.md` e
nos `segmentar_ssa1_*.py`.

**Memória:** um registro curto apontando para o playbook — a memória guarda o que
não está no repositório (preferências, decisões vivas, links da planilha); o
playbook guarda o método.

## 4. Armadilhas já conhecidas (para não repetir)

- Fórmulas do Apps Script nesta planilha usam **`;`** como separador.
- Nome de aba ambíguo quebra `getSheetByName` — usar o nome exato.
- Leitura pelo MCP do Drive **trunca em ~116 linhas por aba**; estado real pelo
  `gviz/tq?tqx=out:csv&sheet=<ABA>`.
- O gviz infere **um tipo por coluna**: em `Imagem?` os valores numéricos saem
  como `FALSE`. Para valores mistos, ler por `getValues` no Apps Script.
- `plano_obras_indicadas_*.csv` é **plano**, não estado da planilha.
- Contagem de blocos e de menções regionais em prova escaneada é **piso**, não teto.

## 5. Verificação ao final

1. `SSA3/2025` e `SSA3/2026` completos e íntegros; 95 itens por prova batendo com
   os gabaritos.
2. 190 prints gerados, um por item, conferidos por amostragem visual (10 por
   prova, incluindo os que vieram de OCR).
3. Relatório do gerador com as metas da Etapa E (cobertura ≥110, sobreposição
   ≤35%, zero repetição) e com as cotas de D1/D2 cumpridas.
4. Releitura da aba SSA3 pelo gviz depois do `.gs`: 202 linhas, colunas na ordem
   certa, nenhuma célula de referência vazia, mesclagens nos blocos corretas.
5. PESSOAS: *Total base* e TOTAIS recalculando com as colunas novas zeradas.

## 6. Decisões fechadas em 2026-07-31

- **202 itens** (95×2 + 12 de Espanhol).
- *Leve sugestão* **curta e seletiva**, nos quatro gatilhos da Etapa F.
- Linha de fonte **fora** da contagem de palavras.
- **Sem planejamento de redação** neste ciclo — mas **1 linha de redação por
  prova** na planilha, só para atribuir e pagar, a **R$ 50** (204 linhas no total).
- **7 obras por prova**, com repetição das mais importantes entrando como
  contextualização de item de outro tema.
- **Revisão paga por lote fechado (por parte de prova)**, no bloco que o
  coordenador montou no rodapé da PESSOAS — não em aba separada. As abas de itens
  não ganham coluna de revisor.
- **A PESSOAS será arrumada** junto: bônus como cálculo único, nomes
  padronizados, preço na `_CONFIG`, pagamento por lote e o agregado
  criação + revisão (Etapa J).

## 7. Ordem de execução — o que roda em paralelo

Pensado para ser tocado sem supervisão: quem executa dispara as **três trilhas de
uma vez** e só volta a serializar nas junções.

### As três trilhas (arrancam juntas, no minuto zero)

| Trilha | Etapas | Depende de | Observação |
|---|---|---|---|
| **1 · Corpus e recortes** | A → B | nada | É o caminho crítico. Dentro dela, **2026 Dia 1, 2026 Dia 2 e 2025 Dia 2 rodam em paralelo** (têm camada de texto). O **2025 Dia 1 é o gargalo** — 24 páginas escaneadas, OCR + âncoras manuais: **dispare-o em background primeiro** e siga trabalhando enquanto roda. |
| **2 · Estudo e pesquisa** | Etapa 0 (pontos 1, 2, 9, 10) → Etapa D | nada | Vive de raio-x, manuais e gabaritos — **não precisa de print nenhum** para começar. É a trilha da conversa separada. |
| **3 · Planilha e repositório** | J → K → L | nada | Depende de decisão, não de dado: as decisões já estão todas tomadas (seção 6). Pode fechar inteira antes de existir um único item planejado. |

### As junções (onde tem que esperar)

1. **C depende da Trilha 1.** Recursos (`Imagem?`, `2 ou + textos`) e as três
   métricas de palavras só saem com os recortes prontos.
2. **Etapa 0 pontos 3, 5 e 6 dependem de C** — são as análises **por item**
   (densidade, blocos compartilhados, Pernambuco). Os outros sete pontos do
   estudo não esperam nada.
3. **E e F dependem do estudo fechado + B.** É a única espera real do plano.
4. **G e H rodam junto com E/F** (obras, habilidades e nível não brigam entre si).
5. **A escrita da aba SSA3 (parte final da I) depende de E/F/G/H** — mas a
   estrutura da aba, as colunas novas e toda a Etapa J podem estar prontas antes.

### Onde para e precisa de você

- Rodar os `.gs` na planilha (auditoria, aba SSA3, PESSOAS) — não dá para
  automatizar daqui.
- Aprovar a lista das 4 obras repetidas (Etapa G).
- Dar o ok do `git push` (Etapa K).

Nada mais bloqueia: se você sumir, as três trilhas andam até essas portas.

### Divisão de território entre as duas conversas

Para não haver colisão de arquivo com a conversa do estudo:

- **Conversa do estudo (Trilha 2)** escreve **só** em
  `analysis/ESTUDO_GERAL_SSA3_2017_2026.md`, `analysis/ssa3_metricas.csv` e
  `analysis/ANATOMIA_ITEM_SSA3.md`.
- **Conversa do esqueleto (Trilhas 1 e 3)** escreve em `scripts/`,
  `corpus/processed/`, `simulados/simulado_03_ssa3/`, `templates/google_sheets/`
  e `docs/`.
- As duas **leem** o corpus à vontade. **Só uma commita** — a Etapa K roda por
  último, numa conversa só.
