# ESPECIFICAÇÃO RECONCILIADA — diagramação SSA 3 / UPE, Processo de Ingresso 2026

Documento arbitrado. Contém **apenas** o que sobreviveu à remedição independente nos PDFs
`SSA3_2026_Prova_Dia1.pdf` e `SSA3_2026_Prova_Dia2.pdf`. Tudo em forma aplicável no Word.
Unidades: **cm** para o que se digita no Word, **pt** para o que se mede no PDF
(1 cm = 28,3465 pt). Origem das coordenadas: canto superior esquerdo, y para baixo.

Convenções deste documento:
**REGRA** = o que reproduzir sempre · **EXCEÇÃO** = ocorrência real do original, reproduzir só
se estiver imitando aquele ponto específico · **NÃO MEDIDO** = sem evidência.

O caderno **nasce no MS Word** (`Creator/Producer = Microsoft® Office Word 2007`,
`Author = CPCA`, PDF 1.6). Toda a geometria abaixo é geometria de Word.

---

## 1. PÁGINA

**REGRA**
- Tamanho: **20,5 cm × 27,5 cm** (581,20 × 779,60 pt). **NÃO é A4.** Idêntico nas 64 páginas.
  Em Word: *Layout → Tamanho → Personalizar*, Largura 20,5 cm, Altura 27,5 cm.
- Orientação retrato, rotação 0.
- 32 páginas por caderno.
- Composição em **coluna única**. Não há grade de colunas. O que parece "duas colunas" são
  **tabelas de 2 células** (Dia1 pp. 9, 13; Dia2 pp. 14, 22).

### 1.1 Margens — o caderno tem DUAS configurações de seção

Não é erro de leitura nem descuido isolado: **as três fases de 2026 (SSA1, SSA2, SSA3) fazem
isso**. É o modo como a CPCA monta o arquivo.

| | **Seção A** | **Seção B** |
|---|---|---|
| margem esquerda | **1,50 cm** (42,60 pt) | **1,40 cm** (39,76 pt) |
| margem direita | **1,20 cm** (33,86 pt) | **1,30 cm** (36,71 pt) |
| borda direita do texto | **547,34 pt** | **544,49 pt** |
| largura da mancha | **17,80 cm** (504,74 pt) | **17,80 cm** (504,73 pt) |
| centro da mancha | 294,97 pt | 292,13 pt |

A mancha tem a **mesma largura** nas duas; a Seção B está deslocada **0,10 cm (2,84 pt) à esquerda**.

**Mapa de seções** (verificado pelo x0 do cabeçalho nas 62 páginas numeradas):
- **Dia 1 — Seção A:** pp. 2, 3, 4, **12**, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31 (16 pgs)
- **Dia 1 — Seção B:** pp. 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, **29**, 32 (15 pgs)
- **Dia 2 — Seção A em todas as pp. 2–32.** Não há Seção B no Dia 2.
- p. 1 (capa): sem cabeçalho e sem fólio.

### 1.2 Limites verticais

| elemento | valor | em cm da borda |
|---|---|---|
| **topo da mancha** | y = **44,50 pt** | **1,57 cm** |
| baseline do cabeçalho | y = **32,90 pt** | 1,16 cm |
| 1ª baseline do corpo | y = **54,70 pt** (moda) | 1,93 cm |
| baseline mais profunda do corpo | y = 720,50 pt | — |
| baseline do fólio | y = **735,70 pt** | **1,55 cm do pé** |
| margem inferior efetiva | ≈ **1,9 cm** | — |

**EXCEÇÃO** — Dia 1, pp. **28 e 29**: fólio em y = **745,46 pt** (9,76 pt mais baixo). Confirmado.

---

## 2. GRADE VERTICAL

### 2.1 Entrelinha

**REGRA: espaçamento "Simples" do Word** — nada mais.
Com Arial, Simples = (1854 + 434 + 67)/2048 = **1,1499 × corpo**.

| corpo | Δ baseline medido | n |
|---|---|---|
| 8 pt | **9,20 pt** | 34 |
| 9 pt | 10,35 pt | 10 |
| **11 pt** | **12,65 pt** (oscila 12,60/12,70 — arredondamento do PDF) | 623 (D1) + 400 (D2) |
| 12 pt | 13,80 pt | 13 |

**Nunca** use "1,5 linha", "múltiplo 1,15", nem "Exatamente N pt".
Nas três fases de 2026 a entrelinha é a mesma → **estilo da casa**.

### 2.2 Espaço entre blocos = PARÁGRAFO VAZIO, nunca "espaço antes/depois"

