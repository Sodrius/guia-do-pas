# Padrão visual das planilhas de controle — Guia do PAS

Referência durável para reproduzir a formatação das planilhas de controle de
simulados de forma idêntica em qualquer ciclo, aba ou nova edição. A fonte de
verdade executável é `scripts/gerar_controle_operacional.py`; este documento
explica as convenções para que qualquer planilha nova siga o mesmo padrão.

> Regra de ouro: **as duas abas de itens (SIMULADO 1 e SIMULADO 2) são idênticas
> em formatação.** Só mudam o ID, o espelho e os metadados. Nunca formate uma
> aba diferente da outra — elas são geradas pela mesma função `criar_simulado`.

## 1. Paleta de cores (hex fixos)

| Cor | Hex | Significado | Onde aparece |
|---|---|---|---|
| Azul-escuro | `#17365D` | Título de seção | Faixa de título da aba COMO USAR (texto branco, negrito) |
| Azul-claro | `#D9EAF7` | Referência (não editar) | Bloco de referência das abas de simulado: colunas A–E (ID, Prova-espelho, Dia, Item, Print) |
| Amarelo | `#FFF2CC` | Preencher à mão | Campos de entrada manual; percentual de bônus; realce condicional "falta atribuir criador" |
| Verde | `#D9EAD3` | Feito / clicar | Caixas de seleção; **linha inteira quando Feito = TRUE** |
| Roxo | `#D9D2E9` | Revisado | **Linha inteira quando Revisado = TRUE** |
| Cinza-claro | `#E7E6E6` | Cálculo automático | Células com fórmula que não devem ser editadas (Criador, valores, totais por pessoa) |
| Cinza-médio | `#D9D9D9` | Linha de totais | Linha TOTAIS da aba PESSOAS (negrito) |

Semântica das cores para o usuário: **amarelo = preencher; verde = Feito;
roxo = Revisado; azul/cinza = referência ou cálculo automático (não mexer).**

## 2. Abas e ordem

Ordem fixa: `COMO USAR` → `SIMULADO 1` → `SIMULADO 2` → `PESSOAS`.
(Uma aba oculta `_CONFIG_SSA` é criada pelo configurador para guardar a lista de
bônus; não aparece para o usuário.)

## 3. Abas de simulado (SIMULADO 1 e SIMULADO 2)

- 90 itens por aba (linhas 2 a 91). Cabeçalho na linha 1, altura 38.
- Tabela nomeada (`TabelaSimulado1` / `TabelaSimulado2`), estilo **Table Style
  Medium 2** (cabeçalho azul, linhas zebradas, bordas da tabela).
- **Congelar**: 1 linha e 4 colunas (`freeze_panes(1, 4)`) — mantém cabeçalho e o
  bloco de referência (ID…Print) sempre visíveis.

### Ordem das colunas (definida pelo usuário)

| Col | Campo | Tipo | Fundo |
|---|---|---|---|
| A | ID | referência (`SIM1-Q01`…) | azul-claro |
| B | Prova-espelho | referência | azul-claro |
| C | Dia do espelho | referência | azul-claro |
| D | Item do espelho | referência | azul-claro |
| E | Print do espelho | referência | azul-claro |
| F | Matéria | preenchido pelo metadado | amarelo |
| G | Conteúdo pedido | manual | amarelo |
| H | Nível (0 a 10) | manual (validação 0–10) | amarelo |
| I | Tem obra? | lista Sim/Não | amarelo |
| J | Qual obra? | manual | amarelo |
| K | Tem imagem? | lista Sim/Não | amarelo |
| L | Gabarito | manual | amarelo |
| M | Nº do criador | inteiro (validação 1–99, formato `0`) | amarelo |
| N | Criador | automático: `=IFERROR(VLOOKUP(M{linha},PESSOAS!$A$2:$B$31,2,FALSE),"")` | cinza-claro |
| O | Feito | caixa de seleção | verde |
| P | Revisado | caixa de seleção | verde |
| Q | R$ | automático: `=IF(O{linha},30,0)` | cinza-claro, formato `R$ #,##0.00` |
| R | Arquivo da questão pronta | manual (caminho) | amarelo |
| S | Observações | manual | amarelo |

