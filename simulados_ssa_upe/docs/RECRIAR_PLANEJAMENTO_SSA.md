# Recriar o planejamento SSA com segurança

## Objetivo

Criar ou atualizar a aba `PLANEJAMENTO` de simulados futuros sem remontar cruzamentos, colunas, validações e alertas manualmente. O processo deve ser rápido para um novo SSA 1 e falhar de forma explícita quando surgirem rótulos ou matrizes ainda não validados.

## Solução recomendada

Usar um Apps Script vinculado ao controle, acionado pelo menu `SSA > Criar/atualizar planejamento`. O script trabalha a partir de quatro abas técnicas protegidas:

| Aba | Conteúdo | Escrita humana |
|---|---|---|
| `_CFG_PLANEJAMENTO` | fase, simulado, aba de itens, fontes, anos e prefixo dos IDs | sim |
| `_BASE_MATRIZ` | fotografia da matriz usada no ciclo | não |
| `_BASE_RAIOX` | fotografia do Raio X usada no ciclo | não |
| `_CROSSWALK_SSA` | rótulo original, capítulo, estado direto/parcial/fora, confiança e validação | somente validação |
| `_LOG_PLANEJAMENTO` | data, fontes, contagens, alertas, mudanças e responsável | não |

Não depender de fórmulas `IMPORTRANGE` espalhadas. Sincronizar as fontes como valores e registrar a atualização no log.

## Configuração mínima por simulado

Uma linha da aba de configuração deve conter:

1. código do simulado, como `SIM3`;
2. fase, como `SSA 1`;
3. nome da aba que contém os itens;
4. prefixo dos IDs, como `SIM3-Q`;
5. ID e aba da matriz;
6. ID e aba do Raio X;
7. início e fim do período histórico;
8. período recente usado na comparação;
9. nome desejado da aba, como `PLANEJAMENTO SIM3`;
10. estado: `rascunho`, `validado` ou `publicado`.

## Fluxo de um clique

Ao executar o menu:

1. validar a configuração e o acesso às fontes;
2. copiar matriz e Raio X para as bases técnicas;
3. preservar por ID as colunas manuais da aba existente;
4. aplicar o dicionário de cruzamento;
5. separar correspondências `diretas`, `parciais` e `fora da matriz`;
6. consolidar Inglês/Espanhol como versões das mesmas posições nos totais de componente;
7. cruzar os itens do simulado pelo prefixo configurado;
8. recriar a tabela, filtros, checkboxes, larguras e único gráfico útil;
9. produzir as tabelas de ajustes prioritários e itens sem correspondência direta;
10. executar validações e somente então substituir a aba publicada;
11. registrar no log o que mudou.

## Validações que bloqueiam a publicação

- `diretos + parciais + fora` deve ser igual ao total de registros históricos válidos;
- nenhum rótulo novo pode ser transformado automaticamente em correspondência direta;
- todo capítulo exibido deve existir na matriz-fonte ou estar marcado como lacuna externa;
- itens fora da matriz devem aparecer nominalmente no relatório;
- posições de língua estrangeira não podem ser duplicadas no total geral;
- quantidade de itens do simulado deve corresponder ao prefixo e ao total esperado;
- campos manuais devem permanecer iguais antes e depois da atualização;
- anomalias excluídas devem ser listadas, não apenas descontadas;
- a data e as revisões das fontes devem aparecer no topo da aba.

Se qualquer validação falhar, manter a aba atual e criar um relatório de erro; não publicar parcialmente.

## Preservação de decisões humanas

Usar `ID do conteúdo + código do simulado` como chave para preservar:

- selecionar;
- item de destino;
- observações;
- prioridade definida pelo coordenador;
- ideia escolhida, quando essa camada for adicionada.

Dados automáticos podem ser recalculados. Decisões humanas nunca devem ser apagadas por sincronização.

## Reuso por fase

### Novo simulado SSA 1

Reutilizar o dicionário já validado. Normalmente será necessário apenas cadastrar o novo prefixo e a nova aba de itens, executar e revisar rótulos novos.

### Primeiro simulado SSA 2 ou SSA 3

Criar um dicionário próprio da fase. A primeira execução deve gerar uma fila de rótulos pendentes e não publicar frequências por capítulo até a validação humana. Depois dessa calibração, os simulados seguintes voltam ao fluxo de um clique.

## Entregáveis da automação

- `templates/google_sheets/planejamento_ssa.gs`: menu e geração da aba;
- uma aba-modelo limpa, sem decisões do ciclo atual;
- dicionário exportável em CSV para versionamento;
- relatório de validação em Markdown/CSV;
- teste com uma cópia da planilha antes de ativar no controle vivo.

## Ordem de implementação

1. Exportar o dicionário auditado do SSA 1 para CSV.
2. Criar as abas técnicas e o Apps Script numa cópia do controle.
3. Testar recriação integral do planejamento atual.
4. Comparar célula a célula as contagens e conferir preservação dos campos manuais.
5. Somente após aprovação do coordenador instalar o menu na planilha principal.

Essa ordem mantém a automação reversível e evita que facilidade operacional produza falsa segurança nos dados.