**REGRA:** *Espaçamento antes = 0, depois = 0* em todo o corpo. O espaço vertical é feito
inserindo um **parágrafo vazio** e ajustando **o corpo desse parágrafo**, sempre em **pontos
inteiros**. Decodificação: `corpo do vazio = (Δbaseline − 12,65) / 1,15`.

| corpo do parágrafo vazio | Δ baseline total | uso |
|---|---|---|
| **11 pt** | **25,30 pt** | **padrão** (linha em branco cheia) |
| 8 / 7 / 6 / 5 pt | 21,85 / 20,70 / 19,55 / 18,40 | quando a questão não cabe — **nesta ordem de frequência** |
| 4 / 3 pt | 17,25 / 16,10 | aperto máximo |
| 22 pt (= dois vazios de 11) | 37,95 | quando sobra página |

**REGRA prática:** *Dia 2* → parágrafo vazio de **11 pt** entre o enunciado e a `a)`.
*Dia 1* → parágrafo vazio **reduzido, tipicamente 6 ou 7 pt** (é um caderno mais apertado).
Um layout com espaçamento uniforme se denuncia.

### 2.3 Entre alternativas: NADA

**REGRA:** Δ baseline entre a última linha de uma alternativa e a primeira da seguinte = **12,65 pt**
(uma linha simples). Dia 1: 180 de ~215 pares; Dia 2: 174 de ~195.
**As cinco alternativas formam um bloco contínuo, sem parágrafo vazio entre elas.**
Confirmado também em SSA1 e SSA2 → **estilo da casa**.

---

## 3. FONTES

**REGRA: Arial de ponta a ponta.** Arial 11 regular concentra ~89 % dos caracteres nos dois
cadernos. Tudo o que não é Arial soma < 1 %.

| elemento | fonte | corpo | estilo |
|---|---|---|---|
| Cabeçalho | Arial | **11** | **Negrito** |
| Fólio (número de página) | Arial | **10** | regular |
| Banner de área + `Questões de NN a NN` | Arial | **12** (Dia 1) / **11** (Dia 2) | **Negrito** |
| **Número do item (`1.`, `23.`)** | Arial | **11** | **regular — NÃO é negrito** |
| Enunciado, comando, texto motivador | Arial | **11** | regular |
| Alternativas (rótulo e texto) | Arial | **11** | regular |
| Ênfase (`CORRETO`, `CORRETA`, `CORRETAMENTE`) | Arial | 11 | **Negrito** |
| Estrangeirismo e título de obra | Arial | 11 | *Itálico* |
| **Crédito / fonte** | Arial | **8** | regular |
| Rótulo `Texto I` / `Trecho I` (português) | Arial | 11 | **regular** |
| Rótulo `Texto para las cuestiones…` (espanhol) | Arial | 11 | **Negrito** |
| Rótulo `Text N (for questions…)` (inglês) | Arial | 11 | **misto** (ver §8) |
| `RASCUNHO` (Dia2 pp. 29–31) | Arial | 11 | **Negrito**, centralizado |
| `REDAÇÃO – RASCUNHO` (Dia1 p4) | Arial | **12** | **Negrito**, centralizado |
| `PROPOSTA DE TEMA PARA A REDAÇÃO` (Dia1 p3) | Arial | 11 | **Negrito** + filete de 1,20 pt sob o texto |
| Textos de apoio e tema da Redação (Dia1 p3) | Arial | **12** | regular / **Negrito** no tema |
| `ATENÇÃO!` (p. 32) | Arial | **28** (Dia1) / **24** (Dia2) | **Negrito**, centralizado |
| `BOA PROVA!` (p. 32) | Arial | **18** (Dia1) / **16** (Dia2) | **Negrito**, centralizado |
| Marcador de lista | **Symbol** | 11 | U+F0B7 `•` |
| Marcadores da p2 do Dia 1 | **Wingdings** | 11 | U+F0FC `✔` e U+F0A7 `▪` |
| Campos da capa | **Calibri** | **10,45** | **Negrito** |
| Numeração de parágrafo do texto em inglês (Dia1 p17) | **Calibri** | 11 | **Negrito** |

**Cor: preto puro em todo o miolo.** Únicas exceções: `#0D0D0D` nos dois títulos do quadro de
identificação da capa, e as cores da capa (§9).

### 3.1 Créditos — regra e exceção (arbitrado)

- **REGRA: Arial 8 pt.** Medido: 56 linhas no Dia 1, 16 no Dia 2.
- **EXCEÇÃO: Arial 9 pt** — 15 linhas, **só no bloco de Linguagens do Dia 1** (pp. 5, 6, 10, 12,
  13, 14, 15, 20) + 1 linha no Dia 2 (p. 19).
