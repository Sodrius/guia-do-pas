# Plano — Esqueleto dos 5 simulados do PAS 1 (ciclo 2026)

Escrito em 2026-07-31. Documento para apresentação ao coordenador do PAS antes de
qualquer execução.

## Contexto

O Guia do PAS já roda uma operação madura de simulados espelho para o **SSA/UPE**
(seis provas em produção, planilha de controle, corpus oficial, calibração de
dificuldade). A proposta aqui é **transportar esse método para o PAS/UnB**, começando
pelo **PAS 1**, com **cinco provas** aplicadas ao longo do ano letivo de 2026.

O PAS não é o SSA com outro nome. Três diferenças mudam o desenho inteiro:

1. **A unidade de encomenda é o bloco, não o item.** O coordenador não pede "uma
   questão de genética": pede um bloco de 4 itens ancorado num estímulo, e o
   elaborador entrega o bloco fechado.
2. **A régua não é frequência histórica, é o calendário escolar.** O aluno não pode
   receber item de conteúdo que só verá em novembro numa prova aplicada em abril.
3. **O pagamento é por item, com preço diferente por área** (exatas e humanas) e
   **adicional quando o bloco exige imagem autoral**.

## 1. O que já foi levantado (2026-07-31)

### 1.1 A prova — do guia que já existe no repositório

`guia-elaboracao-pas-unb.md` (546 linhas, padrão CEBRASPE, editais 2024 e 2025)
já consolida as convenções de elaboração. Dele:

- **Parte 1 — Línguas Estrangeiras Modernas**: cadernos separados de espanhol,
  francês e inglês, **~10 itens por idioma**. É o que explica os simulados do
  coordenador começarem no item 11.
- **Parte 2 — Interdisciplinar**: as demais áreas integradas. **Um mesmo estímulo
  dispara itens de áreas diferentes** — é a marca do PAS.
- **Tipos de item:** **A** (certo/errado, comando genérico), **B** (resposta
  numérica 0–999), **C** (múltipla escolha, 4 opções), **D** (discursivo — a
  equipe não usa; converte para B).
