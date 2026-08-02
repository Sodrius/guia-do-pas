---
name: ssa-auditor
description: Auditar cegamente uma questão, lote ou prova completa contra a distribuição real das provas oficiais do SSA/UPE, distinguindo item oficial de item autoral sem tentar inferir uso de inteligência artificial. Usar quando o usuário perguntar “isso parece uma questão do SSA?”, “valide esta prova”, “audite este item”, “o que falta para ficar no padrão SSA?”, “compare com questões oficiais”, “analise a cara desta prova”, ou invocar `$ssa-auditor` com texto, DOCX, PDF, Markdown, TXT ou JSON.
---

# Auditar sem checklist superficial

Tratar o problema como comparação de distribuições: verificar se julgadores independentes ainda distinguem o material autoral depois de controlar fase, disciplina, conteúdo, modalidade, extensão e apresentação. Usar checklist somente na Fase B para explicar uma decisão já bloqueada.

Nunca inferir uso de inteligência artificial. “Autoral” descreve a origem editorial; não significa “ruim”. “Oficial” não significa “perfeito”.

## Escolher o modo

- Usar `item` para uma questão isolada.
- Usar `prova` para duas ou mais questões ou quando o pedido mencionar caderno/prova completa.
- Inferir por conteúdo quando `--modo` não for informado; aceitar `--modo item|prova` para eliminar ambiguidade.
- Aceitar conteúdo colado no chat salvando uma cópia derivada temporária em TXT/JSON; não alterar a mensagem nem qualquer original.

## Executar

1. Localizar a raiz `guia_do_pas/simulados_ssa_upe` e ler o `AGENTS.md` aplicável.
2. Ler [metodologia.md](references/metodologia.md). Para manutenção do corpus, ler também [corpus.md](references/corpus.md). Para interpretar saídas ou falhas, ler [operacao.md](references/operacao.md).
3. Executar:

```powershell
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run --with pymupdf --with scikit-learn --with jsonschema --with ftfy python .agents/skills/ssa-auditor/scripts/ssa_auditor.py <entrada> --modo item
```

Para prova, trocar por `--modo prova`. Aceitar `--fase ssa1`, `--disciplina biologia`, `--semente N`, `--rodadas N` (mínimo 5), `--gabarito caminho.json` e `--propor-revisao`. Nunca sobrescrever o original.

Para montar todos os splits derivados a partir das provas já existentes, usar `--construir-corpus-completo`. Esse comando mantém cada prova/ano inteiro em um único split, cria controles sintéticos identificados e não altera os PDFs/DOCX originais.

4. Se o manifesto disser que o corpus estruturado é insuficiente, não apresentar o proxy local como conclusão substantiva. Preparar/importar o corpus e reduzir a confiança.
5. Orquestrar a Fase A com `ssa_judge_holistic`, `ssa_judge_language`, `ssa_judge_item_design` e `ssa_judge_adversarial`. Enviar somente os arquivos listados em `manifest.access_control.fase_a_pode_acessar`; nunca fornecer `_private`, origem, arquivo original, gabarito, proporção do lote ou pareceres alheios.
6. Exigir decisão primeiro conforme `schemas/blind_judgment.schema.json`. Não permitir conversa entre julgadores.
7. Executar cinco ou mais rodadas com sementes do manifesto. Variar ordem, alternativas e mascaramento; usar proporção desconhecida e variável.
8. Validar controles. Se controles fortes falharem, marcar a rodada inválida e impedir conclusão de indistinguibilidade.
9. Bloquear a Fase A. Somente então abrir originais, gabarito e metadados na Fase B; ela explica e prioriza, sem alterar probabilidades anteriores.
10. No modo prova, chamar `ssa_judge_exam`. Enviar ao `ssa_aggregator` somente decisões bloqueadas, métricas, controles e diagnósticos registrados.
11. Validar JSONs pelos schemas. Resumir no chat: veredito, principal problema, até três prioridades e caminho do relatório.

## Cegamento e acesso

- Remover nomes, propriedades, comentários, revisão, cabeçalhos, rodapés, número/ano, origem, gabarito, destaques e estilo.
- Uniformizar texto; gerar ID aleatório; embaralhar de modo reversível.
- Manter gabarito, rótulo, arquivo e mapeamentos apenas em `_private/labels`.
- Colocar comentários editoriais extraídos do DOCX apenas no original privado da Fase B.
- Não usar nome/pasta do arquivo como característica nem internet durante a classificação.
- Não descrever imagem ilegível. Preservar/renderizar e marcar análise visual indisponível.

## Saídas e erros

Gerar relatórios versionados em `reports/<execução>/`, com Markdown, HTML, JSON/CSV, julgamentos, comparações e manifesto. Parar para entrada inexistente, formato não suportado, nenhuma questão ou menos de cinco rodadas. Continuar com confiança reduzida para corpus insuficiente, visual sem multimodalidade ou controle não avaliado. Não inventar referência, gabarito, descrição visual ou métrica.

Por padrão diagnosticar, sem reescrever. Com `--propor-revisao`, sugerir a menor mudança que preserve ideia, habilidade, resposta e dificuldade. Nunca alterar o original.
