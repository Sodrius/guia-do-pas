# Instruções permanentes do projeto

## Escopo

Este repositório pertence ao Guia do PAS e sustenta a produção recorrente de simulados SSA/UPE. Os dois projetos iniciais são SSA 1, mas a arquitetura contempla todas as fases.

## Regras obrigatórias

1. Não tocar em projetos irmãos, especialmente `C:/davi_sousa_o_mestre/NEBLI`.
2. Inspecionar arquivos existentes antes de criar equivalentes.
3. Priorizar fontes oficiais da UPE e registrar URL, acesso, arquivo e hash.
4. Não inventar documentos, dados, gabaritos, classificações ou lacunas preenchidas.
5. Separar fase, edição/processo, ano de aplicação, ano de ingresso, triênio e dia.
6. Separar corpus primário SSA/UPE de corpus secundário Vestibular EAD/UPE.
7. Nunca modificar arquivos em `corpus/raw`; gerar derivados em `corpus/processed`.
8. Distinguir dado objetivo, classificação automática, validação humana e inferência pendente.
9. Não produzir item sem fase, conteúdo, função na matriz e espelho definidos.
10. Fidelidade não é cópia: aplicar o controle de originalidade do método de espelho.
11. Registrar decisões duráveis em `docs/DECISOES.md`.
12. Preferir planilhas, Markdown e scripts simples antes de aplicações complexas.

## Planilhas conectadas

- Leituras e diagnósticos são permitidos quando necessários ao trabalho.
- Antes de qualquer escrita numa planilha conectada, apresentar ao coordenador o escopo, as abas/faixas afetadas e uma amostra do resultado; só executar após aprovação explícita.
- Separar dados automáticos, classificações, inferências e decisões humanas.
- Documentar e automatizar estruturas recorrentes para que possam ser recriadas em simulados futuros.
- Para a arquitetura do painel de conteúdos e recorrência, seguir `docs/PLANEJAMENTO_BASEADO_EM_DADOS.md`.

## Revisão de questões

Ao revisar itens SSA, usar a skill de projeto `skills/revisar-questoes-ssa/`. Ela exige leitura real do item e do espelho, solução independente, teste adversarial e calibração pelo corpus, evitando transformar frequência em regra decorada.

A dificuldade é delegada exclusivamente à skill irmã `../calibracao_dificuldade/skills/calibrar-dificuldade-provas/`. O revisor SSA não mantém uma curva ou rubrica concorrente e conserva `estimativa provisória` e `proxy SSA` enquanto não houver validação registrada.

## Convenção de versões

Questões: `SSA{fase}_SIM{nn}_Q{nnn}_{disciplina}_v{nn}_{status}.{ext}`.

Status permitidos: `planejada`, `atribuida`, `em_elaboracao`, `recebida`, `em_revisao`, `devolvida`, `corrigida`, `aprovada`, `diagramada`, `conferida`, `finalizada`, `substituida`, `cancelada`.

Não usar nomes como `final2`, `agora_final` ou `versao_certa`.

## Convenção de prints dos espelhos

Usar `NN_materia_ssaFase_ANO.png`, com número global do item e ano do processo seletivo. Exemplo: `08_portugues_ssa1_2025.png`. Usar matérias em minúsculas, sem espaços e sem acentos para compatibilidade entre Windows, Git e Google Drive. O mesmo nome deve aparecer na planilha de controle.