Larguras: `[21, 27, 14, 15, 45, 20, 28, 17, 13, 25, 14, 12, 14, 23, 9, 10, 12, 42, 35]`.

### Formatação condicional (linha inteira A2:S91)

Ordem = prioridade (a primeira vence):

1. **Roxo** `#D9D2E9` quando `=$P2=TRUE` (Revisado). Roxo vence verde: item
   revisado fica roxo mesmo estando feito.
2. **Verde** `#D9EAD3` quando `=$O2=TRUE` (Feito).
3. **Amarelo** `#FFF2CC` só nas colunas M:N quando `=AND($M2="",$O2=FALSE)`
   (falta atribuir criador e ainda não foi feito).

### Regra do nome automático

O nome do criador aparece sozinho: digita-se o **número** na coluna M
(Nº do criador) e a coluna N (Criador) resolve o `VLOOKUP` contra `PESSOAS`.
Para funcionar, os números em `PESSOAS!A` e em `M` precisam ser **inteiros**
(formato `0`, sem `.0`) — texto `"1.0"` não casa com o número `1`.

## 4. Aba PESSOAS

- Linhas 2 a 31 (30 pessoas). Tabela `TabelaPessoas`, estilo **Table Style
  Medium 4**. Congelar 1 linha.
- Nº (coluna A) inteiro, formato `0`.
- Pagamento por simulado + bônus, tudo automático exceto os campos amarelos e as
  caixas de seleção.

| Col | Campo | Fórmula / tipo |
|---|---|---|
| A | Nº | inteiro |
| B | Nome | manual |
| C | Contato | manual |
| D | Chave/forma de pagamento | manual |
| E | Itens feitos S1 | `COUNTIFS('SIMULADO 1'!$M$2:$M$91;Nº;'SIMULADO 1'!$O$2:$O$91;TRUE)` |
| F | Valor S1 (R$) | `E*30` |
| G | Pago S1 | caixa de seleção |
| H | Itens feitos S2 | `COUNTIFS('SIMULADO 2'!$M$2:$M$91;Nº;'SIMULADO 2'!$O$2:$O$91;TRUE)` |
| I | Valor S2 (R$) | `H*30` |
| J | Pago S2 | caixa de seleção |
| K | Total base (R$) | `F+I` |
| L | Haverá bônus? | caixa de seleção |
| M | Percentual do bônus | lista `0 / 12% / 25%`, formato `0%`, fundo amarelo |
| N | Valor bônus (R$) | `IF(L;K*M;0)` |
| O | Total com bônus (R$) | `K+N` |
| P | Total pago (R$) | `IF(G;F;0)+IF(J;I;0)` |
| Q | Saldo a pagar (R$) | `O-P` |

Larguras: `[8, 24, 25, 30, 18, 19, 12, 18, 19, 12, 19, 17, 21, 19, 23, 20, 21]`.
Todas as colunas de dinheiro usam `R$ #,##0.00`.

### Linha de totais (fora da tabela)

Linha 33 (deixa a 32 em branco), fundo cinza-médio `#D9D9D9`, negrito, rótulo
`TOTAIS` em A33. Somas por coluna: `=SUM(E2:E31)` etc. em E, F, H, I, K, N, O,
P, Q. **O total geral a pagar é O33** (soma de "Total com bônus"); o saldo ainda
devido é Q33.

## 5. Bordas

- As bordas vêm dos **estilos de tabela** (Medium 2 nos simulados, Medium 4 em
  PESSOAS): contorno da tabela, linha do cabeçalho e zebra das linhas. Não se
  desenham bordas célula a célula.
- A **linha de totais** fica fora da tabela: sem borda de tabela, apenas o fundo
  cinza e o negrito a destacam.
- A aba COMO USAR não tem grade (`hide_gridlines(2)`) e não usa bordas.

## 6. Como aplicar no Google Planilhas

O `.xlsx` gerado já carrega cores, larguras, fórmulas, validações e formatação
condicional. Ao importar (Substituir planilha), rode uma vez
`templates/google_sheets/configurar_checkboxes.gs`, que converte as colunas de
marcação em **caixas de seleção reais**, cria a **lista de bônus**, garante os
**formatos inteiros** e reafirma a **formatação condicional verde/roxa**. Ver
`templates/google_sheets/COMO_IMPORTAR.md`.
