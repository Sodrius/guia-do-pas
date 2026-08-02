# Construção de distratores

Documento de método. Responde a um problema recorrente: itens gerados por IA (ou por elaborador apressado) chegam com gabarito defensável e **distratores mortos** — alternativas que ninguém marcaria, que não competem com a correta e que transformam o item de cinco alternativas em item de duas.

Três bases: literatura de elaboração de itens; medição do corpus oficial SSA/UPE (1.877 itens de 56 cadernos, 2017–2026, pareados com o gabarito definitivo); leitura qualitativa de itens oficiais.

---

## 1. O que é um distrator bom

Definição operacional, na ordem em que importa:

1. **É a resposta que um candidato real daria** se tivesse feito um raciocínio específico, identificável e errado. Não é "uma alternativa falsa"; é **um erro com autor**.
2. **Compete pela mesma leitura do comando** que o gabarito. Quem marca o distrator acredita estar respondendo à mesma pergunta.
3. **É eliminável por conhecimento**, não por forma. O caminho para descartá-lo passa pelo conteúdo, nunca pelo comprimento, pelo tom ou por uma palavra denunciadora.
4. **Diagnostica.** Se o item for corrigido, saber quem marcou aquele distrator diz o que a turma não aprendeu. Distrator sem diagnóstico é enchimento.
5. **É indefensável como gabarito.** Plausível não é ambíguo. Se um professor consegue argumentar que o distrator também está certo, ele não é distrator — é risco de anulação.

O critério empírico da psicometria: distrator **funcional** é o marcado por mais de 5% dos respondentes; abaixo disso é **não funcional** e ocupa espaço à toa. A literatura mostra que a maioria dos itens de provas padronizadas tem só **um ou dois** distratores realmente funcionais, e que itens com mais distratores funcionais discriminam melhor (Haladyna & Downing, 1993; revisões em educação médica). O alvo prático não é "quatro distratores perfeitos" — é **pelo menos dois vivos e nenhum absurdo**.

---

## 2. Por que o distrator da IA sai morto

Padrões observados, com a causa por trás:

| Sintoma | O que a IA fez | Efeito na prova |
|---|---|---|
| Distrator obviamente falso ("a mitocôndria realiza fotossíntese") | Gerou negação do gabarito em vez de erro de aluno | Item vira de 2 alternativas |
| Distrator com "sempre", "nunca", "apenas", "totalmente" | Sinalizou falsidade por generalização | Elimina-se sem ler o conteúdo |
| Gabarito longo, completo e ressalvado; distratores curtos e secos | Escreveu a correta como explicação, as erradas como frases | Comprimento entrega a resposta |
| Distratores paralelos demais, quase idênticos entre si | Variou palavras, não raciocínios | Nenhum é atraente; todos morrem juntos |
| Numérica com valores redondos aleatórios | Não simulou os erros de cálculo possíveis | Nenhum valor corresponde a um erro real |
| Distrator que fala de outro assunto | Preencheu quantidade | Descarte imediato |
| Distrator verdadeiro mas fora do comando **sem controle** | Acaso, não projeto | Vira recurso |

A causa comum: **a IA escreve a alternativa correta primeiro e depois estraga cópias dela.** A ordem correta é a inversa (seção 5).

Pesquisa recente sobre geração automática de distratores confirma o diagnóstico: modelos tendem a produzir opções "obviamente incorretas ou sem a sutileza do equívoco que de fato confunde", e as abordagens que funcionam trocam o objetivo de "parecer com distrator humano" pelo de **prever qual opção o aluno escolheria** (Ko et al., *Generating Plausible Distractors via Student Choice Prediction*, ACL 2025).

---

## 3. O que a literatura estabelece

**Haladyna, Downing & Rodriguez (2002)** — taxonomia de 31 regras validada em 27 manuais e 27 estudos. As que governam alternativas:

