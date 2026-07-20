# Usar o controle no Google Planilhas

1. No Google Drive, envie `controle_operacional_ssa1.xlsx`.
2. Abra o arquivo com o Google Planilhas e converta-o para o formato do Google.
3. Acesse **Extensões > Apps Script**.
4. Apague o conteúdo inicial e cole o conteúdo de `configurar_checkboxes.gs`.
5. Salve e execute a função `configurarCheckBoxesSSA` uma vez.
6. Autorize o script quando o Google solicitar.

As colunas **Feito** e **Revisado** passarão a ter caixas de seleção clicáveis. Na aba `PESSOAS`, haverá uma caixa **Pago S1** e outra **Pago S2** para registrar o pagamento integral no fim de cada simulado. A marcação de **Feito** alimenta o cálculo de R$ 30 por item.

O configurador também remove automaticamente as colunas antigas `Simulado` e `Pago` por item, caso ainda existam. O ID curto, como `S1-Q01`, já identifica o simulado.
