# Contrato de entrada e saída

## Item

Preparar JSON compatível com `../../../esquemas/item_entrada.schema.json`. Exemplo mínimo:

```json
{
  "item_id": "SIM1-Q01",
  "localizacao": "dia 1, posição 1",
  "fase": "SSA1",
  "area": "linguagens",
  "valido": true,
  "dimensoes": {
    "dominio_conteudo": 1,
    "operacao_cognitiva": 1,
    "etapas_dependentes": 0,
    "informacao_representacao": 1,
    "discriminacao_distratores": 1
  },
  "ruidos": [],
  "comparadores": [],
  "espelho": null,
  "justificativa": "Evidência verificável da solução."
}
```

Executar `python scripts/calibrar.py item --entrada item.json --saida resultado.json`. O wrapper localiza o modelo padrão do subprojeto. O resultado segue `../../../esquemas/resultado_item.schema.json`.

## Prova

Usar:

```json
{
  "prova_id": "SSA1-SIM1",
  "itens": [],
  "resultados_ssa": {
    "geral": null,
    "por_area": {}
  }
}
```

Cada elemento de `itens` segue o contrato de item. Valores agregados são proporções entre 0 e 1. Se houver `por_area`, essas restrições são aplicadas e `geral` fica como diagnóstico.

Executar `python scripts/calibrar.py prova --entrada prova.json --saida relatorio.json`.

## Dados observados

Importar respostas em CSV longo com `aplicacao_id,usuario_anonimo_id,item_id,resposta,status`.

Fornecer gabarito separado com `item_id,gabarito`. O agregador rejeita cabeçalhos de identificação pessoal e produz taxa, intervalo de Wilson, omissão, alternativas e correlação item-total sem conservar linhas individuais.
