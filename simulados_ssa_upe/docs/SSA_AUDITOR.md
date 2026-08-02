# SSA Auditor

O `ssa-auditor` audita itens e provas por comparação cega com a distribuição oficial do SSA/UPE. Procura evidências de distinguibilidade entre itens oficiais e autorais. Não tenta inferir como o texto foi produzido.

## Instalação e uso

A fonte versionada fica em `skills/ssa-auditor`; a cópia detectável pelo Codex no VS Code fica em `.agents/skills/ssa-auditor`. Os agentes personalizados ficam em `.codex/agents`.

```powershell
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run --with pymupdf --with scikit-learn --with jsonschema --with ftfy python .agents/skills/ssa-auditor/scripts/ssa_auditor.py entrada.json --modo item
```

Também é possível instalar `requirements-ssa-auditor.txt`. No chat:

```text
$ssa-auditor input/questao-17.docx
$ssa-auditor --modo prova input/simulado-ssa1.docx
$ssa-auditor valide a questão que acabei de colar
```

O modo é inferido pela quantidade de itens, mas `--modo item|prova` prevalece. Opções: `--fase`, `--disciplina`, `--rodadas` (mínimo 5), `--semente`, `--gabarito` e `--propor-revisao`.

Execução da versão corrente do Simulado 1:

```powershell
uv run --with-requirements requirements-ssa-auditor.txt python skills/ssa-auditor/scripts/ssa_auditor.py "simulados/simulado_01_ssa1/feitos_arrumado/ssa1_v1_a_corrigir.docx" --modo prova --fase ssa1 --gabarito "simulados/simulado_01_ssa1/feitos_arrumado/GABARITO_simulado_01_CORRIGIDO.json"
```

## Corpus

Os PDFs canônicos permanecem intocados em `corpus/provas_oficiais`. O comando `--preparar-corpus` cria os cinco splits derivados. Cada JSON/JSONL segue o schema da Skill; gabaritos ficam separados.

O comando `--importar-corpus-existente` reaproveita os 94 registros (90 posições, com variantes de língua) do SSA1/2025 já extraídos pela calibração de dificuldade e coloca a prova inteira em `oficial_referencia`. `--construir-corpus-completo` também importa os anos disponíveis para validação/teste oculto, autorais históricas e controles, sem misturar uma mesma prova entre splits.

Dividir por prova/ano inteiro. Uma prova não pode aparecer em referência e teste oculto. Ao adicionar prova:

1. registrar fonte e hash conforme o workflow existente;
2. manter o PDF em `corpus/provas_oficiais`;
3. extrair derivados sem alterar o original;
4. validar metadados e imagens;
5. atribuir o grupo inteiro a um split;
6. guardar gabaritos fora do conteúdo cego.

Itens fictícios existem somente nos testes.

## Fluxo, segurança e métricas

A Fase A recebe versões cegas com ID aleatório e alternativas embaralhadas. Rótulos, gabaritos, originais e mapeamentos ficam em `_private`. Agentes são `read-only` e não usam internet na classificação.

Após cinco rodadas, controles e contaminação são verificados. Só então a Fase B abre original/gabarito para explicar o resultado; ela não altera decisões cegas.

O executável local produz um proxy distribucional para testes sem chamada de modelo. Conclusão substantiva requer julgadores Codex, controles aprovados e corpus estruturado suficiente.

- `ssa_likeness_score`: consolidação, não probabilidade matemática universal.
- `distinguibilidade`: baixa, moderada ou alta.
- `estabilidade`: sensibilidade entre rodadas/julgadores.
- texto bruto, mascarado e estrutura: modelos validados por prova/ano.

Sem corpus suficiente, resultados são provisórios. A auditoria fornece evidências; não prova que nenhum humano conseguiria distinguir os itens.

## Saídas, testes e atualização

Cada execução ganha timestamp e UUID em `reports/<execução>`. Item gera Markdown, HTML, JSON, julgamentos, comparações e manifesto. Prova também gera CSVs, métricas e gráficos. Nenhum original ou resultado antigo é sobrescrito.

```powershell
uv run --with-requirements guia_do_pas/simulados_ssa_upe/requirements-ssa-auditor.txt python -m unittest discover -s guia_do_pas/simulados_ssa_upe/tests/ssa_auditor -p "test_*.py" -v
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run python C:\Users\João Aurélio\.codex\skills\.system\skill-creator\scripts\quick_validate.py .agents/skills/ssa-auditor
```

Atualizar primeiro `skills/ssa-auditor`, testar, validar, sincronizar `.agents/skills/ssa-auditor` e abrir nova sessão.

## Erros comuns

- PDF sem texto: precisa OCR/inspeção; não inventar conteúdo visual.
- Alternativas não reconhecidas: corrigir o derivado, não o original.
- Corpus insuficiente: estruturar mais grupos independentes.
- Controles falharam: a rodada não sustenta indistinguibilidade.
- Skill/agentes não aparecem: reabrir a pasta no VS Code e iniciar nova sessão.