- **NÃO existe crédito em 10 pt.** Zero ocorrências nos dois cadernos.
- **EXCEÇÃO:** duas linhas em 7,87 pt na p. 8 do Dia 1 (escala 98,4 % acidental).

**Alinhamento do crédito:**
- crédito de texto corrido → **alinhado à direita, na margem**;
- crédito de imagem dentro de moldura ou de célula → **centralizado na largura da célula**;
- **o crédito é sempre a ÚLTIMA linha do bloco** e, quando há moldura, fica **DENTRO** dela
  (verificado em Dia1 pp. 5, 9, 10, 14).

Ordem vertical do conjunto: `rótulo do estímulo` (opcional) → `imagem` → `legenda` (Arial 8,
centralizada, opcional) → `crédito`. **Nunca crédito acima da imagem.**

---

## 4. RECUOS HORIZONTAIS

### 4.1 Enunciado e texto motivador

**REGRA**
- **Recuo de primeira linha = 0,00 cm.** Não há recuo de parágrafo em nenhum lugar do corpo.
  Medido: 0,0 pt em 51 de 53 aberturas de item no Dia 1 e 59 de 62 no Dia 2.
- **As continuações do enunciado VOLTAM À MARGEM** — não se alinham ao texto depois do `N.`
  Medido: 0,0 pt em 33 de 35 (D1) e 43 de 54 (D2). *Este é o erro mais provável de quem nunca
  viu o PDF.*
- **Alinhamento: JUSTIFICADO.**
- Citação/motivador longo destacado: **recuo esquerdo de 0,75 cm** (21,30 pt) → x0 = 61,06.
  2º nível: 1,00 cm (28,43 pt). 3º nível: 1,25 cm (35,43 pt).

### 4.2 Numeração do item

- Número **na margem** (x0 = 42,60 ou 39,76). Formato: `N` + `.` + separador + enunciado.
- **Sem zero à esquerda** no item (`1.`, `10.`) — mas **com** zero à esquerda no banner
  (`Questões de 01 a 23`).
- Separador: **um espaço** na maioria (deslocamento 12,2 pt para 1 dígito, 18,4 pt para 2) ou
  **tabulação a 0,50 cm**. Como a linha é justificada, o espaço estica: o deslocamento medido
  varia de 12,3 a 22,5 pt ao longo dos 95 itens. **Não é recuo deslocado.**
- **EXCEÇÃO:** itens 27, 29 e 31 do Dia 1 e itens 4 e 28 do Dia 2 têm **dois** espaços digitados.

### 4.3 Alternativas

**REGRA**
- Rótulo **minúsculo + parêntese de fecho**: `a)` `b)` `c)` `d)` `e)`. Sempre **cinco**.
  Zero ocorrências de `A)`, `(a)`, `a.`, `a -`.
- Rótulo **na margem** (x0 = 42,60 / 39,76).
- **Recuo deslocado (hanging) = 0,50 cm (14,20 pt)** → 2ª linha em x = 56,80 (A) / 53,96 (B).
- **Justificadas**, igual ao corpo.
- **Sem parágrafo vazio entre alternativas** (§2.3).

**O separador rótulo → texto é MISTO. Reproduzir os dois.** (485 alternativas medidas)

| separador | Dia 1 | Dia 2 |
|---|---|---|
| **espaço simples** (12,3–13,2 pt) | **97** | **80** |
| **tabulação a 0,50 cm** (14,1–14,2 pt) | **80** | **125** |
| tabulações irregulares (14,6 / 15,4 / 16,0 / 16,3 / 18,0 pt) | 27 | 22 |
| tabulação a 0,75 cm (21,3 pt) | 8 | — |

→ **Dia 1 tende ao espaço; Dia 2 tende à tabulação.** Usar um único método é o erro típico.

**EXCEÇÃO** — Dia 2, item 39 (p. 23): rótulos em **x0 = 45,90** e texto em **63,90**
(deslocamento 18,00 pt), contra 42,60/56,80 do resto do caderno; a alternativa `c)` fica com o
rótulo sozinho na linha.
**EXCEÇÃO** — Dia 1, item 5 (p. 8): alternativas são imagens em tabela de 2 colunas, rótulos em
x0 = 37,97 e 316,02.
**EXCEÇÃO** — Dia 1, item 34 (p. 28): as cinco alternativas na mesma linha (baseline 720,50),
em x0 = 42,60 · 164,43 · 261,65 · 356,94 · 466,54 — **sem grade regular**.

### 4.4 RECUO DIREITO — o achado que os dois especialistas erraram

**Não existem "quatro margens direitas".** Existe **uma margem por seção** (§1.1) **mais um
recuo direito de parágrafo**, aplicado **questão a questão**:

| recuo direito | valor medido | onde | n |
|---|---|---|---|
| **0,00 cm** (REGRA) | borda em 547,34 (A) / 544,49 (B) | todo o Dia 2; Dia 1 pp. 2–4, 23–31 | 166 (D1) + ~300 (D2) |
| **−0,45 cm** (EXCEÇÃO) | +12,6 pt além da margem → **557,3** (Seção B) e **560,1** (Seção A) | **Dia 1, pp. 5–18 e 32** | 114 |
| **−0,20 cm** (EXCEÇÃO) | +5,45 pt → **549,9** (A) / **552,9** (B) | **Dia 1, pp. 16, 18–22** (bloco de língua estrangeira) | 52 |

**Verificado por pixel** (render 600 dpi): Dia1 p5 y 543,7 → tinta em **557,04**; Dia1 p5
y 111,6 → tinta em **544,08**. As duas bordas coexistem **na mesma página**.

**O recuo NÃO se correlaciona com o tipo de parágrafo.** Nas pp. 2–18, com recuo −0,45 cm:
17 aberturas de item, 42 alternativas, 29 linhas de texto motivador, 28 comandos. E com recuo
zero, na mesma faixa: 17 aberturas, 79 motivadores, 20 comandos. **É por questão, não por papel.**

> **Para reproduzir:** deixe o recuo direito em **0 cm** por padrão. Se estiver imitando
> especificamente uma questão das pp. 5–18 do Dia 1, aplique **recuo direito = −0,45 cm** a
> todos os parágrafos daquela questão. **No Dia 2, nunca.**

### 4.5 Elementos centralizados na mancha

`PROPOSTA DE TEMA PARA A REDAÇÃO`, `REDAÇÃO – RASCUNHO`, `RASCUNHO`, `ATENÇÃO!`, `BOA PROVA!`,
o título do texto em inglês, o tema da Redação, e a maioria das imagens (centro medido
292,1–298,6 contra centro da mancha 294,97 / 292,13 → **±3 pt**).

---

## 5. CABEÇALHO E RODAPÉ — TEXTO LITERAL

### 5.1 Cabeçalho

Um parágrafo, **Arial Bold 11**, alinhado à esquerda na margem, **baseline y = 32,90 pt**,
em **todas as páginas 2–32** dos dois cadernos (a p. 1 não tem).

```
SSA – 3ª FASE<129 espaços>1º DIA<1 espaço>
```

- **149 caracteres**, **134 espaços U+0020** no total.
- `–` = **U+2013 EN DASH** (não é hífen U+002D nem travessão U+2014)
- `ª` = U+00AA · `º` = U+00BA
- Dia 2: idêntico com `2º DIA`.
- **NÃO há "UPE"** no cabeçalho do SSA 3. (Nas outras fases há: `SSA UPE – 1ª FASE`,
  `SSA UPE – 2ª FASE`. O SSA 3 / 2026 derrubou o "UPE".)
- Posições: `S` inicial em x = 42,60 (A) / 39,76 (B); o `A` final termina em 546,83 (A) / 543,99 (B).
- Existe um **segundo parágrafo vazio no cabeçalho**, Arial Bold **8 pt**, baseline 42,60.
- **NÃO há filete de cabeçalho.** (Os dois retanguinhos pretos que `get_drawings()` devolve em
  y ≈ 30,1 são a barrinha dos glifos `ª` e `º`, não filetes. Não desenhe nada ali.)

**EXCEÇÃO de mecanismo, invisível na impressão:** em 8 páginas do Dia 1 (5, 6, 8, 10, 13, 23, 28,
29) e 7 do Dia 2 (4, 8, 17, 22, 23, 24, 26) o `1º DIA` é posicionado por **tabulação** e não pelos
129 espaços. O resultado impresso difere em < 0,15 pt. **Recomendação prática: use uma tabulação
à direita na margem** — é o método robusto e dá o mesmo resultado.

### 5.2 Rodapé

- Número de página: **Arial 10 regular**, parágrafo **alinhado à direita**, **baseline y = 735,70**.
- Texto = `N` + **um espaço final** (o espaço fica pendurado fora da margem).
- Borda direita do último dígito: **547,34** (Seção A) / **544,49** (Seção B) — é isto que define
  a margem direita.
- Numeração **1 a 32**, contínua, incluindo a capa (a capa não imprime).
- Segundo parágrafo vazio no rodapé, Calibri 11, baseline 748,40.
- **NÃO há filete de rodapé.**
- **EXCEÇÃO:** Dia 1 pp. 28 e 29 → baseline **745,46**.

---

## 6. ELEMENTOS GRÁFICOS

