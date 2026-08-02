---
name: calibrar-dificuldade-provas
description: Calibrar a dificuldade legítima de um item, lote ou prova completa em PDF, DOCX, imagem, texto ou JSON, com foco inicial no SSA 1. Usar para decompor dificuldade em cinco dimensões, separar ruído e invalidade, comparar com itens-espelho oficiais, estimar percentual de acerto e intervalo, produzir perfil por área, dia e posição, ou avaliar previsões contra respostas anônimas. Tratar percentuais sem aplicação local como estimativa provisória e nunca como dificuldade psicométrica observada.
---

# Calibrar dificuldade de provas

## Princípios

- Resolver e validar o item antes de pontuar dificuldade.
- Pontuar sem conhecer o alvo desejado; comparar depois com três a seis itens oficiais realmente semelhantes.
- Separar dificuldade legítima de ambiguidade, erro, ilegibilidade, extensão vazia e pegadinha. Marcar item inválido como `não classificável`.
- Não tratar ENEM como equivalente ao SSA 1. Usar ENEM como ponte monotônica e resultados SSA como restrição agregada.
- Informar `estimativa provisória` até existirem respostas observadas do público pertinente.
- Manter o selo `proxy SSA` até o modelo cumprir outro critério registrado.

## Preparar a entrada

1. Declarar `item isolado`, `lote` ou `prova completa`.
2. Identificar ID, posição, fase, área, dia, gabarito e edição-espelho.
3. Extrair o conteúdo real de PDF, DOCX ou imagem; não inferir o item pelo nome do arquivo.
4. Resolver independentemente e testar unicidade da resposta.
5. Ler `references/metodologia.md` antes de pontuar.
6. Para importar dados ou publicar métricas, ler também `references/governanca_dados.md`.

## Pontuar e comparar

1. Atribuir de 0 a 2 a cada dimensão: domínio de conteúdo, operação cognitiva, etapas dependentes, informação e representação, e discriminação dos distratores.
2. Registrar evidência verificável para cada ponto e cada ruído. Não contar o mesmo obstáculo duas vezes.
3. Pontuar o espelho e três a seis comparadores com a mesma rubrica.
4. Montar JSON conforme `references/contrato_saida.md`.
5. Executar `scripts/calibrar.py item --entrada <json> --saida <json>` ou `scripts/calibrar.py prova ...`.
6. Conferir se nota, comparadores, diferença do espelho, faixa, intervalo, confiança e versões aparecem na saída.

## Tratar prova completa

- Cobrir todas as posições válidas e reconciliar o total.
- Manter Inglês e Espanhol como percursos separados quando aplicável.
- Mostrar média, mediana, distribuição, perfil por área, dia e posição, picos e sequências.
- Aplicar resultado agregado SSA somente como deslocamento monotônico do grupo; nunca atribuir a um item a responsabilidade pela média.
- Reduzir a confiança se a diferença pré-ajuste entre média prevista e observada ultrapassar dez pontos percentuais.

## Emitir o resultado

Para cada item, entregar:

- ID e localização;
- validade;
- cinco dimensões e total editorial de 0 a 10;
- dificuldade legítima e ruídos;
- acerto previsto com intervalo e o rótulo `estimativa provisória` quando cabível;
- faixa, confiança e selo;
- comparadores oficiais, diferença para o espelho e justificativa;
- versão do modelo e das fontes.

Usar as faixas por acerto previsto: `≥80%` muito fácil, `65–79%` fácil, `40–64%` média, `20–39%` difícil e `<20%` muito difícil. Não substituir essas faixas sem versão nova e evidência local suficiente.

## Limites

- Não inventar taxa de acerto, parâmetro TRI, comparador ou resultado SSA.
- Não promover `calibração ENEM validada` se o conjunto retido não atingir MAE ≤ 0,15 e Spearman ≥ 0,50.
- Não promover `calibrado no Guia do PAS` antes de mais de 200 respondentes, MAE ≤ 0,12 e superação dos baselines por área.
- Preservar previsões anteriores à aplicação; gerar nova versão em vez de reescrever o histórico.
- Não conservar nome, e-mail, CPF ou outro identificador nas respostas e nos listões.
