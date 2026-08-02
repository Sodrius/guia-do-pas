# Planejamento de simulados baseado em dados

## Finalidade

Transformar a planilha de controle em um instrumento de decisão editorial. O sistema deve mostrar:

- tudo o que pode ser cobrado segundo a matriz oficial vigente;
- o que já apareceu nas provas anteriores;
- diferenças entre o regime disciplinar de 2017–2022 e o regime por áreas de 2023 em diante;
- o que já foi escolhido no simulado atual;
- lacunas, repetições e oportunidades criativas;
- a origem e a data de cada dado.

Frequência histórica é evidência de comportamento da prova, não previsão nem obrigação de repetir conteúdo.

## Implementação vigente — auditoria de 22/07/2026

A aba visível começa na tabela de decisão, na linha 4. O único gráfico mantido é `Planejado no SIM1 × média recente`; os demais modelos deste documento são possibilidades futuras, não componentes obrigatórios.

O cruzamento do Raio X com a matriz usa três estados:

- **direto:** o rótulo histórico corresponde ao objeto de conhecimento atual; entra nas frequências por capítulo;
- **parcial:** há relação plausível, mas o rótulo é amplo, mistura capítulos ou não demonstra o recorte exigido; aparece em `Rótulos parciais`, sem inflar a frequência direta;
- **fora da matriz atual:** o conteúdo existiu em provas anteriores, mas não foi localizado no texto da matriz consultada; não é atribuído artificialmente a outro capítulo.

Resultado auditado: 952 registros válidos do SSA 1, sendo 780 diretos, 72 parciais e 100 fora da matriz atual. As 38 linhas da prova de 2015 registradas como 2025 continuam excluídas. As associações parciais podem aparecer em mais de um capítulo e, por isso, não devem ser somadas como quantidade de itens.

No esqueleto do SIM1, 76 das 90 posições possuem correspondência direta, 11 são parciais e 3 estão fora da matriz consultada. Inglês e Espanhol são versões alternativas das mesmas quatro posições; aparecem nas duas linhas da tabela, mas contam uma única vez no total de posições.

## Fontes e camadas

1. **Matriz oficial:** define o universo elegível. Preservar texto oficial, fase, área, componente, tópico, subitem, página, vigência e URL.
2. **Raio X histórico:** registra ocorrências anteriores. Preservar prova, processo, ano, posição, matéria, frente e conteúdo original.
3. **Dicionário de normalização:** relaciona cada rótulo histórico a um ID estável da matriz. Nunca fazer o cruzamento definitivo apenas pelo texto exibido.
4. **Planejamento do simulado:** registra conteúdo escolhido, item, espelho e estado da produção.
5. **Camada editorial:** guarda prioridade, comentários, ideias candidatas e decisão humana. Atualizações automáticas não podem sobrescrevê-la.

## Aba visível: PLANEJAMENTO

Inserir a aba depois de `ITENS`. Manter bases auxiliares ocultas ou protegidas.

### Faixa superior — controles

- fase (`SSA 1`, `SSA 2`, `SSA 3`);
- simulado analisado;
- janela histórica (`2017–2026`, `2023–2026` ou intervalo);
- área e componente;
- regime histórico;
- incluir ou ocultar conteúdos fora da matriz vigente;
- data, revisão e situação da última sincronização.

Usar o período 2023–2026 como comparação visual padrão para simulados do regime atual. Mostrar 2017–2022 separadamente.

### Indicadores

1. posições planejadas e total esperado;
2. conteúdos oficiais elegíveis;
3. conteúdos distintos já selecionados;
4. conteúdos da matriz ainda não representados;
5. conteúdos selecionados mais de uma vez;
6. seleções sem correspondência validada na matriz;
7. conteúdos oficiais sem ocorrência no Raio X;
8. itens sem conteúdo definido.

Não chamar a razão entre conteúdos distintos e universo oficial de “percentual da matéria dada na prova”. Uma prova não consegue cobrir todos os subitens do programa. Usar “diversidade coberta no planejamento”.

## Gráficos decisórios possíveis

Na implementação enxuta atual, manter somente o gráfico 5. Ativar os demais apenas quando responderem a uma decisão concreta do coordenador.

### 1. Distribuição do simulado por área e componente

**Tipo:** barras empilhadas ou agrupadas.

**Séries:** quantidade escolhida no simulado, quantidade do espelho e média do regime 2023–2026.

**Decisão respondida:** a distribuição atual se aproxima do regime e do espelho sem copiá-los mecanicamente?

### 2. Recorrência por conteúdo

**Tipo:** barras horizontais ordenadas.

**Séries:** ocorrências em 2017–2022 e ocorrências em 2023–2026, com cores diferentes.

**Controles:** área, componente, somente selecionados, somente não selecionados e quantidade exibida.

**Decisão respondida:** quais conteúdos são recorrentes, quais pertencem mais ao regime antigo e quais ganharam força no regime atual?

Não somar os dois regimes numa única barra como visual principal.

### 3. Matriz de oportunidade

**Tipo:** dispersão ou bolhas.

- eixo X: recorrência normalizada em 2023–2026;
- eixo Y: número de processos desde a última ocorrência;
- tamanho: quantidade de subitens oficiais associados;
- cor: não selecionado, selecionado uma vez ou repetido.

**Leitura dos quadrantes:**

- recorrente e ausente do simulado: possível lacuna;
- pouco recorrente e válido na matriz: oportunidade de frescor;
- recorrente e já selecionado: cobertura previsível;
- repetido no simulado: risco de saturação.