### 6.1 Faixa (banner) de área

**O que é:** uma caixa **com borda traço-ponto, sem preenchimento**, contendo duas linhas
(nome da área; `Questões de NN a NN`).

**Geometria medida:** espessura **1,50 pt (1½ pt)**, preto puro, período do tracejado
**24,00 pt** = `traço 10,56 → vão 4,40 → traço 4,68 → vão 4,40`.

> **COMO FAZER NO WORD (resposta prática):**
> Bordas e Sombreamento → Bordas → **Caixa** · Estilo = **traço-ponto** (`— · — · —`) ·
> Cor = **Preto (Automático)** · Largura = **1½ pt** · sem preenchimento.
>
> **Não é "borda de arte"/moldura decorativa.** No PDF a borda aparece como **58 imagens
> justapostas** (34 ladrilhos de 24,00 × 1,50 pt + 8 de 24,02 + 8 cantos de 1,50 × 1,50 +
> 6 verticais), porque o Word rasteriza este estilo ao exportar. **Isso é artefato de exportação,
> não decisão de diagramação, e não precisa ser reproduzido.**
> (Prova: nos cadernos SSA1/2026 e SSA2/2026 o mesmo banner sai como traço **vetorial** de
> 1,0 pt com `dashes [4 3]`. Muda o estilo da borda, muda a saída.)

**Topo da caixa: sempre y = 44,50 pt.** As quatro caixas têm **larguras e alturas diferentes** —
isso é do original e não tem lógica editorial:

| página | envelope [x0, y0, x1, y1] | largura | altura |
|---|---|---|---|
| Dia1 p05 (Linguagens) | 36,77 · 44,50 · 551,57 · 89,90 | 514,80 | 45,40 |
| Dia1 p23 (C. Humanas) | 35,60 · 44,50 · 554,40 · 80,60 | 518,80 | 36,10 |
| Dia2 p02 (Matemática) | 35,60 · 44,50 · 554,40 · 86,50 | 518,80 | 42,00 |
| Dia2 p14 (C. Natureza) | 39,60 · 44,50 · 550,40 · 87,50 | 510,80 | 43,00 |

Texto interno **alinhado à esquerda na margem** da seção. Baselines e separação interna:

| página | linha 1 | linha 2 | Δ | parágrafo vazio |
|---|---|---|---|---|
| Dia1 p05 | 57,00 | 84,60 | **27,60** | 12 pt |
| Dia1 p23 | 58,00 | 75,30 | **17,30** | 3 pt |
| Dia2 p02 | 56,20 | 81,50 | **25,30** | 11 pt |
| Dia2 p14 | 57,20 | 82,50 | **25,30** | 11 pt |

**Textos literais** (todos com espaço à direita no fim, e **zero à esquerda** na numeração):
```
LINGUAGENS E SUAS TECNOLOGIAS            / Questões de 01 a 23
CIÊNCIAS HUMANAS E SOCIAIS APLICADAS     / Questões de 24 a 45
MATEMÁTICA E SUAS TECNOLOGIAS            / Questões de 01 a 23
CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS  / Questões de 24 a 50
```

### 6.2 Espessuras de traço — inventário arbitrado

**REGRA — só uma espessura importa: 0,50 pt (½ pt), preta.**
É a borda de **todas** as tabelas e molduras do caderno (483 objetos no Dia 1, 45 no Dia 2).
No Word: tabela de 1 célula, borda **½ pt**, preto, sem sombreamento.

**Outras espessuras presentes no PDF e o que fazer com elas:**

| espessura | onde | providência |
|---|---|---|
| **0,25 pt** preto | Dia1 p17 (13×), Dia2 pp. 10 e 14 (6×) | **IGNORAR** — está dentro de figura importada |
| **0,75 pt** preto | Dia1 pp. 1, 3, 18 (7×), Dia2 pp. 2, 3, 9, 27 (32×) | **IGNORAR** — figuras geométricas importadas |
| 2,00 pt azul (0,258 0,552 0,797) | Dia1 p27 | gráfico colorido importado |
| 1,20 pt preto | Dia1 p3 | sublinhado de `PROPOSTA DE TEMA…` (`[185,83 · 55,90 · 404,08 · 57,10]`) |
| **1,42 pt** preto | p. 1 de ambos | grade "pente" da capa |
| 1,46 pt | Dia2 p1 | contorno das letras `2º DIA` |
| branco (1,1,1) | 166 (D1) / 92 (D2) | **invisíveis** — não desenhar |

### 6.3 Molduras de estímulo (tabela de 1 célula)

**REGRA:** tabela de 1 célula de largura total, borda **0,50 pt** preta, **6,00 pt (0,21 cm) para
fora de cada margem**:

