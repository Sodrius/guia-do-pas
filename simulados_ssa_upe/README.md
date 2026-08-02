# Simulados SSA/UPE — Guia do PAS

Base operacional permanente para planejar, produzir, revisar e montar simulados autorais do SSA da UPE.

## Onde encontrar o que você usa

- **Simulado 1 atual:** `simulados/simulado_01_ssa1/feitos_arrumado/`
- **Pendências do Simulado 1:** `simulados/simulado_01_ssa1/pendentes_reescrita/`
- **Planejamento do Simulado 2:** `simulados/simulado_02_ssa1/planejamento/`
- **Provas e gabaritos oficiais:** `corpus/provas_oficiais/`
- **Manuais, matriz e Raio-X:** `referencias/`
- **Áudios e materiais de correção:** `correções/`

O Explorador de Arquivos mostra somente os materiais de uso cotidiano. Pastas
técnicas, arquivos gerados e versões anteriores estão apenas **ocultos**, não
foram apagados. Para consultá-los, ative **Exibir > Mostrar > Itens ocultos**.

## Prioridade atual

Os dois simulados em produção são do **SSA 1**. A infraestrutura também deve sustentar ciclos futuros de SSA 1, SSA 2 e SSA 3.

## Princípios

- O corpus primário é composto por documentos oficiais do SSA/UPE.
- Vestibular EAD/UPE é corpus secundário e permanece identificado separadamente.
- Cada edição, fase e dia é registrado separadamente.
- Documento bruto não é alterado; transformações geram novos arquivos.
- Questão-espelho orienta estrutura e função, nunca cópia ou paráfrase.
- Classificação automática permanece distinguível de dado extraído e validação humana.

## Pastas

- `docs/`: contexto, estilo, decisões e processos exclusivos do SSA/UPE.
- `research/`: manifesto e relatório de disponibilidade das fontes.
- `corpus/raw/`: documentos originais.
- `corpus/processed/`: extrações e dados derivados.
- `templates/`: planilhas e configurações operacionais específicas do SSA.
- `simulados/`: projetos individuais.
- `scripts/`: automações específicas do corpus e da operação SSA/UPE.
- `SSA_UPE_Conteudos.xlsx`: base programática específica da UPE.

Os métodos, fluxos e modelos que servem a outras provas ficam em
[`../estrutura_provas/`](../estrutura_provas/).

Comece por `docs/CONTEXTO_DO_PROJETO.md` e
`../estrutura_provas/docs/FLUXO_DE_PRODUCAO.md`.
Para definir o conteúdo solicitado em cada espelho do Simulado 2, consulte
`research/CONTEUDOS_PROGRAMATICOS_SSA1_PROCESSO_2026.md`.

## Auditoria cega de itens e provas

A Skill `ssa-auditor` compara itens autorais com a distribuição oficial após
cegamento, pareamento e rodadas independentes. Ela não tenta inferir como o texto
foi produzido. Consulte `docs/SSA_AUDITOR.md` para instalação, corpus, comandos,
métricas, testes e limitações.
