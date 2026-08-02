# Auditoria de dificuldade — espelho SSA2 V2

Data da análise: 27 de julho de 2026  
Objeto: espelho oficial do SSA2 2026 usado no planejamento `SSA2V2`  
Escopo: avaliação de dificuldade; nenhum item foi elaborado ou reescrito.

## Veredito curto

O agente já está útil como **avaliador editorial de dificuldade**: ele separou itens diretos de itens multietapas, tratou itens anulados como não classificáveis e isolou ruídos do espelho sem transformá-los em dificuldade.

Ainda não é correto chamá-lo de **calibrado psicometricamente**. Sem percentuais reais de acerto ou outro critério externo independente, esta rodada mede coerência técnica do julgamento, não a exatidão da previsão de desempenho dos estudantes. Portanto, ele já pode orientar uma triagem e uma conversa com o elaborador, mas a ordem “faça um item de dificuldade exatamente igual” deve esperar a próxima calibração.

## Cobertura

- 90 posições oficiais.
- 96 avaliações, porque as posições 18 a 23 têm percursos separados de Inglês e Espanhol.
- 93 itens classificáveis.
- 3 itens não classificáveis: Q56, Q60 e Q79, todos oficialmente anulados.

## Escala utilizada

Cada item classificável recebeu 0, 1 ou 2 pontos em cinco dimensões:

1. domínio de conteúdo;
2. operação cognitiva;
3. etapas dependentes;
4. informação e representação;
5. discriminação dos distratores.

O total varia de 0 a 10. Para leitura editorial nesta auditoria:

| Total | Faixa editorial |
|---:|---|
| 0–2 | muito baixa |
| 3–4 | baixa |
| 5–6 | média |
| 7–8 | alta |
| 9–10 | muito alta |

Essas faixas não são percentuais previstos de acerto.

## Resultado geral

- Média: **5,87/10**.
- Mediana: **6/10**.
- Muito baixa: 6 itens.
- Baixa: 26 itens.
- Média: 19 itens.
- Alta: 25 itens.
- Muito alta: 17 itens.

O espelho é bastante heterogêneo: há uma base numerosa de itens de baixa demanda, mas também uma cauda forte de itens altos e muito altos. Isso é especialmente visível em Matemática, Física e Química.

## Médias por componente

| Componente | Itens classificáveis | Média |
|---|---:|---:|
| Física | 9 | 8,22 |
| Química | 6 | 7,83 |
| Matemática | 20 | 7,50 |
| Inglês | 6 | 6,00 |
| Geografia | 7 | 5,71 |
| Biologia | 7 | 5,29 |
| Espanhol | 6 | 5,00 |
| Português | 14 | 4,50 |
| História | 7 | 4,14 |
| Sociologia | 8 | 3,88 |
| Educação Física | 3 | 3,00 |

As médias servem para descrever este espelho, não para estabelecer que uma disciplina “é” mais difícil que outra. As amostras são pequenas e os construtos variam.

## Itens que mais testaram o avaliador

Receberam 10/10:

- Q64 — geometria de hexágonos inscritos e circunscritos;
- Q66 — área de sólido composto;
- Q73 — ciclo termodinâmico com trabalho, calor e rendimento;
- Q74 — associação simultânea de taxonomia, ciclo e profilaxia;
- Q87 — fibra óptica com ângulo crítico, caminho máximo e velocidade no meio;
- Q88 — energia livre de Gibbs para cinco candidatos e comparação com um limiar.

No extremo oposto, Q04 e Q21 do percurso de Espanhol receberam 1/10. Q09, Q28, Q41 e Q85 receberam 2/10.

Essa separação é coerente com o que aparece nos itens: os escores máximos exigem conhecimento específico, integração de representações e várias decisões dependentes; os mínimos são resolvidos por localização, reconhecimento ou uma inferência curta.

## Alertas de qualidade encontrados

- **Q13:** o planejamento e o nome do arquivo a rotulam como Geografia, mas o item real trata de jogos eletrônicos e pertence a Educação Física. A nota foi dada ao item real; o problema foi registrado como ruído de metadado.
- **Q40:** há risco de ambiguidade semântica entre a chave oficial e outra alternativa defensável. O item permaneceu classificável porque não foi oficialmente anulado, mas recebeu alerta de validade.
- **Q56, Q60 e Q79:** anulados oficialmente; por isso não receberam escore. A anulação não foi convertida em “item difícil”.

## O quão “afiado” ele parece nesta rodada

Pontos positivos observáveis:

- diferencia dificuldade de extensão textual;
- reconhece quando uma representação realmente adiciona operação cognitiva;
- aumenta a nota quando há etapas dependentes, não apenas por existir cálculo;
- avalia separadamente Inglês e Espanhol nas posições comuns;
- não inventa nota para item anulado;
- separa falha de metadado e risco de ambiguidade da dificuldade do item.

Limite da evidência:

- não há, nesta rodada, taxa observada de acerto por item;
- não houve comparação cega com notas de especialistas independentes;
- portanto, não é possível estimar erro, correlação ou concordância do agente.

O diagnóstico responsável é: **bom para classificação editorial provisória; ainda não validado para equivalência psicométrica**.

## Próxima calibração recomendada

Antes de enviar instruções rígidas ao elaborador, convém:

1. obter um critério externo para uma amostra — idealmente percentuais reais de acerto; na ausência deles, duas avaliações humanas independentes;
2. medir concordância por dimensão e viés por componente curricular;
3. ajustar os cortes ou pesos com base nos desvios observados;
4. transformar a nota-alvo em um perfil, por exemplo: “7/10, com duas etapas dependentes e distratores fortes”, em vez de pedir apenas “um item 7”.

O arquivo `avaliacao_itens.csv` contém a justificativa curta, as cinco dimensões e o total de cada item.