| seção | borda externa | largura |
|---|---|---|
| Seção A | **36,60 → 553,40** | **516,80 pt** |
| Seção B | **33,77 → 550,57** | **516,80 pt** |

Contém **imagem + crédito juntos**; o crédito é a última linha, **dentro** da moldura.

**Distribuição editorial (fato forte, reproduzir):**
- **Dia 1:** molduras nas pp. **4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16** — ou seja, praticamente
  só em **Linguagens**.
- **ZERO molduras nas pp. 17–32 do Dia 1** → **Ciências Humanas (pp. 23–31) não tem nenhuma.**
- **Dia 2:** só pp. **10, 21, 22** (+ 29, 30, 31, que são as caixas `RASCUNHO`).

**EXCEÇÕES de geometria** (não seguem o ∓6,00 pt): Dia2 p21 (36,90 → 546,20), Dia2 p22
(49,40 → 546,20, 2 colunas), Dia1 p4 (41,90 → 553,00).

Tabelas de **2 colunas** medidas: Dia1 p9 (verticais 34,07 / 324,32 / 549,67; horizontais 91,00 e
439,85); Dia1 p14 (39,47 / 294,42 / 549,67); Dia2 p22 (49,40 / 283,35 / 545,70).

### 6.4 Caixa `RASCUNHO` (Dia 2, pp. 29, 30, 31)

Tabela de 1 célula, 0,50 pt preto, **x 36,60 → 553,40**, **y 44,50 → 60,20** (altura 15,70 pt).
Dentro: `RASCUNHO` Arial Bold 11 centralizado (x0 263,15, baseline 56,20). Resto da página em
branco, só cabeçalho e fólio. **Sem pauta.**

### 6.5 Folha de rascunho da Redação (Dia 1, p. 4)

Tabela **41,90 → 553,00**, traço **0,50 pt**.
- **Linha do TÍTULO:** duas células, verticais em 42,30 / 104,02 / 552,70, horizontais em
  **y 84,80** e **110,83** (altura 26,03 pt). `TÍTULO` Arial Bold 11 em x0 53,50, baseline 103,74.
- **30 linhas de escrita**, só filete inferior, primeira em **y = 131,13**, **passo = 20,35 pt**
  (alterna 20,30/20,40), última em 721,40.
- **Números 1 a 30**, Arial 11 regular, **x0 = 47,08**, baseline = (y do filete − 2,21).

### 6.6 Não existe

- Filete de cabeçalho · filete de rodapé · fundo ou tarja colorida no miolo.
- A única cor do caderno está na capa e no `#0D0D0D` dos dois títulos do quadro de identificação.

---

## 7. IMAGENS

- **Imagens de conteúdo** (> 40 × 25 pt, fora da capa): **34 no Dia 1**, **23 no Dia 2**.
- Larguras de **115,71** a **511,35 pt**; alturas de **45,44** a **439,46 pt**.
  **Não há dimensão padrão. NÃO MEDIDO:** qualquer regra de proporção.
- **Centralizadas na mancha**, com folga de ±3 pt (centros medidos 292,1–298,6).
- Duas imagens lado a lado (tabela de 2 colunas): centros em ~158 e ~421 (Dia2 p14) ou
  ~176 e ~442 (Dia1 p8).

---

## 8. ESTRUTURA EDITORIAL

### 8.1 Mapa das páginas

**Dia 1** — 32 pp., 45 itens + Redação:
| pp. | conteúdo | seção |
|---|---|---|
| 1 | capa | — |
| 2 | `Caro Candidato,` — critérios da Redação | A |
| 3 | `PROPOSTA DE TEMA PARA A REDAÇÃO` | A |
| 4 | `REDAÇÃO – RASCUNHO` (30 linhas) | A |
| 5–16 | **LINGUAGENS E SUAS TECNOLOGIAS**, itens 1–17 | B (p12 = A) |
| 16–20 | opção **Inglês**, itens 18–23 | B (p19, p20 = A) |
| 20–22 | opção **Espanhol**, itens 18–23 | A |
| 23–31 | **CIÊNCIAS HUMANAS E SOCIAIS APLICADAS**, itens 24–45 | A (p29 = B) |
| 32 | `ATENÇÃO!` + `BOA PROVA!` | B |

**Dia 2** — 32 pp., 50 itens:
| pp. | conteúdo |
|---|---|
| 1 | capa |
| 2–13 | **MATEMÁTICA E SUAS TECNOLOGIAS**, itens 1–23 |
| 14–28 | **CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS**, itens 24–50 |
| 29–31 | `RASCUNHO` (3 páginas) |
| 32 | `ATENÇÃO!` + `BOA PROVA!` |