- 18. Escreva quantas alternativas eficazes conseguir — **a pesquisa sugere que três bastam**; a terceira distratora plausível quase nunca compensa o esforço.
- 21. Ordene as alternativas de forma lógica ou numérica.
- 22. Alternativas independentes, sem sobreposição.
- 23. Alternativas **homogêneas** em conteúdo e estrutura gramatical.
- 24. **Comprimento aproximadamente igual** (85% dos manuais; nenhum contra).
- 25/26. "Nenhuma das anteriores" com muito cuidado; **evitar "todas as anteriores"**.
- 28. Evitar pistas: determinantes específicos (*sempre, nunca, completamente, absolutamente*), eco de palavras do enunciado, inconsistência gramatical, correta conspícua, pares/trios que se denunciam, **opções absurdas**.
- 29. **Todos os distratores plausíveis** (96% de endosso — junto com "evitar pistas", a regra mais consensual da área).
- 30. **Use os erros típicos dos alunos para escrever os distratores.**
- 7. Evitar item-pegadinha. Na única pesquisa dedicada ao tema (Roberts, 1993), o que caracteriza "pegadinha" para alunos e professores é: intenção de enganar, conteúdo trivial, discriminação fina demais entre alternativas, enunciado com enfeite, múltiplas corretas e ambiguidade alta.

**Guia de Elaboração e Revisão de Itens do Inep (2010)**, que é a doutrina da qual o ENEM e boa parte das bancas brasileiras derivam:

> "essas respostas devem ser plausíveis, isto é, devem parecer corretas para aqueles participantes do teste que não desenvolveram a habilidade em questão. Isso significa que o distrator plausível deve **retratar hipóteses de raciocínio utilizadas na busca da solução** da situação-problema apresentada. […] A utilização de **erros comuns observados em situação de ensino-aprendizagem** costuma aumentar a plausibilidade dos distratores. Por outro lado, aqueles que retratam **erros grosseiros ou alternativas absurdas** […] tendem a induzir a identificação da alternativa correta."

E duas exigências operacionais do mesmo guia, que valem como regra interna:

- o gabarito **não deve ser mais atrativo** que os distratores;
- cada alternativa tem **justificativa escrita separadamente** — é a justificativa que permite auditar a plausibilidade. *Distrator sem justificativa escrita é distrator não verificado.*

A linha entre plausível e pegadinha, no vocabulário do Inep: **plausível é a resposta que o aluno daria; pegadinha é a resposta que o elaborador armou para que ele desse.** A diferença está em quem originou o erro.

---

## 4. O que a UPE realmente faz (medição do corpus)

Base: 1.877 itens de 56 cadernos SSA1/SSA2/SSA3, 2017–2026, alternativas extraídas do caderno e pareadas com o gabarito definitivo.

### 4.1 Comprimento não entrega nada

| Recorte | Correta é a mais longa | Razão mediana correta/distratores |
|---|---|---|
| Todos os itens (n=1877) | 33% (empates inflam; acaso = 20%) | **1,000** |
| Alternativas médias, 80–160 car. (n=423) | 25% | 1,006 |
| Alternativas longas, ≥160 car. (n=282) | **21%** | 0,982 |

A razão mediana entre o comprimento do gabarito e a média dos distratores é **1,000 em todas as faixas**. Nos itens de alternativas longas — justamente onde a IA mais infla o gabarito — a correta é a mais longa em 21%, ou seja, **exatamente o acaso**.

Ao mesmo tempo, as alternativas **não são do mesmo tamanho**: a amplitude relativa mediana dentro de um item é **0,35–0,41**, isto é, a maior alternativa costuma ter ~37% mais texto que a menor. A banca varia o comprimento — só não o correlaciona com o gabarito.

> Regra: variação de extensão entre alternativas é normal e desejável; **o gabarito não pode ser sistematicamente o mais longo**. Se, no caderno inteiro, a correta for a maior em muito mais que 1 a cada 5 itens, o simulado tem vazamento de forma.

### 4.2 Palavra absolutista não é a marca do distrator

Contagem de marcadores por alternativa, gabaritos (n=1.877) vs. distratores (n=7.508):

| Marcador | Gabarito | Distrator | Razão |
|---|---|---|---|
| Absolutos (*sempre, nunca, todos, apenas, somente, totalmente, qualquer…*) | 0,054 | 0,066 | **1,23×** |
| Negação (*não, nem*) | 0,061 | 0,055 | 0,90× |
| Modalizadores (*pode, geralmente, tende, costuma…*) | 0,023 | 0,024 | 1,01× |

Ou seja: na UPE, **a heurística "elimine a que tem 'sempre'" quase não funciona**, e negar mais não é sinal de erro. O item da IA, em que os distratores concentram absolutos e o gabarito concentra modalizadores, é reconhecível de longe — e não parece SSA.

