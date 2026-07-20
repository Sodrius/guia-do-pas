# Usar o controle no Google Planilhas

1. No Google Drive, envie `controle_operacional_ssa1.xlsx`.
2. Abra o arquivo com o Google Planilhas e converta-o para o formato do Google.
3. Acesse **Extensões > Apps Script**.
4. Apague o conteúdo inicial e cole o conteúdo de `configurar_checkboxes.gs`.
5. Salve e execute a função `configurarCheckBoxesSSA` uma vez.
6. Autorize o script quando o Google solicitar.

As colunas **Feito**, **Revisado** e **Pago** passarão a ter caixas de seleção clicáveis. Os valores já existentes são preservados. A marcação de **Feito** alimenta o cálculo de R$ 30 por item na aba `PESSOAS`.

O configurador também remove automaticamente uma coluna antiga chamada `Simulado`, caso ela ainda exista. O ID curto, como `S1-Q01`, já identifica o simulado.
