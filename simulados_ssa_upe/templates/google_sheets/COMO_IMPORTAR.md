# Usar o controle no Google Planilhas

O `controle_operacional_ssa1.xlsx` tem quatro abas: **COMO USAR**, **SIMULADO 1**,
**SIMULADO 2** e **PESSOAS**. A importação já traz cores, larguras, fórmulas,
validações, a ordem das colunas e a formatação condicional. O configurador só
finaliza o que a importação não converte sozinha.

## Primeira montagem (ou atualização mantendo o mesmo link)

1. Abra a planilha existente no Google Planilhas (mantém o mesmo link e o
   compartilhamento).
2. **Arquivo > Importar > Upload** e selecione `controle_operacional_ssa1.xlsx`.
3. Em "Local de importação", escolha **Substituir planilha** e clique em
   **Importar dados**.
4. Acesse **Extensões > Apps Script**.
5. Apague o conteúdo inicial, cole o conteúdo de `configurar_checkboxes.gs`,
   salve e execute a função **`configurarControleSSA`** uma vez.
6. Autorize o script quando o Google solicitar.

## O que o configurador faz

- Transforma **Feito** e **Revisado** (nas duas abas de simulado) e **Pago S1**,
  **Pago S2** e **Haverá bônus?** (em PESSOAS) em caixas de seleção reais,
  preservando o que já estava marcado.
- Cria a **lista de bônus** (0%, 12% ou 25%) na aba PESSOAS.
- Garante que o **Nº do criador** e o **Nº** da pessoa sejam inteiros (sem `.0`),
  para o **nome automático** funcionar: digite o número na coluna *Nº do criador*
  e o nome aparece sozinho ao lado.
- Reaplica a **formatação condicional**: a linha inteira fica **verde** ao marcar
  *Feito* e **roxa** ao marcar *Revisado*.

## Acrescentar um novo simulado (`adicionar_ssa2.gs`)

`adicionar_ssa2.gs` foi escrito para o SSA 2 (V1 = espelho do Processo 2025,
V2 = espelho do Processo 2026) e serve de modelo para os próximos ciclos: cria
a aba de itens duplicando a aba que já existe (herda cores, larguras, caixas de
seleção e formatação condicional), preenche o bloco de referência (ID,
prova-espelho, item, print, matéria) e as observações do raio-x, e acrescenta na
aba PESSOAS as colunas de itens feitos e valor do novo simulado, passando o
*Total base* a somar todos.

Rode a função **`adicionarSSA2`**. Se a aba de itens já existir, ele **não mexe
nas linhas** (o coordenador pode ter acrescentado versões de língua estrangeira,
por exemplo) — só reafirma as fórmulas calculadas.

### Três armadilhas que já custaram tempo

1. **Separador de argumentos.** Esta planilha está numa configuração regional
   que usa `;`. O Apps Script grava a fórmula do jeito que a planilha entende,
   então uma fórmula montada com vírgula entra como texto inválido e vira
   `#ERRO!` — inclusive fórmulas triviais como `=IF(B2="","",I2*30)`. O script
   descobre o separador lendo uma fórmula que já funciona na aba de itens.
2. **Nome de aba ambíguo.** `SSA2` também é uma referência de célula válida
   (coluna `SSA`, linha 2), assim como `SSA1`. Toda referência a aba em fórmula
   precisa vir entre aspas simples: `'SSA2'!$K$2:$K`.
3. **Validação na coluna Criador.** A coluna herda uma regra de validação que
   rejeita o resultado do próprio `VLOOKUP`; o script limpa a validação nesse
   intervalo antes de escrever a fórmula.

## Pagamento

Cada *Feito* marcado soma R$ 30 para o criador. Na aba PESSOAS, o pagamento é
fechado por simulado (marque *Pago S1* / *Pago S2* ao quitar cada um) e a linha
**TOTAIS** mostra o total geral a pagar (coluna *Total com bônus*) e o saldo
ainda devido. O padrão visual completo está em `docs/PADRAO_VISUAL_PLANILHA.md`.
