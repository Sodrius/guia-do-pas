# Corpus e prevenção de vazamento

Usar `corpus/provas_oficiais` como fonte canônica imutável. Estruturar derivados em:

- `corpus/oficial_referencia`;
- `corpus/oficial_validacao`;
- `corpus/oficial_teste_oculto`;
- `corpus/controles`;
- `corpus/autorais_historicas`.

Executar `ssa_auditor.py --preparar-corpus`. Inserir JSON/JSONL normalizado e manter gabaritos em `gabaritos.json`, excluído da visão cega.

Executar `ssa_auditor.py --importar-corpus-existente` para adaptar o derivado oficial SSA1/2025 já mantido pela calibração de dificuldade. A prova inteira entra em `oficial_referencia`; ela não é repartida nem usada como teste oculto.

Dividir por `prova_id` ou ano inteiro. Nunca repartir uma prova entre referência e teste. O teste oculto não pode ser exemplo identificado.

Campos: identificador, origem, ano, fase, disciplina, assunto, subassunto, modalidade, flags visuais, alternativas, tamanho, arquivo, página e prova_id. Não copiar/mover PDFs oficiais nem criar itens fictícios fora dos testes. Ao adicionar prova, registrar hash/origem e atribuir o grupo inteiro a um split.
