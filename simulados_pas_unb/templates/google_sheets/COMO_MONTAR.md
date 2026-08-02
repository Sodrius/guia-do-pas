# Montar a planilha de controle do PAS 1

`montar_planilha_pas1.gs` cria a planilha inteira do zero. É gerado por
`scripts/gerar_planilha_pas1.py` a partir de `analysis/matriz_pas_2026.csv` —
**não editar à mão**: mexa no gerador e rode de novo.

## Como rodar

1. Abra a planilha de destino.
2. **Extensões > Apps Script**.
3. Apague o conteúdo inicial, cole o `montar_planilha_pas1.gs`, salve.
4. Rode a função **`montarPlanilhaPAS1`** e autorize quando o Google pedir.

Leva menos de um minuto. Se rodar duas vezes, **não apaga o que foi digitado**:
`_CONFIG`, `LEM`, `REDACAO` e `REVISAO` só são criadas se ainda não existirem, e
nas abas de prova ele reaplica formatação, menus e fórmulas sem tocar no conteúdo.

## O que ele cria

| Aba | O que é |
|---|---|
| `V1`…`V5` | Uma linha por **bloco**. 23 colunas, da faixa de itens ao valor. |
| `LEM` | 10 linhas — inglês e espanhol em cada uma das 5 provas. |
| `REDACAO` | 5 linhas, uma proposta por prova. |
| `MATRIZ` | A matriz digitalizada do PAS 1 (258 linhas), como referência. |
| `PESSOAS` | Pagamento de elaboração: valor por prova, LEM, redação, revisão, ajuste manual e total geral. |
| `REVISAO` | Pagamento por lote fechado: uma linha por revisor, uma caixa por prova. |
| `_CONFIG` | Os preços num lugar só. |

## A restrição longitudinal, na prática

Nas abas de prova, as colunas **Conteúdo 1/2/3 têm menu suspenso com apenas o que a
matriz libera naquela prova** — 31 conteúdos + 17 obras na V1, 36 + 20 na V5. Não
dá para planejar na V2 algo que a escola só ensina em setembro: o valor simplesmente
não está na lista.

Se algum dia isso atrapalhar (um bloco que precisa de um recorte que a matriz
descreve com outro nome), o gerador tem a chave: em `criarAbaProva`, trocar
`menu(s, lin, c, n, acervo, false)` por `true` no último parâmetro passa o menu de
**bloqueio** para **aviso**.

## Preços

Já entram confirmados: **R$ 12 por item de exatas** e **R$ 10 por item de humanas**.
Ficam em branco, à espera de decisão: adicional de imagem autoral (**as duas formas
de cobrar estão prontas** — por imagem e por bloco; preencha só a que valer), valor
da proposta de redação e valor do lote de revisão.

O valor de cada bloco sai sozinho:
`exatas × preço de exatas + humanas × preço de humanas + adicional de imagem`.

## Cores

Amarelo é para preencher · cinza é cálculo automático (não editar) · verde são as
caixas · azul é referência. Linha inteira fica **verde** quando *Entregue* é
marcado e **roxa** quando *Recebido* é marcado; fica **laranja** quando o bloco tem
itens mas não tem responsável atribuído.

## Armadilhas conhecidas

- **As fórmulas no código-fonte são em inglês** (`IF`, `SUM`, `VLOOKUP`, `SUMIF`,
  `IFERROR`, `COUNTIF`, `TRUE`/`FALSE`), com `;` como separador — não em português.
  Isso é proposital: a API do Apps Script (`Range.setFormula`) só reconhece nomes
  de função em inglês, mesmo quando o locale da planilha é `pt_BR`; usar `SE`/`SOMA`
  direto na API resulta em `#NAME?`. O locale do **arquivo** continua `pt_BR`
  (forçado por `forcarLocalePtBr`, com retry+flush+`Session.getActiveUserLocale()`
  porque a mudança de locale não comita a tempo de fórmulas escritas na mesma
  execução), então quem abrir a planilha com conta em português **vê** `SE`/`SOMA`
  normalmente — é só tradução de exibição, o Sheets faz sozinho.
- **`LEM`, `REDACAO` e `REVISAO` só são criadas na primeira execução** (para
  preservar edição manual em runs futuros) — se você editar o gerador depois de já
  ter rodado uma vez, essas três abas **não** recebem o conteúdo novo
  automaticamente. Para forçar a recriação: apague a aba na planilha e rode
  `montarPlanilhaPAS1` de novo. `V1..V5`, `PESSOAS` e `MATRIZ` não têm esse problema
  — são sempre reescritas.
- Execuções pesadas (recriando tudo do zero) podem levar de 20s a ~3min; em
  execuções raras isso passou de 6 minutos e o Apps Script abortou com
  `DEADLINE_EXCEEDED`. Rodar `montarPlanilhaPAS1` de novo resolve — o script é
  idempotente nas abas de prova.
- `PESSOAS` casa pelo **nome** (`SUMIF` sobre a coluna Responsável). Nome digitado
  diferente em duas abas não soma. O nome vem de `VLOOKUP` pelo número, justamente
  para evitar isso — use sempre o número, nunca digite o nome na aba da prova.
