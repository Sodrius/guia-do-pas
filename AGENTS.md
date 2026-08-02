# Memória permanente do Guia do PAS

> **Hierarquia:** este arquivo concentra as regras gerais. A proibição absoluta de Wikimedia
> Commons e OpenStax está definida canonicamente em `CLAUDE.md`, é a única exceção a essa
> centralização e prevalece sobre qualquer orientação visual anterior.

## Natureza do repositório

Este é um repositório operacional de longo prazo para acompanhar o trabalho recorrente de Davi no Guia do PAS e em frentes relacionadas do cursinho. Não é um projeto descartável dos dois simulados atuais. Toda solução deve ser pensada para reaproveitamento, evolução e auditoria em ciclos futuros.

O escopo pode incluir coordenação de simulados, recrutamento e distribuição de itens, pesquisa de provas oficiais, organização de corpus, elaboração e revisão de questões, montagem de cadernos, gabaritos, pagamentos, materiais e outros fluxos profissionais que o usuário trouxer para este repositório.

## Organização

- `estrutura_provas/`: processos e modelos aplicáveis a diferentes provas e bancas.
- `simulados_ssa_upe/`: dados, decisões, corpus e operação exclusivos do SSA/UPE.
- `calibracao_dificuldade/`: modelos, esquemas, agregados e skill compartilhada para estimar e validar dificuldade.
- Não duplicar no subprojeto SSA uma fonte compartilhada; referenciá-la a partir de `estrutura_provas/` e manter no subprojeto apenas a especialização necessária.

## Limites

- Não tocar em `C:/davi_sousa_o_mestre/NEBLI` nem em outros projetos irmãos.
- Trabalhar somente no escopo solicitado dentro de `guia_do_pas`.
- Inspecionar o que já existe antes de criar arquivos, planilhas ou sistemas equivalentes.
- Preservar alterações humanas e evitar sobrescritas silenciosas.

## Princípios duráveis

- Priorizar instrumentos simples, claros e fáceis de manter, especialmente Google Planilhas, documentos e scripts auditáveis.
- Registrar decisões permanentes; não depender apenas da memória da conversa.
- Tratar arquivos internos e instruções do usuário como fontes prioritárias do fluxo de trabalho.
- Para informações públicas, priorizar fontes oficiais, registrar origem e separar fatos, classificações automáticas e inferências.
- Manter documentos brutos intactos; derivados pertencem a pastas processadas.
- Não confundir fidelidade a uma prova com cópia de questões.
- Criar infraestrutura que reduza retrabalho em muitos ciclos, sem automatização excessiva.

## Fluxo recorrente de simulados

1. Definir fase, edição-espelho e matriz.
2. Vincular cada item autoral a um item oficial claramente identificado.
3. Distribuir demandas por criador numerado.
4. Receber um pacote completo: questão, alternativas, gabarito, resolução, fontes e imagens.
5. Revisar correção, validade, estilo, originalidade e apresentação.
6. Montar o caderno apenas com itens aprovados.
7. Conferir prova, gabarito e pagamentos.
8. Registrar aprendizados para o ciclo seguinte.

O fluxo-base, o método de espelho, o checklist e os modelos comuns ficam em `estrutura_provas/`.

## Estado inicial do SSA/UPE

- Projeto específico: `simulados_ssa_upe/`.
- Os dois primeiros simulados são SSA 1.
- Simulado 1 usa o processo 2025 como espelho.
- Simulado 2 usa o processo 2026 como espelho.
- Cada simulado fica em sua própria aba (`SIMULADO 1`, `SIMULADO 2`); a aba `PESSOAS` é única e soma o pagamento das duas.
- O controle operacional é pensado para Google Planilhas.
- A remuneração atual é R$ 30 por item concluído, independentemente de imagem, até nova decisão registrada. Pode haver bônus opcional de 12% ou 25% por pessoa.

## Padrão visual das planilhas

Toda planilha de controle segue o padrão documentado em `simulados_ssa_upe/docs/PADRAO_VISUAL_PLANILHA.md` (cores hex, bordas por estilo de tabela, ordem das colunas, formatação condicional verde/roxa, nome automático do criador, linha de totais). Ao criar ou alterar planilhas, siga esse documento; a implementação executável é `simulados_ssa_upe/scripts/gerar_controle_operacional.py` e o configurador `templates/google_sheets/configurar_checkboxes.gs`.

Leia também o `AGENTS.md` específico de cada subprojeto e `docs/DECISOES.md` antes de alterar convenções existentes.
