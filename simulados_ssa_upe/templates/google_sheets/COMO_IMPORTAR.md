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

## Pagamento

Cada *Feito* marcado soma R$ 30 para o criador. Na aba PESSOAS, o pagamento é
fechado por simulado (marque *Pago S1* / *Pago S2* ao quitar cada um) e a linha
**TOTAIS** mostra o total geral a pagar (coluna *Total com bônus*) e o saldo
ainda devido. O padrão visual completo está em `docs/PADRAO_VISUAL_PLANILHA.md`.
