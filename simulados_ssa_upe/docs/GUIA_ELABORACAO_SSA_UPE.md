# Guia de Elaboração e Revisão de Itens — Simulados SSA/UPE

Documento de referência para o coordenador revisar e reescrever itens. Consolida convenções de
forma, linguagem e construção observadas nos cadernos oficiais do SSA (processos 2023 a 2026,
fases 1, 2 e 3) e os padrões editoriais já firmados neste repositório.

**Base de evidência.** As contagens deste guia vêm de 774 registros extraídos automaticamente de
nove cadernos oficiais (`corpus/oficial_referencia`, `oficial_teste_oculto`, `oficial_validacao`),
das análises em `analysis/` e da auditoria cega do Simulado 01
(`analysis/RELATORIO_INCOERENCIAS_PADRAO_SSA_SIMULADO_01_2026-07-28.md`). Extração automática
tem ruído de diagramação: os números indicam ordem de grandeza e tendência, não estatística fina.

Documentos irmãos, que este guia não substitui: `GUIA_DE_ESTILO_SSA_UPE.md` (resumo curto para o
elaborador), `../../estrutura_provas/docs/METODO_ESPELHO.md` (originalidade),
`BANCO_DE_ERROS_RECORRENTES.md` (o que já foi corrigido em áudio),
`PROMPT_AUTO_REVISAO_ELABORADOR_SSA.md` (protocolo longo de revisão assistida).

---

## 1. Estrutura da prova

O SSA é aplicado em **dois dias**, com **45 questões por dia** (90 por caderno), todas de
**múltipla escolha com cinco alternativas (A–E)**. Não há item de julgamento, nem resposta
construída, nem resposta numérica em campo próprio: quando o item é de cálculo, o resultado
aparece **como alternativa**.

| dia | bloco | posições (exemplo SSA 1 / 2025) |
|---|---|---|
| 1º | Linguagens e suas Tecnologias | 01 a 23 |
| 1º | Ciências Humanas e Sociais Aplicadas | 24 a 45 |
| 2º | Matemática e suas Tecnologias | 01 a 22 |
| 2º | Ciências da Natureza e suas Tecnologias | 23 a 45 |

As tarjas de bloco são escritas por extenso, em caixa alta, seguidas de "Questões de NN a NN".

**Língua estrangeira.** As últimas posições do bloco de Linguagens são de LE, com **duas rotas
excludentes** (Inglês ou Espanhol) conforme a opção da inscrição. A faixa varia por edição —
"Questões de 20 a 23" no SSA 1/2025, "Questões de 18 a 23" em outra. A prova traz a nota:

> As questões de 20 a 23 avaliam o conhecimento de língua estrangeira (Inglês ou Espanhol) de
> acordo com a sua opção de idioma indicado no ato da inscrição.

E, em seguida, "Questões de 20 a 23 (Opção Inglês)" / "(Opção Espanhol)". Na revisão, **cada rota
é validada separadamente**, mas as duas ocupam a mesma posição lógica: o candidato responde 90
itens, não 90 + LE.

**Tempo.** Quatro horas para 45 itens. Esse é o teto real que limita a extensão do caderno.

**Diferença de fundo em relação ao PAS.** O PAS é interdisciplinar por construção: um estímulo
dispara itens de áreas diferentes. O SSA é **disciplinar**: cada item pertence a uma disciplina
identificável, e o cruzamento entre áreas, quando ocorre, é interno ao item. Não importar do PAS
a lógica de bloco interdisciplinar.

---

## 2. Anatomia do item

O item oficial tem quatro partes, nesta ordem:

1. **Chamada do estímulo** — uma linha curta: "Leia o texto a seguir.", "Observe a imagem a
   seguir.", "Analise as imagens a seguir.", "Observe o cartum a seguir."
2. **Estímulo** — texto, imagem, gráfico, tirinha, tabela, poema, obra, situação — com o crédito
   ao pé (seção 5).
3. **Texto de transição** — uma ou duas frases que ligam o estímulo ao que será cobrado. É marca
   forte do SSA e o item autoral costuma esquecer.
4. **Comando** — a pergunta ou a instrução de marcação (seção 3).
5. **Cinco alternativas A–E** (seção 4).

Exemplos reais de transição + comando colados:

> Observe a imagem de satélite a seguir. Essa imagem corresponde à foz do Rio São Francisco.
> **Sobre os aspectos geomorfológicos existentes nesse recorte, é CORRETO afirmar que a área…**