Existem exceções deliberadas na prova oficial (SSA1 2026, Dia 2, Q41 e Q45 usam "sempre aceitos como definitivos", "eliminam todo o ruído", "não causam impactos"), mas são **minoria e concentradas em itens conceituais de fechamento**. Usar esse recurso em mais que um punhado de itens por caderno é copiar um defeito da banca, não a sua voz (ver `../../simulados_ssa_upe/skills/revisar-questoes-ssa/references/calibracao_e_anticliche.md`).

### 4.3 A letra do gabarito é uniforme

a=19,6% · b=19,3% · c=20,5% · d=21,2% · e=19,4%. Nenhuma letra é preferida. No simulado, conferir isso no caderno fechado é trivial e evita um viés que corrige nota.

---

## 5. As arquiteturas de distrator que a UPE usa

Cada uma vem com exemplo verificado do corpus. **Este é o repertório a copiar.** Todos os exemplos são de SSA1 2026 (gabarito definitivo conferido).

### A. Fatorial: cruzar duas decisões

Duas variáveis binárias no item; as cinco alternativas percorrem as combinações. O candidato precisa acertar as duas para acertar o item, e cada erro tem um endereço.

> **Dia 2, Q28** (gabarito **C**). Vidro do carro embaça por dentro. Variável 1: dentro está *mais frio* ou *mais quente*? Variável 2: ligar o ar *quente* (evaporar) ou *frio* (equilibrar)? As alternativas cobrem frio+quente (a), quente+quente (b), **quente+frio+equilibrar (c)**, frio+frio (d), quente+frio com justificativa errada de energia cinética (e).

Repare em (e): mesmo par correto de decisões, **justificativa fisicamente errada**. É o distrator mais forte do item — pega quem chegou à conduta certa pelo motivo errado.

### B. Troca de rótulo entre conceitos vizinhos

O distrator descreve corretamente **outra** entidade do mesmo campo semântico. Exige que o candidato distinga termos que os livros apresentam juntos.

> **Dia 2, Q24** (gabarito **D**). Esclerose múltipla: (a) atribui a bainha de mielina do SNP aos **oligodendrócitos** (é célula de Schwann); (b) chama neurônio **aferente** de condutor do SNC para o efetuador (é o eferente); (c) faz partirem **gânglios** do SNC; (e) chama B12 de **tiamina**.

Quatro distratores, quatro trocas nominais distintas, todas de pares que o aluno de 1º ano realmente confunde. Nenhum absurdo, nenhum fora de assunto.

### C. Verdade parcial com um erro cirúrgico

A alternativa é majoritariamente verdadeira e o erro está em um segmento. Modelo dominante nas Ciências da Natureza da UPE, com alternativas de 2 a 4 linhas.

> **Dia 2, Q30** (gabarito **C**). Alimentos da Magali: (a) acerta que pão e macaxeira têm amido, erra em "monossacarídeo" e em atribuir ao amido a parede celular e o exoesqueleto; (b) acerta vitamina C e colágeno, erra ao chamar maçã e melancia de **cítricas**; (d) acerta a relação com tubo neural, erra "B9 (tiamina)" e "fase de mórula"; (e) acerta o armazenamento em adipócitos e a aterosclerose, erra ao chamar saturados de **essenciais**.

Cuidado de execução: o erro precisa ser **um só e localizável**, para que a justificativa seja escrevível numa frase. Alternativa com dois ou três erros embaralhados é fácil de rejeitar e impossível de diagnosticar.

### D. Erro de procedimento em item numérico

Cada valor é o resultado de um caminho de cálculo específico. Nunca números redondos escolhidos ao acaso.

> **Dia 2, Q13** (gabarito **D**, desvio padrão de duas máquinas). As opções combinam os valores certos (3,4 e 11,4) com valores obtidos por caminhos errados (5,4 — provavelmente amplitude/variância mal fechada; 2,3) e com a inversão de qual máquina é mais consistente, além de uma alternativa que troca o critério ("mesma consistência, pois a média é idêntica" — o erro conceitual de olhar tendência central em vez de dispersão).

Protocolo para numéricas: antes de escrever as opções, **resolver o item errado de propósito**, quatro vezes, por quatro erros diferentes e nomeáveis — sinal trocado, esquecer de converter unidade, usar raio no lugar do diâmetro, aplicar a fórmula do caso anterior, parar um passo antes do fim, arredondar cedo. Os valores que saírem são os distratores. O que sobrar sem erro correspondente deve ser descartado, não inventado.

### E. Verdadeiro sobre o estímulo, mas fora do comando

