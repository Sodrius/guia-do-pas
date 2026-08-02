# Operação, métricas e erros

## Comandos

```powershell
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run --with pymupdf --with scikit-learn --with jsonschema python .agents/skills/ssa-auditor/scripts/ssa_auditor.py input\questao.json --modo item --fase ssa1 --disciplina biologia
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run --with pymupdf --with scikit-learn --with jsonschema python .agents/skills/ssa-auditor/scripts/ssa_auditor.py input\prova.docx --modo prova
```

`ssa_likeness_score` é uma consolidação, não prova matemática. `estabilidade` mede dispersão. `indeterminado` é válido.

O proxy local testa o pipeline sem modelo, mas não substitui julgadores Codex. Com `proxy_local_distribucional`, controles não avaliados ou corpus insuficiente, manter confiança baixa.

Erros: instalar `pymupdf` para PDF, `scikit-learn`/`numpy` para estatística e `jsonschema` para contratos. PDF só-imagem exige OCR/inspeção; não inventar texto. Abrir nova sessão do Codex após alterar `.codex/agents`.

Testes:

```powershell
uv --cache-dir C:\davi_sousa_o_mestre\.tmp_uv_cache run --with pymupdf --with jsonschema python -m unittest discover -s guia_do_pas/simulados_ssa_upe/tests/ssa_auditor -v
```