> Analise a imagem a seguir. Ela foi organizada por Josué de Castro, grande cientista (…).
> **Acerca de sua análise e conhecimento dos ambientes brasileiros, identifique a alternativa
> correta.**

> Observe o cartum a seguir. Ele tematiza a validade das espécies, a função dos seres no
> ambiente. **Sobre esse tema e sua relação com a evolução (…), assinale a alternativa CORRETA.**

Note o padrão da transição: **"Ela/Ele + verbo"** retomando o estímulo, ou **"Essa imagem
corresponde a…"**. É descritiva e neutra.

> ⚠ **A transição descreve; não interpreta.** O defeito nº 1 da auditoria do Simulado 01 foi
> exatamente aqui: o preâmbulo já explicava o conceito, já apresentava a oposição interpretativa
> ou já entregava a classificação que o comando pedia em seguida (Q03, Q04, Q10, Q17, Q37, Q87).
> A resposta correta virava paráfrase do enunciado. **Teste:** se apagar o estímulo e a transição,
> o candidato ainda precisa saber alguma coisa para responder? Se sim, ótimo. Se a transição
> contém a conclusão que o item deveria cobrar, corte a conclusão e deixe só a evidência.

---

## 3. Comando — fórmulas da banca

### 3.1 A marca formal: CAIXA ALTA no operador de correção

Nas 774 posições, aparecem `CORRETA` (108), `CORRETO` (43), `CORRETAMENTE` (31), `CORRECTA`
(7, Espanhol), `CORRECT` (2, Inglês). Em geral vem também em negrito na diagramação.

**`INCORRETA` não ocorre nenhuma vez.** O SSA não usa comando negativo. Também não usa
"Analise as afirmativas I, II e III", nem certo/errado, nem "todas as anteriores".

### 3.2 As fórmulas efetivamente usadas

Por frequência de abertura do comando:

| fórmula | uso |
|---|---|
| `Qual é…? / Quantos…? / Quantas…?` (42) | pergunta direta; padrão de Matemática e de itens factuais |
| `Sobre esse/essa …, assinale a alternativa CORRETA.` (34 aberturas com "Sobre") | o cavalo de batalha da prova |
| `Assinale a alternativa CORRETA.` (28) | fecho isolado, depois de transição completa |
| `Sobre …, é CORRETO afirmar que` (46 ocorrências de "é CORRETO afirmar") | enunciado incompleto; alternativas completam |
| `Acerca de/do …, assinale a alternativa CORRETA.` (7) | variante de "Sobre" |
| `Com base no texto e nas imagens, podemos afirmar que` (47 com "Com base") | |
| `Considerando … / Considere …` (46 / 22) | abre condição ou dado |
| `Assinale a alternativa que apresenta CORRETAMENTE …` | quando a resposta é uma lista/par de termos |
| `Determine …` (3) | Física/Química com resultado numérico |
| `Identifique a alternativa correta.` | variante ocasional |
| `Qual das alternativas aponta a informação CORRETA?` | variante ocasional |

Chamadas de estímulo, por frequência no corpus: `Leia` (139), `Observe` (94), `Analise` (39),
`Atente para` (1).

### 3.3 Regras de redação do comando

- **"alternativa"**, nunca "opção" (o inverso do PAS). Em Espanhol, "opción"/"respuesta"; em
  Inglês, "alternative".
- Comando que termina em marcação encerra com **ponto** ("assinale a alternativa CORRETA.").
  Comando com enunciado incompleto **não** leva dois-pontos nem ponto: termina no ar
  ("…é CORRETO afirmar que"), e as alternativas seguem em minúscula. Dois-pontos só quando o
  enunciado apresenta explicitamente uma lista ("…especialmente, nos seguintes trechos:").