A alternativa faz afirmação correta sobre o texto/imagem — só não responde ao que foi perguntado. É a arquitetura mais característica de Linguagens e Humanas na UPE, e a que mais distingue item maduro de item de IA.

> **Dia 1, Q13** (gabarito **E**). Poema de Ascenso Ferreira; o comando pede onde está o **tom humorístico**. As alternativas (a) personagens típicos, (b) nações de maracatu, (c) blocos tradicionais, (d) musicalidade que imita o frevo são todas **verdadeiras sobre o poema** — nenhuma é humor. Só (e), "Danou-se […] Eu quero virá arcanfô!", responde ao atributo pedido.

> **Dia 1, Q12** (gabarito **A**). Casa no Campo × soneto árcade, comando sobre discursos invisibilizados/aspectos éticos. A opção (e) — "contrapõem sinceridade do campo à corrupção da cidade" — é a leitura escolar padrão, verdadeira para os dois textos, e é o distrator mais atraente da prova. Perde porque o comando pergunta pelo que os textos **apagam**, e a resposta é a idealização que esquece as dificuldades reais do campo (a).

Condição de segurança para usar esta arquitetura: o comando tem de ser **cirúrgico**. "Assinale o tom humorístico", "o que os textos têm em comum quanto aos discursos invisibilizados". Se o comando for genérico ("com base no texto, é correto afirmar"), o distrator verdadeiro deixa de ser distrator e vira recurso deferido.

### F. Escala/ordem: certo em espécie, errado em grau

Mesma direção do gabarito, magnitude ou alcance errado. Serve para separar quem entendeu o mecanismo de quem entendeu o sentido.

> **Dia 2, Q29** (gabarito **B**): dobrar a velocidade de lançamento quadruplica o alcance — aumento de 200%. As opções 400% (leu o fator como acréscimo), 100% (proporcional à velocidade), 50%, 25% percorrem a escala. Quem sabe que "aumenta" acerta zero pontos a mais; é preciso saber quanto.

### G. Inversão de causalidade ou de sentido

Mesmos elementos, seta trocada.

> **Dia 2, Q35** (gabarito **D**): a força corretiva é **antiparalela** à deriva; os distratores oferecem "paralela à deriva" (e), "na direção da velocidade orbital, mesmo sentido" (a), "45 graus" (c). O erro de sentido é o erro real do aluno em dinâmica.

### H. Encaixe de um conteúdo em outra disciplina

O distrator é correto no campo vizinho e falso no campo cobrado — típico dos itens que cruzam áreas.

> **Dia 2, Q26** (gabarito **A**): charge sobre células do sangue. (d) descreve o macrófago como **granulócito** vindo de célula mesenquimatosa; (e) faz hemácia derivar de **megacariócito** (é a plaqueta); (c) atribui ao CD4 a função e a histamina de outra linhagem.

---

## 6. Método de construção

A inversão que resolve o problema, e que já está registrada em `calibracao_e_anticliche.md`: **construir os distratores antes de ornamentar o enunciado.**

1. **Declarar a habilidade e a operação.** O que exatamente o aluno tem de fazer. Uma operação, não três.
2. **Listar de 4 a 6 erros reais** que um aluno daquela série comete nessa operação. Fontes, em ordem de valor:
   - correções de simulados e provas anteriores (erro observado > erro imaginado);
   - o que o professor da matéria ouve na aula — vale perguntar, não custa nada;
   - confusões terminológicas que o próprio livro/edital induz por apresentar termos em par;
   - passos do procedimento onde a conta pode quebrar (unidade, sinal, ordem, arredondamento);
   - leituras textuais concorrentes que o estímulo permite.
3. **Escrever a justificativa de cada erro antes da alternativa.** Uma frase: "quem marca isto trocou X por Y" / "quem marca isto parou no passo 2". Erro que não gera essa frase não vira alternativa.
4. **Redigir o gabarito no mesmo registro e extensão** dos distratores. Se ficou mais longo, mais completo, mais ressalvado ou mais "explicativo", reescrever — cortar do gabarito, não inflar os distratores.
5. **Escolher a arquitetura** (seção 5) e verificar que ela combina com o comando. Arquitetura E exige comando cirúrgico; arquitetura A exige que as duas decisões sejam realmente independentes.
6. **Ordenar** por lógica ou por valor numérico e distribuir a letra do gabarito no caderno.
7. **Só então** escrever o estímulo e o textinho de transição no estilo da banca.

### Quantos distratores vivos