Não há página de instrução no início do Dia 2: a prova começa na p. 2.

### 8.2 Numeração dos itens

- **Contínua por caderno** (1–45 Dia 1, 1–50 Dia 2), sem reinício por área.
- **EXCEÇÃO:** a opção **Espanhol** do Dia 1 **repete** os números **18 a 23**.
- Cada item tem **exatamente 5 alternativas**.

### 8.3 Rótulos de estímulo — três sistemas convivem (inconsistência do original)

| língua | forma | formatação |
|---|---|---|
| **Português** | `Texto I`, `Texto II`, `Trecho I`, `Trecho II` (**romanos maiúsculos**) | **Arial 11 REGULAR**, na margem, sem dois-pontos |
| **Inglês** | `Text 1 (for questions 18, 19 and 20)` (**arábicos**) | **misto**: `Text N ` negrito, `(for questions` regular, os números negrito, `and` regular |
| **Espanhol** | `Texto para las cuestiones 18 y 19` | **tudo Arial Bold 11** |

**EXCEÇÕES literais do inglês (reproduzir):** `Text 1 ` tem 1 espaço após o número,
`Text 2  ` tem 2, `Text 3   ` tem 3; em `Text 2` e `Text 3` o `)` final está em negrito, em
`Text 1` está em regular.

A opção Espanhol abre com cabeçalho próprio, Arial Bold 11, na margem (Dia1 p20, baseline
353,75): `Questões de 18 a 23 (Opção Espanhol) `. **A opção Inglês NÃO tem rótulo equivalente** —
o bloco começa direto em `Text 1 (…)`.

Antes do bloco de língua estrangeira, na p. 16 (baselines 505,78 e 518,38), duas linhas em
**Arial Bold Itálico 11**, justificadas, na margem:
> *As questões de 18 a 23 avaliam o conhecimento de língua estrangeira (Inglês ou Espanhol) de
> acordo com a sua opção de idioma indicado no ato da inscrição.*

### 8.4 Texto-base em inglês (Dia 1, p. 17)

- Título em **Arial 12,5 regular**, centralizado, baseline 56,10.
- Corpo com **recuo esquerdo +0,75 cm** (x0 = 61,06) e **recuo direito −0,45 cm**
  (linhas fecham em 556,6–557,2) — é a mesma exceção do §4.4.
- **Numeração de parágrafo 1–13** na margem, em **Calibri Bold 11**, x0 entre 38,97 e 43,76
  (posição irregular — numeração manual).

---

## 9. CAPA (página 1)

Sem cabeçalho, sem fólio. Estrutura comum aos dois cadernos:

| elemento | Dia 1 | Dia 2 |
|---|---|---|
| faixa vertical com 4 fotos (esquerda, encosta na borda) | 0,00 · 20,60 · 158,90 · 733,25 | idem |
| logotipo **UPE** | 163,85 · 16,65 · 268,05 · 87,00 | 165,26 · 18,96 · 269,41 · 91,41 |
| marca **SSA 3 / PROCESSO DE INGRESSO 2026** | 285,85 · 19,85 · 547,45 · 155,25 | 292,42 · 22,31 · 554,02 · 157,71 |
| **tarja `Nº DIA`** | `178,50 · 176,15 · 547,00 · 275,35`, fundo **#ED1065** (magenta), letras **brancas** | `196,89 · 170,84 · 539,86 · 269,90`, fundo **#FAC6C7** (rosa claro), letras **pretas** |

**Bloco de título — as duas capas são construídas de forma diferente:**
- **Dia 1: texto vivo.** `CADERNO DE ` Arial Bold **40 pt** (x0 220,05, baseline 350,75);
  `PROVAS ` Arial Bold 40 (x0 270,05, baseline 396,75) — entrelinha **46,00 pt**.
  Áreas em Arial Bold **20,90 pt**: baselines 438,48 · 472,43 · 496,46.
- **Dia 2: convertido em curvas** (376 objetos de desenho). Sobra um texto residual invisível
  `CADERNO DE PROVAS ` em Arial Bold 10,72 pt. **Corpo tipográfico do Dia 2: NÃO MEDIDO.**

**Quadro `DADOS DE IDENTIFICAÇÃO` (idêntico nos dois):**
- `DADOS DE IDENTIFICAÇÃO DO(A) CANDIDATO(A) ` Arial Bold 12, cor **#0D0D0D**, baseline 587,47.
- `Não deixe de preencher as informações a seguir. ` Arial Bold 12, #0D0D0D, baseline 601,28.
- Grade vetorial, traço **1,42 pt** preto, retângulo externo **169,94 → 550,49**, **612,92 → 735,86**;
  4 faixas de rótulo alternadas com 4 "pentes" (24 divisórias no 1º, 23 nos demais).
  **Os passos das divisórias NÃO são iguais** (15,31 a 19,19 pt) — grade feita à mão.