- **Comando de bloco** com fórmula própria da banca ("julgue os itens de 11 a 13 e
  assinale a opção correta no item 14, que é do tipo C").
- **Coesão do bloco**: cada item testa competência distinta, todos ancorados no
  estímulo, interdisciplinaridade orgânica, e **proporção de Certo/Errado não é
  critério**.

Esse guia é o insumo de elaboração. O que falta — e é o objeto deste plano — é a
camada de **planejamento**: qual bloco, sobre o quê, em qual prova.

### 1.2 O modelo que o coordenador já usa

A planilha "Modelo" tem três abas (**PAS 3**, **PAS 2**, **PAS 1**), e a linha é o
**bloco**:

| Bloco | Matéria | Exatas | Humanas | Total itens | Observações | Responsável | Entregue | Imagem autoral | Nome bloco | Recebido | Valor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-19 | Obra audiovisual | | | 0 | Ogum à beira mar + Universidade de Sankoré | | | | | | 0 |
| 47-50 | Matemática | 5 | | 5 | Geometria plana | | | | | | 60 |
| 82-83 | Biologia | | 5 | 5 | Citologia e transportes | | | | | | 50 |

Leituras diretas:

- **`Observações` é o coração do planejamento** — é onde vive o tema/obra do bloco
  ("Saga da Amazônia", "Apologia de Sócrates", "Elétricos movidos a etanol
  (eletroquímica, orgânica e o que der de equilíbrio)").
- **Blocos interdisciplinares são a norma**, não a exceção: "Biologia/geografia",
  "Química/biologia", "Música/história", "Interdisciplinar (obra) Física".
- **Faixas de item por subprograma:** PAS 1 vai de **11 a 100**, PAS 2 até 110,
  PAS 3 até 120. *(A confirmar contra prova oficial na Etapa 0 — pode ser escolha
  do simulado e não da banca.)*
- **Preço por item, diferenciado por área.** As três linhas preenchidas fecham a
  conta: 5 exatas → R$ 60 · 5 humanas → R$ 50 · 4 humanas → R$ 40. Ou seja,
  **exatas R$ 12/item e humanas R$ 10/item**. *(Inferência sobre 3 linhas —
  confirmar com ele, junto do adicional de imagem autoral, que tem coluna própria
  mas nenhum valor preenchido.)*
- Há uma tabela lateral de **pagamento por responsável** com *Grand Total*.

### 1.3 A matriz — a restrição longitudinal

"SIMULADOS GUIA DO PAS 2026 — CONTEÚDOS PROGRAMÁTICOS" tem **cinco abas, uma por
simulado**, cada uma com três blocos de colunas (PAS 3 · PAS 2 · PAS 1) no formato
`Matéria | Frentes | Conteúdos | Obras`. É o contrato do que pode cair em cada prova.

Extraí as cinco abas para CSV (258 linhas só do PAS 1). O PAS 1 fica assim:

| Prova | Janela de aplicação | Conteúdos liberados | Obras | Novos | Já vistos |
|---|---|---|---|---|---|
| **V1** | 06–13/04/26 | 31 | 17 | 31 | 0 |
| **V2** | 25/05–01/06/26 | 33 | 16 | 23 | 10 |
| **V3** | 24–31/08/26 | 31 | 20 | 21 | 10 |
| **V4** | 28/09–05/10/26 | 36 | 18 | 22 | 14 |
| **V5** | 02–16/11/26 | 36 | 20 | **7** | **29** |

**Universo do ano: 104 conteúdos distintos e 74 obras.**

Três fatos que orientam tudo:

- **A V1 é a mais apertada.** 31 conteúdos, todos estreando, cobrindo o começo de
  cada frente: cinemática, química geral, citologia, morfologia, pré-história e
  antiguidade, trovadorismo, Carta de Pero Vaz, Medeia.
- **A V5 é prova de fechamento**, não de conteúdo novo: só 7 dos 36 conteúdos são
  inéditos; 29 já apareceram. Ela existe para revisar o ano.
- **O acervo de obras é enorme para o PAS** (74 no ano) e é o eixo dos blocos —
  ao contrário do SSA, onde a obra indicada é acessório de 2 a 4 itens por prova.

## 2. O que muda em relação ao SSA (e não dá para copiar)

| | SSA/UPE | **PAS/UnB** |
|---|---|---|
| Unidade de encomenda | 1 item | **1 bloco** (2 a 10 itens sobre um estímulo) |
| Régua do conteúdo | frequência histórica (raio-x) | **matriz por prova** — o que a escola já ensinou |
| Formato do item | múltipla escolha, 5 opções | **tipo A (C/E), B (numérico), C (4 opções)** |
| Interdisciplinaridade | tempero ocasional | **estrutural** — é a marca da banca |
| Obras | 6 a 10 no manual, 1–4 por prova | **74 no ano**, eixo dos blocos |
| Provas por ciclo | 2 | **5, ao longo do ano** |
| Pagamento | R$ 30 por item, preço único | **por área (exatas ≠ humanas) + adicional de imagem** |
| Prova-espelho | uma prova real específica | **não há espelho** — a estrutura vem da matriz e do calendário |

Essa última linha é a mais importante: **o PAS não tem prova-espelho**. No SSA
copiamos a arquitetura de uma prova real e trocamos o conteúdo. Aqui, a
arquitetura de cada simulado tem que ser **construída** a partir da matriz, do
calendário e do padrão de bloco da banca.

## 2.1 O que é só do PAS — e por isso entra no planejamento

Nove coisas que não existem no SSA e que, se ficarem de fora, produzem um simulado
que **não tem cara de PAS**. Cada uma vira uma decisão explícita no esqueleto:

**1. O item tipo A é apenado.** Errar desconta. Isso não é detalhe de correção: muda
o que o simulado treina. O aluno precisa aprender a decidir sob risco — quando
julgar e quando deixar em branco. O esqueleto prevê **gabarito com apenação** e um
relatório por bloco que mostre ao aluno o saldo, não só o número de acertos.

**2. O estímulo é que manda no bloco.** No PAS o bloco nasce de um objeto — uma
canção, um quadro, uma peça, um documentário, um artigo, um poema, um gráfico — e
os itens saem dele. Por isso o esqueleto tem um **mapa de estímulos por prova**,
com cota por tipo, tirada da distribuição real das provas oficiais. É o que
impede cinco simulados feitos só de texto jornalístico.

**3. Obras que exigem fruição prévia.** Audiovisual, música, artes cênicas e artes
visuais **pressupõem que o aluno teve contato com a obra**. Alocar "Ogum à beira
mar" numa prova de abril só funciona se a obra já foi trabalhada. A alocação de
obras (Etapa D) respeita a liberação da matriz **e** essa dependência.

**4. Interdisciplinaridade com cota.** No SSA é tempero; aqui é a assinatura da
banca. O esqueleto fixa **percentual mínimo de blocos que cruzam duas ou mais
áreas** e registra quais cruzamentos o PAS de fato faz — matemática dentro do
objeto (a elipse da roda, o arco da fachada), nunca colada por cima.

**5. Tipos B e C não cabem em qualquer conteúdo.** O tipo B exige resposta inteira
de 0 a 999: só entra onde o conteúdo produz naturalmente um inteiro. O tipo C
tem 4 opções, não 5. O esqueleto define **tipo por item no momento do
planejamento**, não deixa para o elaborador descobrir.

**6. O comando do bloco é fórmula fechada da banca.** "Julgue os itens de 11 a 13 e
assinale a opção correta no item 14, que é do tipo C." Cada bloco do esqueleto
já nasce com o **comando redigido**, e não com uma instrução vaga — inclusive a
sinalização de "e de conhecimentos correlatos" quando o bloco vai além do estímulo.

**7. Numeração contínua e ordem dos blocos.** Os itens correm de 11 a 100 sem
reiniciar por área, e a sequência dos blocos é parte do desenho da prova — não
se agrupa tudo de exatas no fim. O esqueleto entrega a **ordem**, não só o conjunto.

**8. Balanço exatas × humanas por prova.** No PAS esse número é ao mesmo tempo
fidelidade à banca e **custo** (os preços diferem por área). Ele é planejado por
prova, não é resultado acidental de quem entregou o quê.

**9. Vocabulário da banca no briefing.** "Opção", nunca "alternativa"; "julgue os
itens"; referências no padrão de cada tipo de fonte. O
`guia-elaboracao-pas-unb.md` já normatiza isso — o esqueleto apenas aponta para
ele em cada bloco, para o elaborador não inventar forma própria.

**E a redação.** A matriz traz **"Redação — Dissertação Argumentativa" nas cinco
provas**, o que sugere que ela faz parte do pacote. Está na lista de perguntas ao
coordenador (seção 5): se entrar, ganha proposta e critérios de correção por prova.

## 3. Números da encomenda — fechado em 2026-07-31

Com a faixa 11–100 observada no modelo do PAS 1 e as decisões da seção 5:

| | por prova | no ano (×5) |
|---|---|---|
| Itens interdisciplinares (Parte 2) | 90 | **450** |
| Blocos (média do modelo) | ~25 | **~125** |
| Língua estrangeira — **inglês e espanhol** | 20 (10 por idioma) | **100** |
| **Total de itens objetivos** | **110** | **550** |
| Propostas de redação | 1 | **5** |

**Preços confirmados: R$ 12 por item de exatas e R$ 10 por item de humanas.**
Aos preços fechados e com divisão equilibrada na Parte 2, mais a LEM a preço de
humanas:

- Parte 2: ~R$ 990 por prova → **~R$ 4.950 no ano**… *(por prova: 45 exatas ×12 +
  45 humanas ×10 = 540 + 450 = R$ 990)*
- LEM: 20 × R$ 10 = R$ 200 por prova → **R$ 1.000 no ano**
- **Subtotal de elaboração: ~R$ 1.190 por prova, ~R$ 5.950 no ano**

Fora dessa conta, ainda a definir: **adicional de imagem autoral**, **valor da
proposta de redação** e **revisão**. Os três já nascem parametrizados na `_CONFIG`.

> O balanço 45/45 entre exatas e humanas é hipótese de trabalho até a Etapa 0
> medir a divisão real das provas oficiais — e ele mexe direto no custo, porque
> cada item de exatas custa R$ 2 a mais.

## 4. Etapas

### Etapa 0 — Estudo do PAS 1

Equivalente ao que existe do SSA (`ESTUDO_GERAL_SSA1_2017_2026.md`), mas voltado
ao que o PAS tem de próprio:

1. **Corpus oficial**: provas e gabaritos do PAS 1 publicados pelo CEBRASPE,
   organizados como o corpus do SSA (arquivo + manifesto com sha256).
2. **Confirmar a estrutura**: número de itens da Parte 2, faixa de numeração,
   proporção de tipos A/B/C por prova.
3. **Anatomia do bloco** — o que o guia de elaboração não cobre por ser de
   redação, e não de planejamento: quantos itens tem um bloco típico, quantas
   áreas ele cruza, que tipos de estímulo disparam bloco (canção, quadro, vídeo,
   artigo, obra literária, gráfico), quantos blocos por prova.
4. **Uso das obras**: quantos blocos por prova saem da lista oficial, quantas
   obras diferentes cada prova usa, quais rendem mais itens.
5. **Peso por área**: quanto de exatas e de humanas em cada prova — insumo direto
   do custo.
6. **Densidade**: palavras por item e por texto-base, e quantos itens cada
   estímulo sustenta.
7. **Tipos B e C**: em que conteúdos a banca usa numérico e múltipla escolha.

Entregáveis: `analysis/ESTUDO_GERAL_PAS1.md`, `analysis/pas1_metricas.csv`,
`analysis/ANATOMIA_BLOCO_PAS.md`.

### Etapa A — Matriz digitalizada e validável

A matriz já foi extraída para CSV (`analysis/matriz_pas_2026.csv`: versão ·
período · subprograma · matéria · frente · conteúdo · obra). Vira:

- a **fonte do gerador** de esqueleto;
- uma **aba `MATRIZ` na planilha nova**, para o coordenador conferir sem sair dela;
- a base da **validação por fórmula**: se alguém escrever no plano da V2 um
  conteúdo que a matriz só libera na V4, a célula acende. É a proteção contra o
  problema que originou o pedido — aluno recebendo item de conteúdo que ainda não
  viu.

### Etapa B — Desenho longitudinal das 5 provas

O miolo do plano. Regras:

- **Restrição dura:** um bloco só entra na V*n* se **todos** os seus conteúdos
  estiverem liberados na V*n*. Numa prova, o bloco vale pelo conteúdo mais tardio
  que ele exige.
- **Cobertura do ano:** os **104 conteúdos** aparecem pelo menos uma vez nas cinco
  provas. Nenhum fica só na V5.
- **Estreia e retomada:** todo conteúdo novo entra na prova em que estreia e
  **volta ao menos uma vez** numa prova posterior, com recorte diferente. É o que
  transforma cinco simulados avulsos em um percurso.
- **Perfil por prova:**

| Prova | Papel | Novo vs revisão |
|---|---|---|
| V1 | diagnóstica — primeiro contato com o formato | 100% novo (é o que a matriz permite) |
| V2 | consolidação do 1º semestre | ~70% novo · 30% retomada |
| V3 | volta às aulas, conteúdo denso | ~65% novo · 35% retomada |
| V4 | reta final de conteúdo novo | ~60% novo · 40% retomada |
| V5 | simulação geral do ano | ~20% novo · 80% retomada, cobrindo as quatro anteriores |

- **Anti-repetição entre provas:** nenhum par (conteúdo + recorte) se repete. Quando
  o conteúdo volta, o **estímulo e o ângulo mudam** — e isso fica escrito no
  briefing do bloco.

### Etapa C — Mapa de blocos de cada prova

Para cada uma das cinco provas, a lista de blocos no formato que ele já usa:
faixa de itens · matérias envolvidas · nº de itens exatas/humanas · estímulo
(obra, texto, imagem) · conteúdos cobertos · tipos de item · precisa de imagem
autoral?

Critérios de montagem, tirados do estudo (Etapa 0) e do modelo dele:

- blocos de **2 a 10 itens**, média em torno de 4;
- **cota de interdisciplinaridade** — percentual mínimo de blocos cruzando duas ou
  mais áreas, no patamar que as provas oficiais praticam, e sempre com o
  cruzamento saindo do objeto (a elipse da roda, o arco da fachada), nunca colado
  por cima;
- **mapa de estímulos com cota por tipo** — canção, obra visual, peça, audiovisual,
  artigo, poema, gráfico. É o que impede cinco simulados feitos só de texto
  jornalístico e o que mais dá cara de PAS ao conjunto;
- **as obras do ano puxam os blocos**: cada obra da matriz daquela prova tem um
  bloco ou entra como estímulo de um bloco de outra área;
- **balanço exatas × humanas planejado por prova** — é fidelidade à banca e custo
  ao mesmo tempo, não pode ser resultado acidental de quem entregou o quê;
- **ordem dos blocos**, e não só o conjunto: a numeração corre de 11 a 100 sem
  reiniciar por área, então a sequência faz parte do desenho da prova;
- os **tipos B e C** distribuídos como a banca distribui, não a esmo.

### Etapa D — Alocação das 74 obras

As obras da matriz distribuídas nas cinco provas, respeitando a liberação por V
e evitando concentrar todas as densas numa prova só. Como no SSA, obra repetida
pode entrar como **contextualização** de bloco de outra área.

Restrição própria do PAS: **obra audiovisual, musical, cênica e visual pressupõe
fruição prévia**. Antes de alocar, conferir se a obra já foi trabalhada até a
janela daquela prova — senão o bloco cobra do aluno algo que ele não teve como ver.

### Etapa E — Tipos de item, imagem e apenação

Por bloco: quantos A, quantos B, quantos C — e a marcação de **imagem autoral**,
que é o que dispara o adicional de pagamento. Sai do padrão observado nas provas
oficiais (Etapa 0), não de chute.

Duas regras que vêm do formato da banca:

- **Tipo B só onde o conteúdo produz um inteiro de 0 a 999** naturalmente. Forçar
  numérico em conteúdo que não pede número é o erro mais comum aqui.
- **O tipo A é apenado** — errar desconta. O simulado precisa sair com **gabarito
  com apenação** e um retorno por bloco que mostre ao aluno o **saldo**, não só o
  número de acertos: é isso que treina a decisão de quando julgar e quando deixar
  em branco, que é metade da prova do PAS.

### Etapa F — A planilha nova

Na planilha de destino (hoje "Feuille de calcul sans titre" — **renomear**), com
a cara da que ele já usa, acrescida do que falta:

**Abas `V1` a `V5`** — uma linha por bloco:

| Col | Campo | Origem |
|---|---|---|
| A | Bloco (faixa de itens) | planejamento |
| B | Nome do bloco | planejamento |
| C | Matérias | planejamento |
| D | Estímulo / obra | planejamento |
| E | Conteúdos cobertos (matriz) | planejamento, **validado contra a aba MATRIZ** |
| F | Itens exatas | planejamento |
| G | Itens humanas | planejamento |
| H | Total de itens | fórmula |
| I | Tipos (A/B/C) | planejamento |
| J | Imagem autoral (qtd.) | planejamento — número, para cobrir as duas formas de cobrar |
| K | Tipo de estímulo | lista: canção · obra visual · peça · audiovisual · artigo · poema · gráfico |
| L | Comando do bloco | planejamento — já no padrão da banca |
| M | Briefing do bloco | planejamento |
| N | Responsável | nº → nome automático |
| O | Entregue | caixa |
| P | Recebido | caixa |
| Q | Revisor | nº → nome automático |
| R | Valor (R$) | fórmula: exatas × preço + humanas × preço + adicional de imagem |
| S | Observações | livre |

**Aba `MATRIZ`** — a matriz digitalizada (Etapa A), que alimenta a validação da
coluna E.

**Aba `PESSOAS`** — pagamento de elaboração: por pessoa, itens e valor em cada uma
das cinco provas, total base, adicional de imagem, bônus, total geral, chave de
pagamento e caixas de pago por prova.

**Aba `REVISÃO`** — pagamento de revisão no modelo que já validamos no SSA: uma
linha por revisor × lote, valor fechado por lote, caixas por prova/parte, total
automático, `Já pago` e `Saldo`.

**Aba `_CONFIG`** — preços num lugar só: **R$/item exatas**, **R$/item humanas**,
**adicional por imagem autoral**, valor de revisão. Reajuste vira uma célula, não
uma varredura de fórmulas.

### Etapa G — Pagamento

O que muda em relação ao SSA, e é o pedido explícito do coordenador:

- **preço por item diferenciado por área** — exatas e humanas com valores próprios,
  já embutidos nas colunas F e G;
- **adicional por imagem autoral** — quando a caixa J está marcada, o bloco recebe
  o acréscimo (por bloco ou por imagem: **confirmar com ele**);
- **agregado** por prova e por pessoa, somando elaboração + imagem + revisão;
- **revisão** paga por lote, na aba própria.

### Etapa H — O briefing de bloco

O que de fato vai para o elaborador: um texto curto por bloco com estímulo
sugerido, conteúdos a cobrir, áreas a cruzar, tipos de item, se precisa de imagem
autoral e o que **não** repetir de provas anteriores — apontando o
`guia-elaboracao-pas-unb.md` para a forma.

Uma coisa a mais, que é do PAS: **o comando do bloco já vai redigido no padrão da
banca** ("julgue os itens de 11 a 13 e assinale a opção correta no item 14, que é
do tipo C"), com a sinalização de "e de conhecimentos correlatos" quando o bloco
exige repertório além do estímulo. O elaborador recebe o comando pronto e escreve
os itens sob ele — não inventa forma própria, e o vocabulário da banca ("opção",
nunca "alternativa") já vem embutido.

## 5. Decisões — respondidas em 2026-07-31

| Decisão | Resposta |
|---|---|
| Preços por item | **R$ 12 exatas · R$ 10 humanas**, confirmados |
| Língua estrangeira | **Inglês e espanhol** (sem francês) — 20 itens por prova, 100 no ano |
| Redação | **Entra**: proposta, textos motivadores e critérios de correção **por prova** |
| Adicional de imagem | **Parametrizado nos dois formatos** (por imagem e por bloco); a fórmula usa o que estiver preenchido |
| Planilha nova | **Montada completa e vazia**; a migração fica a critério do coordenador |

Ainda em aberto, e que não travam nada: **valor do adicional de imagem**, **valor
da proposta de redação** e **quem revisa / quanto vale o lote**. Os três já nascem
como célula na `_CONFIG`.

<details>
<summary>As perguntas como foram apresentadas</summary>

Cinco decisões — quatro se respondem marcando uma opção. Nenhuma trava o começo do
trabalho, mas todas mudam o resultado.

**1. A tabela de preços por item confere?**

- **( ) Confirma R$ 12 exatas / R$ 10 humanas** — foi o que inferi das três linhas
  preenchidas do seu Modelo (5 exatas → 60, 5 humanas → 50, 4 humanas → 40). Com
  isso, a estimativa de ~R$ 24.750 no ano vale.
- **( ) Outro valor** — qual? Entra na `_CONFIG` e recalcula tudo sozinho.

**2. Como cobrar o adicional de imagem autoral?**

- **( ) Por imagem produzida** — três figuras no bloco, três adicionais. Mais justo
  com quem desenha muito; exige coluna de quantidade em vez da caixa de sim/não.
- **( ) Por bloco que tem imagem** — caixa marcada, um adicional. É o que a sua
  coluna atual já sugere e é o mais simples de fechar.
- **( ) Deixa os dois prontos** — a `_CONFIG` traz valor por imagem e valor por
  bloco, e a fórmula usa o que estiver preenchido.

**3. As línguas estrangeiras entram nos simulados?**

- **( ) Não entram** — segue o seu modelo, com os blocos começando no item 11. São
  450 itens no ano, só a Parte 2 interdisciplinar.
- **( ) Os três idiomas** — espanhol, francês e inglês, 10 itens cada por prova:
  +150 itens no ano e mais três elaboradores a coordenar.
- **( ) Só um idioma** — 10 itens por prova, +50 no ano. Cobre a maioria dos alunos
  sem triplicar a encomenda.

**4. A planilha nova vira o seu controle ou espelha a atual?**

- **( ) Vira o controle definitivo** — com validação de matriz, `_CONFIG` de preços,
  aba de revisão e agregado de pagamento. É onde o plano rende mais, mas exige
  trocar de ferramenta no meio do ano.
- **( ) Espelha a atual** — a nova serve de planejamento e apresentação, e o dia a
  dia continua no Modelo. Menos atrito, com o risco de os dois arquivos divergirem.
- **( ) Decide depois de ver pronta** — monto vazia e completa, e você resolve com
  ela na frente. É o que eu recomendaria.

**5. A redação entra?** A matriz traz "Dissertação Argumentativa" nas cinco provas.
Se entrar, cada simulado ganha proposta, texto motivador e critérios de correção —
e isso é uma linha de trabalho à parte da elaboração de blocos.

**Duas coisas que não precisam de você:** a faixa de itens do PAS 1 (11–100 é do
simulado ou da banca?) sai da prova oficial na Etapa 0, e o pagamento de revisão já
nasce parametrizado — basta dizer depois quem revisa e quanto vale o lote.

</details>

### Duas etapas que as respostas acrescentaram

**Etapa I — Língua estrangeira (inglês e espanhol).** Dois cadernos de 10 itens por
prova, planejados à parte da Parte 2: o PAS trata LEM como caderno separado, com
itens próprios, e o conteúdo não sai da matriz interdisciplinar. O esqueleto
define por prova o gênero do texto-base e o foco (compreensão, vocabulário em
contexto, inferência), respeitando a mesma lógica longitudinal — o que se cobra em
abril não é o que se cobra em novembro.

**Etapa J — Redação.** Uma proposta por prova (dissertação argumentativa, como a
matriz indica), com textos motivadores, recorte temático e critérios de correção.
Regra longitudinal própria: os cinco temas não podem orbitar o mesmo eixo, e o
tema conversa com as obras e blocos daquela prova — é o que faz o simulado parecer
um conjunto, e não cinco provas soltas.

## 6. Ordem e paralelismo

| Trilha | Etapas | Depende de |
|---|---|---|
| **1 · Estudo** | Etapa 0 | corpus oficial do CEBRASPE |
| **2 · Matriz e planilha** | A → F → G | nada — a matriz já está extraída |
| **3 · Desenho das provas** | B → C → D → E → H | Etapa 0 fechada + Etapa A |

As trilhas 1 e 2 arrancam juntas. A trilha 3 é a única que espera: sem o estudo,
o desenho dos blocos seria chute. A planilha inteira (trilha 2) pode ficar pronta
e vazia antes de existir um bloco planejado — inclusive para mostrar ao
coordenador e colher ajuste antes de encher.

## 7. O que fica pronto para mostrar a ele

- este plano;
- a matriz do PAS 1 já digitalizada e validável, com o mapa de liberação por prova
  (a tabela da seção 1.3);
- a planilha nova montada e vazia, no formato dele mais o que falta (validação de
  matriz, revisão, `_CONFIG` de preços, agregado de pagamento);
- a lista de decisões da seção 5, para ele responder em cinco minutos.