Meta realista, apoiada na literatura e no que a própria UPE entrega: **dois distratores fortes, um médio, um fraco**. Tentar quatro fortes produz ou ambiguidade (risco de recurso) ou preenchimento artificial. O distrator fraco é legítimo — ele não pode ser *absurdo*, só menos atraente.

---

## 7. Teste de mesa

Aplicar item a item, antes de aceitar a entrega. Cada "não" é correção pedida ao elaborador.

**Vida**
- Cada distrator tem uma frase de justificativa do tipo "quem marca isto pensou que…"?
- Consigo nomear pelo menos **dois** distratores que um aluno mediano marcaria de verdade?
- Algum distrator é falso por absurdo, por assunto trocado ou por negar o óbvio? (retirar)

**Ausência de pista**
- O gabarito é o mais longo? É o único com ressalva, com modalizador, com mais detalhe técnico?
- Os absolutos estão concentrados nos distratores? Os modalizadores, no gabarito?
- Alguma alternativa repete palavra do enunciado que as outras não repetem?
- A concordância gramatical fecha igual em todas as cinco?
- Duas alternativas são o inverso exata uma da outra, denunciando que a resposta está entre elas?

**Segurança**
- Cada distrator é **inequivocamente** errado, com justificativa escrita? Um professor da área defenderia algum deles?
- O comando é cirúrgico o bastante para excluir os distratores verdadeiros-mas-fora-de-escopo?
- Há dois distratores que são a mesma ideia com outras palavras? (fundir e substituir um)

**Fidelidade**
- A arquitetura usada aparece na banca-alvo, ou foi importada de outra prova?
- A extensão média e a amplitude entre alternativas batem com o item-espelho?

**Caderno fechado**
- A letra do gabarito está distribuída perto de 20% por letra?
- A correta é a mais longa em muito mais que ~1/5 dos itens?

---

## 8. Instrução para uso de IA na elaboração

Se a IA vai escrever ou reescrever alternativas, a instrução tem de inverter o processo dela. Núcleo do que precisa constar no pedido:

> Não escreva a alternativa correta primeiro. Comece listando de 4 a 6 **erros específicos** que um aluno de [série] comete ao [operação]; para cada erro, escreva a frase "quem comete este erro conclui que…". Só então converta cada erro em alternativa. A alternativa correta deve ter **o mesmo comprimento e o mesmo registro** dos distratores — não a torne mais completa nem mais ressalvada. Não use "sempre", "nunca", "apenas", "somente", "totalmente" para marcar as erradas. Nenhum distrator pode ser falso por absurdo, por tratar de outro assunto ou por negar diretamente o gabarito. Entregue, ao final, a justificativa de uma frase para cada uma das cinco alternativas.

E na revisão: pedir à IA **a justificativa de cada distrator** é o teste mais rápido. Distrator morto não gera justificativa — gera paráfrase de "está errado porque não é isso".

---

## Fontes

- HALADYNA, T. M.; DOWNING, S. M.; RODRIGUEZ, M. C. A Review of Multiple-Choice Item-Writing Guidelines for Classroom Assessment. *Applied Measurement in Education*, 15(3), 309–334, 2002.
- HALADYNA, T. M.; DOWNING, S. M. How many options is enough for a multiple-choice item? *Educational and Psychological Measurement*, 53, 999–1010, 1993.
- ROBERTS, D. M. An empirical study on the nature of trick test questions. *Journal of Educational Measurement*, 30, 331–344, 1993.
- INEP/MEC. *Guia de Elaboração e Revisão de Itens*, v. 1. Brasília, 2010 (seções 2.3.2 e 2.3.3).
- KO, Y. et al. Generating Plausible Distractors for Multiple-Choice Questions via Student Choice Prediction. ACL 2025. arXiv:2501.13125.
- Literatura de *distractor efficiency* em educação médica (critério dos 5%; 2–3 distratores funcionais como faixa ótima), p. ex. *BMC Medical Education*, 2024, doi 10.1186/s12909-024-05433-y.
- Corpus oficial SSA/UPE: `../../simulados_ssa_upe/corpus/provas_oficiais/` (1.877 itens pareados com gabarito definitivo, 2017–2026).

Documentos relacionados: `CHECKLIST_DE_REVISAO.md`, `METODO_ESPELHO.md`, `../../simulados_ssa_upe/docs/BANCO_DE_ERROS_RECORRENTES.md`, `../../simulados_ssa_upe/skills/revisar-questoes-ssa/references/calibracao_e_anticliche.md`.
