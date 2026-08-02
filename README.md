# Guia do PAS — infraestrutura operacional

Repositório de trabalho do Guia do PAS para projetos de produção, pesquisa e revisão de materiais.

## Projetos

- [`estrutura_provas/`](estrutura_provas/): métodos, fluxos e modelos reutilizáveis em provas de qualquer banca.
- [`simulados_ssa_upe/`](simulados_ssa_upe/): corpus oficial, estudos, matrizes, planilhas e operação específica dos simulados SSA/UPE.
- [`calibracao_dificuldade/`](calibracao_dificuldade/): calibração versionada de dificuldade, agregados sem identificação e skill independente para itens e provas.

Cada subprojeto deve reutilizar a infraestrutura compartilhada sem misturar nela dados, decisões ou configurações exclusivas de uma banca.

Arquivos binários grandes são controlados com Git LFS. Para trabalhar em outro computador, instale Git LFS antes de clonar.