Conteúdo nunca cobrado recebe recorrência zero e marca específica; não deve ser tratado como “improvável”.

### 4. O que pode cair e ainda não apareceu

**Tipo:** barras por área/componente.

**Métrica:** quantidade de subitens válidos na matriz sem correspondência histórica no Raio X.

**Decisão respondida:** onde existe espaço autoral sustentado pelo programa, mas pouco explorado pela prova?

### 5. Planejado versus histórico recente

**Tipo:** barras agrupadas em percentual.

**Séries:** participação dos componentes no simulado atual e participação nas posições lógicas de 2023–2026.

**Decisão respondida:** em quais componentes o planejamento está super ou sub-representado?

Consolidar Inglês/Espanhol como variantes da mesma posição antes de calcular o denominador.

### 6. Mapa de calor por processo

**Tipo:** tabela com formatação condicional, não gráfico embutido.

- linhas: conteúdos normalizados;
- colunas: processos 2017–2026;
- valor: número de ocorrências;
- marcadores laterais: conteúdo selecionado, item e última ocorrência.

**Decisão respondida:** a recorrência é persistente, concentrada num período ou apenas ocasional?

### 7. Diversidade do desenho da prova

Ativar quando as ideias forem selecionadas.

**Gráficos:** distribuição de tipo de estímulo e operação cognitiva.

**Categorias mínimas de estímulo:** texto, documento, obra, fotografia, mapa, tabela, gráfico, experimento, esquema, situação-problema e item sem estímulo externo.

**Categorias mínimas de operação:** localizar, inferir, comparar, modelar, calcular, avaliar evidência, relacionar representações e argumentar.

**Decisão respondida:** a prova tem variedade real ou repete a mesma fórmula contextualizada?

## Tabela de decisão

Começar na linha 4, antes de gráficos e tabelas auxiliares. Usar uma linha por capítulo/eixo da matriz e sinalizar quando o histórico não permite descer com segurança ao subitem atômico.

| Bloco | Campo | Origem |
|---|---|---|
| Identificação | ID do conteúdo, fase, área, componente | automática |
| Matriz | tópico, subitem oficial, página, vigência, URL | automática |
| Histórico | 2017–2022, 2023–2026, anos, última ocorrência | automática |
| Simulado | quantidade escolhida, IDs dos itens, estado | automática |
| Diagnóstico | recorrência, lacuna, repetição, fora da matriz | automática |
| Editorial | alvo desejado, prioridade, selecionar, item de destino, observações | manual |
| Ideação | número de ideias candidatas e link/filtro para o banco de ideias | mista |

Usar cores distintas para dado oficial, cálculo, classificação automática e decisão humana.

## Métricas

### Recorrência recente

Calcular sobre posições lógicas, não sobre linhas brutas. As variantes Inglês e Espanhol ocupam as mesmas posições.

### Tendência

Mostrar separadamente:

- total 2017–2022;
- total 2023–2026;
- processos em que apareceu;
- última ocorrência;
- sequência de anos.

### Cobertura do simulado

Usar ID normalizado na aba `ITENS`. Texto livre continua visível, mas não deve ser a chave de fórmulas.

### Prioridade

Não esconder decisões num único escore. Exibir pelo menos três sinais:

- validade na matriz atual;
- recorrência no regime atual;
- necessidade de cobertura no simulado.

Uma sugestão automática pode combinar esses sinais, mas deve continuar identificada como recomendação, não regra.

## Qualidade e normalização do Raio X

Antes de produzir gráficos:

1. consolidar variantes de língua estrangeira;
2. separar os regimes 2017–2022 e 2023 em diante;
3. revisar provas ou anos evidentemente inconsistentes;
4. mapear `Gramática` e `Literatura` para o componente operacional adequado;
5. preservar o rótulo original ao lado do conteúdo normalizado;
6. marcar confiança do mapeamento;
7. não transformar ausência de classificação em ausência de cobrança.

No retrato lido em 22/07/2026, o Raio X contém 38 linhas da prova denominada `SSA 1 2015 1° Dia` registradas no ano 2025. Excluí-las das estatísticas recentes até validação. A baixa contagem de Educação Física também exige conferência antes de uso proporcional.

## Atualização e reuso

Preferir um processo de sincronização controlado a fórmulas `IMPORTRANGE` espalhadas.

1. copiar fontes para abas auxiliares como valores;
2. registrar arquivo, aba, revisão/data e horário da atualização;
3. recalcular tabelas derivadas;
4. preservar colunas manuais;
5. produzir relatório do que mudou;
6. validar contagens antes de publicar;
7. manter script auditável para recriar abas, fórmulas, validações, gráficos e formatação.

O fluxo deve aceitar fase, processo-espelho e identificador do simulado como parâmetros para ser reutilizado em ciclos futuros.

## Banco de ideias

Não preencher a coluna final com uma única sugestão automática. Para cada item ainda aberto:

1. gerar três ou mais ideias candidatas;
2. variar estímulo, mecanismo, fonte e operação cognitiva;
3. registrar o clichê evitado;
4. permitir que o coordenador selecione uma;
5. só então levar a ideia escolhida para `ITENS`.

Campos sugeridos: item, conteúdo, ideia A, ideia B, ideia C, escolha, ideia final, tipo de estímulo, operação cognitiva, risco de clichê e observação do coordenador.
