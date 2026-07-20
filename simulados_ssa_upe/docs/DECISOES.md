# Registro de decisões

## 2026-07-20 — Raiz e escopo

- **Decisão:** usar `guia_do_pas/simulados_ssa_upe` como raiz do projeto.
- **Motivo:** separar o trabalho do cursinho de projetos independentes e distinguir infraestrutura permanente de cada simulado.
- **Responsável:** coordenador do projeto.
- **Impacto:** `NEBLI` permanece fora do escopo; todos os novos artefatos SSA/UPE ficam nesta raiz.
- **Revisão futura:** apenas se houver reorganização geral dos projetos do Guia do PAS.

## 2026-07-20 — Fases

- **Decisão:** a infraestrutura contemplará SSA 1, SSA 2 e SSA 3; os dois simulados imediatos serão SSA 1.
- **Motivo:** atender a demanda atual sem criar estrutura descartável.
- **Impacto:** coleta inicial e modelos priorizam SSA 1, mantendo campos obrigatórios de fase e edição.
- **Revisão futura:** não prevista para o escopo geral; cada simulado registra sua fase.

## 2026-07-20 — Prazos

- **Decisão:** priorizar velocidade e marcos operacionais, sem data final fixa nesta fase.
- **Motivo:** a necessidade imediata é compreender o trabalho, recrutar elaboradores e distribuir demandas.
- **Impacto:** revisões ocorrerão continuamente e prazos de elaboradores serão definidos na matriz de cada simulado.
- **Revisão futura:** quando datas comerciais/editoriais forem definidas.

## 2026-07-20 — Espelhos dos dois primeiros simulados

> **Decisão superada:** o processo 2024 foi substituído pelo processo 2026 como espelho do Simulado 2.

- **Decisão:** o Simulado 1 do SSA 1 usa como espelho a prova do processo 2025; o Simulado 2 usa a prova do processo 2024.
- **Motivo:** manter uma correspondência explícita, item a item, entre cada simulado autoral e a edição oficial de referência.
- **Responsável:** coordenador do projeto.
- **Impacto:** as 90 linhas de cada simulado na planilha operacional já registram edição, dia e número da questão-espelho.
- **Revisão futura:** somente se o coordenador substituir formalmente alguma das provas de referência.

## 2026-07-20 — Atualização do espelho do Simulado 2

- **Decisão:** manter o processo 2025 como espelho do Simulado 1 e usar o processo 2026 como espelho do Simulado 2.
- **Motivo:** decisão operacional do coordenador para os dois cadernos atuais.
- **Responsável:** coordenador do projeto.
- **Impacto:** IDs passam a `SIM1-QNN` e `SIM2-QNN`; o corpus processado e a planilha devem vincular os 90 itens de 2025 e os 90 de 2026.
- **Revisão futura:** apenas mediante nova decisão formal do coordenador.

## 2026-07-20 — Controle simplificado e remuneração

- **Decisão:** manter uma planilha curta, com identificação item a item do espelho, criadores identificados por número e conclusão marcada por checkbox.
- **Motivo:** permitir distribuição e acompanhamento rápidos, sem burocracia desnecessária durante o recrutamento e a produção.
- **Responsável:** coordenador do projeto.
- **Impacto:** cada item marcado como feito gera automaticamente R$ 30 para o criador; obra ou imagem não altera o valor.
- **Revisão futura:** valor e campos poderão ser alterados se o modelo de remuneração ou o fluxo de revisão mudar.

## 2026-07-20 — Identificação visual e nomes duráveis

- **Decisão:** usar IDs curtos (`SIM1-Q01` e `SIM2-Q01`), dispensar uma coluna separada de simulado e nomear prints no padrão `NN_materia_ssaFase_ANO.png`.
- **Motivo:** facilitar busca, leitura e uso recorrente no Google Planilhas e no Google Drive.
- **Impacto:** amarelo indica entrada manual, verde indica checkbox e azul/cinza indica referência ou cálculo que não deve ser alterado.
- **Revisão futura:** manter a convenção para novos simulados, fases e edições; alterar apenas por migração registrada.

A coluna separada `Simulado` foi removida por redundância: o ID curto já identifica o simulado e o número do item.

O pagamento deixou de ser controlado item a item. Cada pessoa possui um fechamento separado para o Simulado 1 e o Simulado 2, com checkbox de pagamento integral na aba `PESSOAS`.

O valor-base permanece em R$ 30 por item concluído. A aba `PESSOAS` também registra se haverá bônus e calcula os cenários de 12% ou 25% sobre o total-base.

## 2026-07-20 — Uma aba por simulado e padrão visual

- **Decisão:** cada simulado passa a ter sua própria aba (`SIMULADO 1`, `SIMULADO 2`), com 90 itens cada; a aba `PESSOAS` continua única e soma o pagamento das duas. A ordem das colunas de itens foi definida pelo coordenador: bloco de referência, `Gabarito`, `Nº do criador`, `Criador`, `Feito`, `Revisado`, `R$`, `Arquivo`, `Observações`.
- **Motivo:** separar visualmente os simulados é mais claro do que diferenciá-los por cor numa aba única; a nova ordem agrupa o fluxo de trabalho do item.
- **Impacto:** as fórmulas de pagamento em `PESSOAS` cruzam as duas abas (`COUNTIFS` por `SIMULADO 1`/`SIMULADO 2`). O nome do criador aparece automaticamente ao digitar o número (`VLOOKUP`), e os números são inteiros (sem `.0`) para o casamento funcionar.
- **Cores da linha:** verde ao marcar `Feito`, roxa ao marcar `Revisado` (roxo vence verde). Amarelo sinaliza "falta atribuir criador".
- **Totais:** a linha `TOTAIS` em `PESSOAS` soma o total geral a pagar e o saldo devido.
- **Padrão registrado:** o padrão visual completo (cores, bordas por estilo de tabela, larguras, formatação condicional) está em `docs/PADRAO_VISUAL_PLANILHA.md`, referenciado no `AGENTS.md` raiz para reuso em planilhas futuras.
- **Revisão futura:** manter a convenção; alterar apenas por decisão registrada.