- Uma pergunta, um recorte. Se o comando pede duas coisas ("o nome da propriedade coligativa
  **e** o que faz a neve derreter"), as cinco alternativas precisam responder às duas de forma
  paralela — caso contrário separe em dois itens.
- **Não repetir o mesmo molde entre disciplinas.** Isso é achado explícito da auditoria: 24
  comandos com "assinale a alternativa", 14 com "com base", 17 com "considerando", "assim" em
  dez itens relevantes. Cada fórmula é legítima; a repetição transversal é que denuncia autoria
  única. Ao revisar o caderno inteiro, varie a sintaxe **em função da operação**: identificação,
  inferência, comparação, cálculo, aplicação de modelo, avaliação de evidência.

---

## 4. Alternativas

### 4.1 Forma

- **Cinco alternativas, A–E**, uma única defensável.
- Dois formatos, ambos frequentes no corpus (3.738 alternativas medidas: 1.601 iniciando por
  maiúscula, 1.270 por minúscula):
  - **frase própria** → inicia em maiúscula e termina em ponto;
  - **complemento do enunciado incompleto** → inicia em minúscula; ponto no fim (68% do total
    termina em ponto).
- Formato composto **"resposta + justificativa"** ("*basquete, pois, de acordo com a Segunda Lei
  da Termodinâmica…*"; "*0,12 mol/L, estando dentro do parâmetro do vinagre comercial*") existe,
  mas é minoritário (~5%, concentrado em Ciências da Natureza, ~2 itens por prova). Não
  transformar em molde da prova toda.
- Paralelismo sintático entre as cinco. Se duas começam por verbo e três por substantivo, a
  assimetria já orienta o candidato.

### 4.2 Extensão por área — a régua real

A extensão das alternativas **não é uniforme na prova**: é função da área. Mediana de palavras
por alternativa no corpus oficial:

| área | mediana de palavras por alternativa |
|---|---|
| Matemática | 2 |
| Física | 2 |
| Sociologia | 5 |
| Química | 8,5 |
| História | 8,6 |
| Filosofia | 14,7 |
| Língua Estrangeira | 16 |
| Arte | 17,9 |
| Português | 18,4 |
| Biologia | 19,9 |
| Educação Física | 26,1 |

Uso na revisão: alternativa de 25 palavras em Matemática ou Física está fora do padrão; miniensaio
de 60 palavras em Português é possível, mas cinco miniensaios seguidos cansam e foram apontados
como defeito no Simulado 01 (Q15, Q17). Item de exatas com alternativa longa quase sempre é sinal
de que a operação foi empurrada para dentro da alternativa.

### 4.3 Pista de gabarito — o problema mais recorrente do nosso material

Na auditoria do Simulado 01, **a correta era a alternativa mais longa em 59 dos 94 registros** e a
única mais longa em 51 — o acaso, com cinco alternativas, produziria ~19. Pelo critério estrito do
auditor (correta acima de `max(3, mediana × 1,35)` palavras) só 5 de 94 estouravam. A leitura
correta: a correta é **marginalmente** a mais longa quase sempre, e raramente muito mais longa.
Isso não desequilibra grosseiramente a prova, mas entrega o gabarito a quem usa a heurística
"marque a mais completa".

O comprimento é só o sintoma. Na prática, a correta autoral costuma:

- qualificar a afirmação com mais precisão;
- evitar os absolutos que os distratores usam;
- integrar **todas** as etapas do estímulo, enquanto as demais reduzem o objeto a um aspecto;
- soar mais moderada e cautelosa;
- incluir exceções e relações causais ausentes nas outras.

**Correção certa:** equalizar a *qualidade lógica* das cinco. Não basta encurtar a correta nem
inflar as demais. Cada distrator precisa ser tão moderado, tão qualificado e tão bem escrito
quanto a correta — errando um ponto específico.

### 4.4 Distribuição do gabarito

No Simulado 01: A=24, B=23, C=21, D=16, E=10. A letra E ficou muito abaixo, e isso somado à pista
de extensão vira problema real. **Não corrigir trocando letras no gabarito:** reordene as
alternativas do item e valide a resposta de novo. Conferir a distribuição **depois** de corrigir
ou substituir os itens, nunca antes.

---

## 5. Referências e créditos

O SSA usa **ABNT completa**, com sobrenome em caixa alta e inversão — exatamente o contrário do
padrão enxuto do PAS. Não importar o estilo do PAS.

### 5.1 Livro, artigo e obra literária

> SOBRENOME, Nome. **Título**. Cidade: Editora, ano. p. NN.

Exemplos reais:

- MARX, Karl. **Miséria da filosofia**. São Paulo: Global, 1985. p. 90.
- FANON, Frantz. **Pele negra, máscaras brancas**. São Paulo: Ubu, 2020. p. 230.
- GONZALEZ, Lélia; HASENBALG, Carlos. **Lugar de negro**. Rio de Janeiro: Zahar, 2022. p. 46-47.
- LINS, Osman. **Lisbela e o prisioneiro: comédia em 3 atos**. [livro eletrônico] 4. ed. São Paulo: Planeta do Brasil, 2023.
- SOARES, Carmen Lucia. **Imagens da educação no corpo**: estudo a partir da ginástica francesa no século XIX. 3. ed. Campinas: (…).

Variações que a banca aceita: iniciais em vez de nome por extenso (`SANTOS, B. S.`), `(Orgs.)`
para coletâneas, `In:` para capítulo/coletânea, tradutor quando relevante
(`Tradução: Hygino H. Domingues`), volume/número/página em periódico
(`Cadernos de História, v. 15, n. 1, p. 23-38, 2016`).

### 5.2 Internet — o crédito mais comum

> Disponível em: `<URL completa>`. Acesso em: DD mmm. AAAA. Adaptado.

Exemplos reais:

- Disponível em: https://litoplan.com.br/2022/06/14/saude-e-amor. Acesso em: 05 ago. 2024. Adaptado.
- Disponível em: https://ediedson.tumblr.com/image/58062377686. Acesso em: 04 set. 2024.
- Disponíveis em: https://revistapesquisa.fapesp.br/as-raizes-da-fome/. Acesso em: 15 jul. 2024. Adaptado.

Detalhes de forma conferidos no corpus:

- `Acesso em:` aparece 155 vezes; `Disponível em:` 43 — ou seja, **em muitos itens o crédito é só a
  data de acesso**, porque a URL foi encurtada ou embutida no texto do estímulo. Ainda assim,
  para nós, o link completo é obrigatório na entrega (rastreabilidade).
- Data no formato **DD mmm. AAAA**, mês abreviado com ponto (`05 ago. 2024`), exceto maio/junho/
  julho, que aparecem por extenso (`30 maio 2024`, `10 julho 2024`). `DD/MM/AA` aparece, mas é
  minoritário — preferir o formato abreviado.
- Duas fontes no mesmo estímulo: crédito completo de cada uma, em sequência.
- Quando há mais de um estímulo, o plural concorda: **Disponíveis em:**.

### 5.3 Nota de adaptação

Frase própria no fim do crédito, com ponto, **concordando com o gênero do estímulo**:

- `Adaptado.` (67 ocorrências) — texto, excerto, trecho;
- `Adaptada.` (8) — imagem, tirinha, figura;
- `(adaptado)` entre parênteses (12) — variante dentro da referência ABNT;
- `Excerto adaptado.` — quando o corte é grande.

Nunca "(com adaptações)" — isso é PAS.

### 5.4 Nomeação dos elementos

- Textos: **Texto 1, Texto 2, Texto 3…** (115 ocorrências), numeração contínua ao longo do bloco,
  não reiniciada por questão. Em LE: `Text 9`, `Texto 9`.
- Imagens: **Imagem 1 / Imagem 2** ou **Imagem A / Imagem B**; **Figura 1**; também
  "perfil esquemático", "mapa-múndi", "imagem de satélite", "chamada de jornal", nomeados pelo
  que são.
- Supressões: **[...]** — o oposto da convenção do PAS.
- Gênero e campo declarados no próprio corpo do texto quando importam para o item:
  "o Texto 3, um excerto da Lei Maria da Penha, um exemplo de texto **do campo de atuação na vida
  pública**"; "os Textos 4 e 5, respectivamente um trecho de poema e uma letra de música, ambos
  **do campo artístico-literário**"; "um poema de Adélia Prado (**campo artístico-literário**)
  reproduzido numa postagem do Facebook, gênero **do campo da vida pessoal**". Isso é vocabulário
  da BNCC e aparece sobretudo em Português — é uma das marcas mais difíceis de imitar sem
  entender, e uma das mais fáceis de conferir.

---

## 6. Estímulos e textos compartilhados

### 6.1 Gêneros, por frequência nas provas recentes

gráfico (65), poema (46), conto (39), mapa (26), notícia (26), charge (22), tabela (21),
quadrinho (20), tela/pintura (20), meme (19), infográfico (17), canção (17), tirinha (12),
cartum (12), fotografia (11), cordel (4).

**Charge, tirinha, cartum e quadrinho somam ~4 itens por prova.** É gênero de peso, não detalhe.
Fontes mais usadas pela banca: g1, CNN Brasil, letras.mus.br, Domínio Público, Wikipédia, BBC,
Pixabay, Freepik, Google Arts & Culture.

### 6.2 Dois itens sobre o mesmo texto

O SSA amarra duas questões ao mesmo estímulo com regularidade — no SSA 1/2026 há três pares no
1º dia e um no 2º; em LE, todo o bloco roda sobre dois ou três textos. Marcação oficial:
`Text 9 (for questions 20, 21, and 22)`, `Texto para las cuestiones 20 y 21`.

Meta adotada: **4 pares por prova + o bloco de LE dividido em pares.**

Ao revisar um par, checar o que o PAS chama de duplicação: os dois itens têm de testar operações
diferentes sobre o mesmo texto (um de leitura literal, outro de inferência; um de forma, outro de
sentido). Se um dos dois pudesse ser respondido por quem acertou o outro, realoque.

### 6.3 Contexto funcional

Teste obrigatório, aplicado a cada item: **o que muda na resolução se eu apagar o contexto?**
Se a resposta for "nada", o contexto é decorativo — integre uma informação necessária ou
simplifique o item. Casos reais do Simulado 01: Alto do Moura ilustrando as quatro causas de
Aristóteles, mas a tarefa terminava em nomear Aristóteles (Q41); regulamentação da Anvisa e
imagem irrelevantes para reconhecer lactose/dissacarídeo/lactase (Q72).

Corolário: **não se dá "cara de SSA" acrescentando Pernambuco, atualidade, sustentabilidade,
gráfico ou notícia**. A regionalidade do SSA é real e deve ser preservada — mas participando da
resolução (frevo, mamulengo, Alto do Moura, rio São Francisco, sertão, cana), não como moldura.

### 6.4 Imagens

- Registrar se a imagem é **necessária** à resolução, se é autoral ou licenciada e quem a produz.
- Legenda, escala e resolução precisam sobreviver à diagramação.
- **Print como estímulo:** erro já registrado em áudio — texto do print sai pequeno demais, ou o
  elemento gráfico ocupa espaço demais. Na prova oficial o texto do estímulo aparece bem maior.
  Recortar/remontar o print até o texto ficar pelo menos do tamanho da prova oficial.
- Na planilha, `Imagem?` e `2 ou + textos` são derivadas **do espelho**, não do item autoral:
  `FALSE` (nenhuma figura), `TRUE` (uma) ou o número. Contam como figura: foto, gráfico, mapa,
  charge, tirinha, esquema, figura geométrica. **Não** contam: tabela, quadro de texto, fórmula em
  linha, tarja de seção.

---

## 7. Distratores

### 7.1 O princípio

Cada distrator corresponde a **um erro real, específico e diferente** de leitura, conceito ou
procedimento — o tipo de erro que um estudante daquela série efetivamente comete. Um bom
distrator é informação pedagógica: quem marcou B errou *aquilo*.

### 7.2 O que a auditoria pegou (e o que reescrever)

Defeitos recorrentes no material autoral:

- **absolutos como muleta** — "sempre", "nunca", "exclusivamente", "apenas", "elimina", "totalmente";
- **vários erros factuais na mesma alternativa** (Q72 errava simultaneamente grupo químico, classe
  do carboidrato e enzima; Q15 tinha um erro ostensivo por distrator longo);
- **pseudoconceito inventado** — "cooperação intermodal burguesa" (Q27) não é confusão plausível
  de estudante nenhum; denuncia elaboração;
- **inversão mecânica da correta**;
- **lista nominal sem vínculo** — quatro filósofos que nada têm a ver com a situação (Q41);
- **pares terminológicos distantes** do caso descrito (Q37);
- **opção caricatural**, que ninguém marcaria.

Regra prática de reescrita: escreva primeiro a resposta correta, depois **os quatro erros** que
quer diagnosticar, e só então redija as alternativas — cada uma com um erro, no mesmo registro e
com a mesma cautela da correta.

### 7.3 Absolutos

O SSA usa absolutos, e às vezes o erro do distrator *é* o absoluto. O defeito é o **padrão**: se
em cinco itens seguidos os distratores caem por "sempre/nunca", o bloco perde poder
discriminatório e o candidato treinado responde a prova sem ler o estímulo.

---

## 8. Extensão, densidade e ritmo

- Espelho 2025: mediana ≈ 161 palavras por posição, média ≈ 198 (incluindo textos-base
  compartilhados). Simulado 01: média ≈ 177, mediana 154,5, mínimo 44, máximo **839**.
- Medianas de estímulo + comando por área no corpus oficial (indicativas, extração automática):
  Física 122, Química 104, Matemática 94, Biologia 84, Ed. Física 76, Sociologia 69, História 68,
  Geografia 47, Filosofia 45, Arte 38, Português 33 (deflacionado por texto compartilhado),
  LE 20.
- **Nenhum limite universal de palavras.** O que se mede é proporção: estímulo, comando,
  alternativas, elementos visuais e número de etapas, separadamente. Item longo com quatro etapas
  reais é legítimo; item de 460 palavras para uma leitura elementar de gráfico não (Q56).
- **Ritmo é problema de caderno, não de item.** O Simulado 01 alternava picos de 834, 461, 442,
  425 e 340 palavras com itens de reconhecimento curto, sem transição. Ao fechar a prova, releia
  os dois percursos de 90 itens na ordem e estime o tempo por bloco.

---

## 9. Linguagem e voz

### 9.1 Princípio geral

O enunciado nunca pode ser mais difícil que o estímulo. Ler o item isolado: um estudante do ano
correspondente (1º ano para SSA 1, 2º para SSA 2, 3º para SSA 3) entende a pergunta?

### 9.2 Registro

- Português corrente, formal e direto. Voz ativa quando possível.
- Frase **corrida e coesa**, não "pontuada". Erro já corrigido em áudio: alternativas em frases
  curtas emendadas por ponto, ou trecho enfiado só para puxar o assunto, sem ligação lógica com o
  resto da alternativa.
- Cortar conectivo que apenas marca relação já evidente ("uma vez que", "de modo que", "assim",
  "deste modo", "tendo em vista"). "Assim" é reincidente no nosso material.
- Verbo de inferência para inferência real ("é possível inferir que", "podemos concluir que",
  "pode-se afirmar que"). Quando a informação está explícita: "de acordo com o texto",
  "segundo o texto", "como se vê no Texto 3".

### 9.3 Sinais de redação artificial ou molde único

Procurar **constelações**, nunca um sinal isolado: abertura genérica com explicação excessiva
antes de cobrança simples; transições que serviriam para qualquer tema; paráfrases sucessivas;
cadência uniforme; alternância entre linguagem sofisticada e imprecisão conceitual; contexto
regional decorativo; alternativas polidas e cognitivamente vazias; correta mais longa e cheia de
ressalvas; distratores que só trocam palavras-chave; resolução que repete a correta sem
demonstrá-la; fonte vaga; o mesmo molde em vários itens.

Ao corrigir, retirar o preenchimento genérico e a uniformidade mecânica — **sem** introduzir erro,
coloquialismo forçado ou estranheza deliberada para "parecer humano".

---

## 10. Matemática e Ciências da Natureza

- **Resultado é alternativa.** Mediana de 2 palavras por alternativa em Matemática e Física:
  são números com unidade. Conferir numericamente **as cinco**, não só a correta — distrator de
  cálculo tem de corresponder a um erro de procedimento identificável (esqueceu de converter,
  usou raio por diâmetro, somou em vez de compor).
- **Bloco de constantes.** O bloco de CN abre com as constantes gerais:
  > Nas questões com respostas numéricas, considere o módulo da aceleração da gravidade como
  > g = 10,0 m/s², a densidade da água ρ = 1,0 g/cm³, a constante da gravitação universal como
  > G = 6,7 × 10⁻¹¹ m³kg⁻¹s⁻², a massa da Terra M_T = 6,0 × 10²⁴ kg e o número π = 3.
- **`Dados:` no item** (13 ocorrências) para o que é específico daquela questão, sempre antes do
  comando:
  - `Dados: H = 1 g/mol; C = 12 g/mol; O = 16 g/mol; N = 14 g/mol.`
  - `Dados: massas molares (g/mol): Cr = 52. Constante de Faraday = 96500 C/mol`
  - `(Dados: Tempo de meia-vida do Carbono-14 = 5730 anos)`
- **Aproximações** no próprio comando, entre parênteses: "(utilize π = 3)", "aproximadamente".
- Tom de Matemática: situação concreta, curta, com uma pessoa ou um projeto ("uma artista está
  projetando um painel decorativo", "Marina vai viajar de Garanhuns a Santa Cruz do Capibaribe"),
  e pergunta direta ("Qual é a razão entre…?", "Quantas são as possibilidades distintas…?").
  Figura com cotas e hachura.
- Tom de CN: texto de divulgação/notícia seguido de "Sobre …, é CORRETO afirmar que", **ou**
  narrativa de laboratório com `Dados:`. Ancoragem cotidiana e regional (rapadura de cana,
  vinagre de feira).
- **Refazer a conta do zero** antes de aceitar qualquer gabarito. Item de Física/Matemática com
  imagem: conferir se a figura preserva os dados de que a resolução depende — dois itens do
  Simulado 01 (Q70, Q74) perderam vetores e massas na montagem e ficaram insolúveis.

---

## 11. Língua Estrangeira

Duas rotas independentes, mesmas posições. Os textos são compartilhados por 2–3 itens.

**Espanhol** — comandos reais:
`elija la opción CORRECTA`, `Elija la respuesta CORRECTA sobre…`,
`Marque la opción que mejor indica…`, `¿Cuál opción a continuación mejor define…?`,
`Elija la opción que guarda CORRECTAMENTE el sentido de "luego de"…`,
`Tras la lectura de la sinopsis (Texto 9), considerando este género textual, elija la opción CORRECTA.`

**Inglês** — comandos reais:
`According to the text, when you buy a car you…`,
`Mark the CORRECT alternative to complete each dialogue with the proper phrasal verb.`,
`Considerando o contexto e a gramática da língua inglesa, é CORRETO afirmar que os termos
sublinhados são, respectivamente,` (comando em português sobre texto em inglês — ocorre).

Observações de revisão:

- O SSA cobra **gênero textual, uso linguístico e vocabulário em contexto** ("o sentido que se
  pode extrair do título da crônica", "o uso de comillas na palavra 'desaparición'", "a expressão
  'a sueldo' significa trabalhar…"), não gramática descontextualizada.
- O item pode referir-se a um parágrafo específico: "Observe o início do 6º parágrafo: (…)",
  "Sobre o 1º parágrafo do Text 9".
- A nota de adaptação e o crédito ficam em português no caderno; o texto, no idioma.

---

## 12. Verificação factual e risco de recurso

**Nenhum gabarito é fixado sem verificação externa.** Antes de aprovar:

- refazer a resolução de forma independente, sem olhar o gabarito declarado;
- **tentar defender cada uma das cinco alternativas como correta** — se uma segunda sobrevive a
  uma leitura razoável, é problema de validade, não de estilo;
- conferir o conteúdo contra o programa oficial da fase;
- confirmar dados, unidades, datas, autoria, nomenclatura, fonte e crédito;
- provar que a correta está entre as alternativas;
- testar ambiguidade do comando;
- conferir correspondência entre versão, resolução e gabarito.

**Risco de recurso** — sempre em dois eixos separados:

- *chance de contestação*: baixa / média / alta;
- *força técnica da contestação*: baixa / média / alta / crítica.

Formular a melhor tese que um candidato informado usaria e tentar indeferi-la **apenas com o item
publicado**. Intenção não escrita não resolve ambiguidade. **Força alta ou crítica bloqueia a
aprovação** até o fundamento desaparecer.

---

## 13. Obras indicadas, matriz e originalidade

- **Obras da lista:** ficam no **1º dia**, no bloco de Português/Linguagens (em 2017–2026, zero
  ocorrências no 2º dia do SSA 1). O histórico oficial é de 1 a 4 obras por prova (2,6 em média no
  SSA 1; 3,6 no SSA 2) — a banca **não** cobre a lista inteira. Nossa decisão editorial, porém, é
  cobrir: **pelo menos uma questão por obra da lista do manual vigente** (6 no SSA 1, 8 no SSA 2),
  porque cobertura de estudo prevalece sobre fidelidade estatística nesse ponto.
- **Matriz:** localizar o conteúdo na matriz da fase correta e classificar o vínculo como
  `direto`, `parcial`, `fora da matriz atual` ou `não classificado`. Não forçar correspondência
  para o item parecer válido. Só `direto` entra em contagem de frequência. Frequência histórica é
  referência editorial — não é cota nem previsão.
- **Espelho:** o espelho copia a **forma** (estrutura, presença de imagem, número de textos,
  extensão das alternativas, dificuldade-alvo) e **troca completamente o conteúdo e o ponto de
  vista**. Dois erros já registrados em áudio: (a) manter o assunto do estímulo do espelho depois
  que o conteúdo pedido mudou — fotos de características de animais num item que virou citologia;
  (b) manter o viés ideológico do texto original, produzindo adaptação disfarçada de espelho.
- **Dificuldade** é pedida pela coordenação, não herdada do espelho. Se o pedido foi "enfoque
  teórico, dificuldade alta", não vale entregar item de atualidade fácil porque o espelho era uma
  notícia.

---

## 14. Preferências editoriais na revisão

- **Estrutura enxuta do parecer.** Ao analisar um item ou bloco pronto, duas seções:
  1. **Gabarito e verificação factual** — a resposta de cada item, com a checagem embutida no
     raciocínio (sem seção separada de "fatos");
  2. **Ajustes textuais** — construção, forma e linguagem fundidas (contexto decorativo, distrator
     fraco, pista de extensão, transição que antecipa, comando, referência, transcrição, gramática,
     fluidez).
- **Item certo: só o gabarito.** Sem justificativa, a menos que a equipe questione. Item com
  problema: justificativa breve, sem excesso de detalhe.
- **Problema apontado = reescrita pronta.** Entregar a versão final colável, não a descrição da
  sugestão. Para mudanças relevantes, mostrar `antes → depois → motivo`.
- **Três níveis de intervenção**, escolhidos explicitamente: *correção local* (o caminho central
  continua válido), *reconstrução funcional* (conteúdo/habilidade valem, mas estímulo, comando ou
  distratores precisam ser redesenhados), *substituição* (validade, originalidade ou vínculo com a
  matriz não se recuperam). Não reconstruir o que um ajuste local resolve.
- **Cinco versões A–E** somente quando o item for genérico, superajustado, divergente ou exigir
  substituição — cinco itens realmente diferentes, variando em pelo menos três dimensões (tipo de
  estímulo, operação, relação estímulo-comando, mecanismo dos distratores, etapas, extensão), não
  cinco paráfrases. Recomendar uma e manter as cinco para escolha humana.
- **Ajustes de fluidez por iniciativa própria**, sempre que necessário (ambiguidade de sujeito,
  redundância, eufemismo desnecessário), mesmo sem pedido.
- **Preservar autoria.** Elogiar apenas o que deve ser mantido; não desmontar o que funciona.
- **Citação de item oficial como modelo sempre identifica fase e processo** — "SSA 1, processo
  2025, 1º dia, Q26". Nunca citar item sem essa referência, nem em conversa informal.
- **Entrega do elaborador sem gabarito volta.** Erro recorrente: `.docx` pronto, com estímulo e
  alternativas, sem marcar a correta.
- **O caderno de aplicação não pode conter marca de resposta.** O Simulado 01 tinha `(Correta)`,
  `(Gabarito)`, `(C)`, `- c` em 72 registros. Gerar sempre um derivado limpo, sem alterar o
  original, e varrer o arquivo confirmando zero marcas.

---

## 15. Checklist de revisão

**Validade**
- [ ] Resolvido de forma independente, antes de olhar o gabarito
- [ ] Uma única alternativa defensável; as outras quatro foram atacadas
- [ ] Cálculos refeitos, unidades conferidas, resultado presente nas alternativas
- [ ] Dados, datas, autoria, nomenclatura e fonte verificados
- [ ] Conteúdo dentro da matriz da fase (`direto` / `parcial` declarado)
- [ ] Risco de recurso: força técnica baixa ou média

**Construção**
- [ ] Transição descreve o estímulo sem entregar a conclusão que o item cobra
- [ ] Contexto/imagem participa da resolução (teste da remoção aplicado)
- [ ] Cada distrator = um erro real, específico e distinto
- [ ] Nenhum distrator com absoluto gratuito ou vários erros somados
- [ ] Correta não é a mais longa, a mais moderada nem a mais qualificada
- [ ] Num par sobre o mesmo texto, os dois itens testam operações diferentes
- [ ] Dificuldade alinhada ao que a coordenação pediu (± 1 ponto)

**Forma**
- [ ] Cinco alternativas A–E, paralelas, extensão compatível com a área
- [ ] `CORRETA`/`CORRETO`/`CORRETAMENTE` em caixa alta; nunca `INCORRETA`
- [ ] "alternativa", não "opção"
- [ ] Enunciado incompleto → alternativas em minúscula, sem dois-pontos no comando
- [ ] Referência ABNT completa; internet com `Disponível em:` + `Acesso em: DD mmm. AAAA`
- [ ] `Adaptado.` / `Adaptada.` concordando com o estímulo
- [ ] Supressões com [...]
- [ ] Textos numerados (Texto 1, Texto 2…) e imagens nomeadas
- [ ] Imagem legível, com fonte, escala e legenda que sobrevivem à diagramação
- [ ] Gabarito marcado; nenhuma marca de resposta na versão do estudante

**Linguagem e conjunto**
- [ ] Enunciado não é mais difícil que o estímulo
- [ ] Frase corrida e coesa, sem conectivo ornamental
- [ ] Comando não repete o molde dos itens vizinhos de outras disciplinas
- [ ] Regionalidade funcional, não decorativa
- [ ] Extensão proporcional; sem pico isolado no bloco
- [ ] Distribuição do gabarito conferida **depois** das correções
