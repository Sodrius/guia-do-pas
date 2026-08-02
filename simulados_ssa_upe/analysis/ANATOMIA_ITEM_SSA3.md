# Anatomia do item do SSA 3 — o que os espelhos 2025/2026 mostram

Escrito em 31/07/2026, a partir de **145 itens** com camada de texto e
recorte disponíveis: SSA3 2025 Dia 2 (50 itens), SSA3 2026 Dia 1 (45) e SSA3
2026 Dia 2 (50). **SSA3 2025 Dia 1 (45 itens: Linguagens, Língua Estrangeira,
Humanas) é lacuna** — o caderno é escaneado e a segmentação por âncoras ainda
não fechou (ver `ESTUDO_GERAL_SSA3_2017_2026.md`, seção Escopo). Serve de
referência para a coluna "Ideia do item"/"Leve sugestão pro item" na
planilha, no mesmo espírito de
`simulados/simulado_02_ssa1/planejamento/ANATOMIA_ITEM_SSA.md` (que cobre
SSA 1 e SSA 2, 2023–2026) — este documento é o par específico do SSA 3, sem
reaproveitar contagem daquele porque os comandos e gêneros são medidos aqui
de novo, sobre corpus próprio.

Toda contagem abaixo é **classificação automática por busca de padrão** no
texto extraído (não leitura humana item a item), com amostra de 145 dos 190
itens dos dois espelhos — números são indicativos de tendência, não
um censo fechado.

## Comando

Frequência de padrões de comando nos 145 itens medidos:

| Padrão | Ocorrências |
|---|---:|
| "Considerando..." / "Considere..." | 22 |
| "é CORRETO afirmar" | 13 |
| "Assinale a alternativa CORRETA" | 11 |
| "De acordo com..." | 10 |
| "Dados:" (bloco de dados antes do comando, típico de Matemática/Física) | 5 |
| "Observe a imagem/figura/gráfico/tabela/mapa" | 4 |
| "...pode-se afirmar que" | 3 |
| Numeração romana I/II/III (afirmativas compostas) | 1 |
| "Assinale a alternativa INCORRETA" | **0** |
| "é INCORRETO afirmar" | **0** |
| "EXCETO" | **0** |
| "É correto o que se afirma em" | **0** |

**Conclusão operacional**: nos 145 itens medidos, **nenhum comando negativo**
apareceu (nem "INCORRETA", nem "EXCETO", nem variação equivalente), e
**afirmativas compostas com numeração romana (I/II/III) são raríssimas** (1
ocorrência) — o mesmo padrão documentado para SSA 1/SSA 2 em
`ANATOMIA_ITEM_SSA.md`. O SSA 3 confirma a regra da família: **não escrever
item com comando negativo, e evitar o formato I/II/III ou V/F** salvo
exceção rara e deliberada.

## Estrutura das alternativas

Sobre os 142 itens em que a separação automática das 5 alternativas
funcionou (das 145 medidas):

| Estilo da 1ª alternativa | Ocorrências | Exemplo |
|---|---:|---|
| Minúscula, completamento de frase | 45 | "...autossômica, caracterizada pela ação dos genes dominantes ao" (Biologia, 2025 D2 Q69) |
| Numérica | 42 | "1:40" (Matemática, 2025 D2 Q46) |
| Maiúscula, frase completa/independente | 42 | "Os planetas que compõem o Sistema Solar realizam órbitas em..." (Física, 2025 D2 Q71) |
| Símbolo/fórmula/outro | 5 | "OH NH CH3 CH3 e CH3 H N CH3 CH3" (Química, 2025 D2 Q70) |

Os três estilos principais (minúscula/numérica/maiúscula) aparecem em
proporção quase igual (30–32% cada) — diferente do SSA 1/SSA 2, onde o
completamento minúsculo domina (36%) e a frase maiúscula vem em segundo
(43% — atenção, essa comparação usa a base de 636 itens do
`ANATOMIA_ITEM_SSA.md`, não a mesma amostra). No SSA 3, a fatia numérica é
proporcionalmente maior — reflexo direto do peso de Matemática/Física/Química
no espelho (Dia 2 = metade da prova).

**Média de palavras por alternativa**: mediana 7,8 palavras (n=138, itens com
separação válida) — a maioria das alternativas é curta (um número, uma
palavra-chave, uma frase de até uma linha). A cauda longa vem de itens de
Português/Linguagens com alternativas em frase completa e argumentativa
(ex.: item de interpretação com 5 alternativas-parágrafo).

## Textos-base compartilhados

Achado específico do SSA 3, não presente do mesmo jeito no SSA 1/SSA 2: pelo
menos um bloco de texto compartilhado **não tem número de questão próprio**
e fica "solto" entre dois itens numerados — no espelho 2026 Dia 1, o texto em
inglês que sustenta as questões 18–20 vem depois do item 17 e antes do "18.",
precedido só pela instrução "As questões de 18 a 23 avaliam o conhecimento de
língua estrangeira...". Qualquer script de recorte por âncora-a-âncora (like
`segmentar_ssa3.py`) tende a colar esse bloco no item anterior por engano —
vale conferir visualmente o recorte do item 17 de 2026
(`corpus/processed/ssa_upe/ssa3/processo_2026/itens/17_portugues_ssa3_2026.png`)
antes de aprová-lo. Ver `ESTUDO_GERAL_SSA3_2017_2026.md`, seções 3 e 5, para
o caso completo e a medição preliminar de blocos (D1) já fechada no plano.

