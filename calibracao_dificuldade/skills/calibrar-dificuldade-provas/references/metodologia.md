# Metodologia

## Rubrica editorial

Pontuar cada dimensão com 0, 1 ou 2:

| Dimensão | 0 | 1 | 2 |
|---|---|---|---|
| Domínio de conteúdo | reconhecimento elementar | aplicação regular da fase | domínio fino, integração ou distinção exigente |
| Operação cognitiva | localizar, recordar ou substituir | inferir, aplicar, comparar ou interpretar | avaliar, modelar, integrar ou transferir |
| Etapas dependentes | uma etapa explícita | duas etapas ou escolha intermediária | três ou mais etapas realmente dependentes |
| Informação e representação | poucos dados em suporte direto | selecionar ou relacionar informações | coordenar suportes, condições ou representações |
| Discriminação dos distratores | eliminação imediata | erros comuns plausíveis | alternativas próximas que exigem precisão legítima |

Usar o nível menor quando houver dúvida e registrar a limitação. A soma é nota editorial, não parâmetro psicométrico.

## Validade e ruído

Marcar como `não classificável` qualquer item sem resposta única, com erro impeditivo ou sem informação suficiente. Registrar separadamente ambiguidade, erro, ilegibilidade, extensão vazia, pegadinha e conteúdo fora da matriz. Esses fatores nunca elevam a nota.

## Comparação

Pontuar primeiro sem consultar a dificuldade desejada. Aplicar a mesma rubrica ao espelho e a três a seis itens oficiais comparáveis por conteúdo, habilidade ou família funcional. Citar edição, dia, número, fonte e motivo da semelhança.

Diferença para o espelho:

- 0–1: alinhada;
- 2: atenção;
- 3 ou mais: desalinhada.

## Conversão em acerto

Usar curva monotônica decrescente por área. Antes de uma curva ENEM validada, usar o modelo heurístico apenas como `estimativa provisória`, com confiança normalmente baixa. Classificar pelo acerto previsto:

- `≥ 0,80`: muito fácil;
- `0,65–0,799...`: fácil;
- `0,40–0,649...`: média;
- `0,20–0,399...`: difícil;
- `< 0,20`: muito difícil.

## Restrição agregada SSA

Comparar a média prevista com o resultado geral ou por área, respeitando formato, fórmula, quantidade de itens, ausências e zeros da edição. Ajustar probabilidades por deslocamento no logito, que preserva a ordem dentro do grupo. O resultado agregado não identifica o item responsável.

Diferença pré-ajuste superior a 0,10 reduz automaticamente a confiança de todos os itens do grupo. Quando houver médias por área, elas prevalecem; usar a média geral como diagnóstico para não quebrar simultaneamente restrições incompatíveis.

## Selos

- `proxy SSA`: ponte ENEM, espelhos e rubrica, sem respostas locais suficientes.
- `calibração ENEM validada`: somente com uma edição inteira retida, MAE ≤ 0,15 e Spearman ≥ 0,50.
- `calibrado no Guia do PAS`: somente após mais de 200 respondentes, MAE ≤ 0,12 e desempenho superior aos baselines por área.

Manter previsões congeladas por aplicação para medir erro sem reescrever o histórico.