- Rótulos **Calibri Bold 10,45 pt**, x0 = 174,03, baselines 624,22 · 652,53 · 684,94 · 718,76.
  O alinhamento das segundas etiquetas é feito com **espaços digitados**, não tabulação.

---

## 10. O QUE MUDA ENTRE AS FASES (para não confundir estilo da casa com o SSA 3)

Medido em `SSA1_2026_Prova_Dia1.pdf` e `SSA2_2026_Prova_Dia1.pdf` (escopo fechado, 6 parâmetros).

| parâmetro | SSA 1/2026 | SSA 2/2026 | **SSA 3/2026** | é estilo da casa? |
|---|---|---|---|---|
| tamanho da página | 20,5 × 27,5 cm | 20,5 × 27,5 cm | **20,5 × 27,5 cm** | **SIM** |
| duas seções de margem (39,76 / 42,60) | sim | sim | **sim** | **SIM — não é defeito deste caderno** |
| largura da mancha | **18,01 cm** | 17,80 cm | **17,81 cm** | SSA2 = SSA3; SSA1 é mais largo |
| margem direita da folha | 1,09 cm | 1,30 cm | 1,19 cm | varia |
| entrelinha do corpo (Arial 11) | 12,65 pt (Simples) | 12,65 pt | **12,65 pt** | **SIM** |
| banner: corpo/fonte | Arial Bold **12** | Arial Bold **12** | **Arial Bold 12** (Dia 1) | **SIM** (o 11 pt do Dia 2 é a anomalia do SSA 3) |
| banner: borda | vetor 1,0 pt, tracejado `[4 3]` | vetor 1,0 pt, `[4 3]` | **1,5 pt traço-ponto, rasterizado** | **NÃO — é do SSA 3** |
| cabeçalho | `SSA UPE – 1ª FASE` + 120 esp. + `1º DIA ` | `SSA UPE – 2ª FASE` + 122 esp. + `1º DIA ` | **`SSA – 3ª FASE` + 129 esp. + `1º DIA `** | **NÃO — o SSA 3 tirou o "UPE"** |
| espaço extra entre alternativas | não | não | **não** | **SIM** |

---

## 11. DEFEITOS DO ORIGINAL — verificados, reproduzir só se for imitação fiel

| defeito | medição |
|---|---|
| Dia1 p8: grade de tabela chega a **x = 583,87** e 582,27, **fora da folha** (581,20) | 7 objetos transbordam; **todos brancos**, logo invisíveis |
| Dia1 pp. 28–29: fólio em **y = 745,46** em vez de 735,70 | confirmado, só nessas duas |
| Dia1 p32: `BOA PROVA` em **Arial Bold 18** + `!` em **Arial regular 18** | confirmado; no Dia 2 o `!` está em negrito |
| Dia2 item 39 (p23): rótulos em **45,90**, texto em **63,90** | confirmado; item 40 na mesma página usa 42,60 |
| Dia1 p23: `CORRETAMENT` em negrito e o `E` final em redondo | reportado por B, **NÃO REVERIFICADO** |
| Dia1 p8: duas linhas de crédito em **7,87 pt** | confirmado |
| Quatro banners com quatro larguras diferentes | confirmado (510,80 / 514,80 / 518,80 / 518,80) |
| Recuo direito −0,45 cm ligado/desligado questão a questão nas pp. 5–18 | confirmado (§4.4) |
| Cabeçalho posicionado ora por 129 espaços, ora por tabulação | confirmado (§5.1) |

---

## 12. NÃO MEDIDO / SEM RESPOSTA

- **Causa** do recuo direito de −0,45 cm (recuo digitado, herança de colagem ou quebra de seção
  contínua). O PDF não guarda a intenção. Para reprodução é indiferente.
- **Qual entrada da galeria de bordas do Word** produziu o traço-ponto de 1½ pt rasterizado.
- **Regra editorial** que escolhe entre parágrafo vazio de 11 pt e de 6/7 pt (a hipótese "caber na
  página" é plausível mas não provada).
- **Totais absolutos de blocos de crédito** (a regra de 8 pt está firme; as contagens dependem do
  critério de recorte).
- **Corpo tipográfico do bloco de título da capa do Dia 2** (está em curvas).
- **Dia 2 do SSA 1 e do SSA 2** — fora do escopo medido.
- **Qualquer regra de dimensão ou proporção das imagens de conteúdo.**