## Estímulos

Frequência de gêneros de estímulo (busca textual por palavra-chave, 145
itens medidos — subestima gêneros só visuais que o texto não nomeia, como um
gráfico sem a palavra "gráfico" no enunciado):

| Gênero | Ocorrências |
|---|---:|
| Figura/imagem/fotografia (referência textual) | 31 |
| Gráfico | 4 |
| Charge/tirinha/cartum/quadrinho | 4 |
| Música/canção (letra citada) | 4 |
| Poema/poesia | 3 |
| Postagem/rede social (Instagram etc.) | 3 |
| Mapa | 2 |
| Carta/manifesto | 2 |
| Notícia/reportagem | 2 |
| Tabela | 1 |

**Leitura**: a alta contagem de "figura/imagem" (31 de 145, ~21%) é
compatível com o perfil de Matemática/Física/Química do Dia 2 (gráficos,
esquemas, estruturas moleculares) mais o uso de imagem em Linguagens/Humanas
(reprodução de postagem, charge). O gênero mais "de peso" achado por leitura
direta (não só busca de palavra-chave) foi o **texto duplo comparado**: o
item 17 de 2026 cruza um trecho de Ailton Krenak (*Futuro ancestral*) com um
trecho da letra "Um índio" de Caetano Veloso, pedindo que o candidato
relacione os dois — um estímulo de dois textos de naturezas diferentes
(ensaio + letra de música) sustentando o mesmo comando, gênero que a busca
por palavra-chave sozinha não capturaria.

## Tom por matéria

Leitura direta sobre os itens mais longos/textuais de cada matéria (amostra
qualitativa, não census):

- **Matemática**: problema contextualizado com dado numérico realista
  (maquete de projeto urbano em escala 1:2500, painel decorativo, distância
  real entre pontos) — o enunciado é curto (mediana 103 palavras totais, a
  mais enxuta das dez matérias) porque a "carga" está no cálculo, não no
  texto.
- **Química**: reação/estrutura nomeada com aplicação prática ou ambiental
  como pretexto (eletroquímica, orgânica) — mediana 159,5 palavras, a
  segunda mais alta do Dia 2, puxada por enunciados que descrevem um
  processo antes de perguntar.
- **Biologia/Física**: itens com textos-base mais longos que Química/
  Matemática (medianas 182,0 e 169,5) — genética, evolução, ecologia do
  lado de Biologia; ondulatória, elétrico-magnética, relatividade do lado
  de Física, frequentemente com um parágrafo de contextualização antes do
  "Dados:".
- **Português/Linguagens**: os itens mais longos do espelho (mediana 245,5
  entre os 16 itens válidos, sem contar o item 17 excluído por contaminação
  de fronteira) — usa a obra indicada como texto-base com frequência muito
  alta (7 das 10 obras citadas em 7 itens seguidos no espelho 2026, ver
  `ESTUDO_GERAL_SSA3_2017_2026.md` seção 9), cultura pernambucana como
  contexto (Recife citado três vezes na amostra) e estímulos de registro
  contemporâneo (postagem de Instagram de uma escritora "recifense").
- **Ciências Humanas** (Geografia/História/Sociologia/Filosofia, sem
  cabeçalho de disciplina no programa oficial): tom mais próximo do
  jornalístico/documental — cita Declaração Universal dos Direitos Humanos
  (ONU, 1948) logo no primeiro item do bloco 2026; usa Pernambuco/Nordeste
  como assunto direto (não só pano de fundo) com mais frequência que as
  outras áreas (Recife, Olinda, Zona da Mata, Agreste — ver seção 6 do
  estudo geral).

## Obras da lista por prova

Ver `ESTUDO_GERAL_SSA3_2017_2026.md`, seção 9, para a tabela completa. Em
resumo: SSA3/2026 usa **7 das 10 obras indicadas em 7 itens (Q3, Q7, Q8,
Q9, Q10, Q15, Q17)** — muito mais denso que o "1 a 4 obras por prova" que
`ANATOMIA_ITEM_SSA.md` documenta para SSA 1/SSA 2. Não há marca de obra em
nenhum item medido do Dia 2 (Matemática/Natureza), confirmando que a leitura
literária fica presa ao Dia 1.

## Pendências

- Comando, alternativas e estímulos de **SSA3 2025 Dia 1** (45 itens de
  Linguagens/LE/Humanas) ficam fora desta amostra — quando a segmentação
  fechar, os números de "Comando" e "Estrutura das alternativas" acima
  devem subir de n=145/142 para o universo completo de 190, e o peso de
  Português/Humanas nas contagens de gênero de estímulo tende a crescer.
- Este documento não fez leitura humana item a item — os achados
  qualitativos (tom por matéria, textos-base compartilhados) vieram de
  espiar os extremos e os casos que a medição automática sinalizou como
  fora do padrão, não de uma leitura completa dos 145 itens.
