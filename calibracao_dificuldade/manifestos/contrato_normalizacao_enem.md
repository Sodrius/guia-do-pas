# Contrato de normalização ENEM

O processador não adivinha a organização interna de uma edição. Antes de calcular métricas, transformar os arquivos oficiais em dois CSVs auditáveis.

## Respostas por participante e área

Colunas:

`participante_id,edicao,area,caderno,respostas,status`

`respostas` preserva a ordem de posições do caderno. Usar `.` ou `*` para omissão; não remover caracteres internos. Linhas sem presença válida são ignoradas, mas contabilizadas na auditoria.

## Mapa de cadernos

Colunas:

`edicao,area,caderno,posicao,item_id,gabarito`

Cada combinação de edição, área, caderno e posição deve ser única; posições devem ser contíguas. Um mesmo item em cadernos diferentes deve conservar gabarito compatível.

## Amostra de conferência

Usar as mesmas seis colunas do mapa e conferir manualmente exemplos do PDF e do gabarito em todas as quatro áreas. Passar o arquivo em `--verificar-amostras`. O processador recusa cobertura parcial ou divergência.

## Metadados opcionais por item

Chaves obrigatórias: `edicao,item_id`. Campos reconhecidos:

`aplicacao,tri_a,tri_b,tri_c,conteudo,operacao_cognitiva,caracteristicas_estruturais,comparavel_ssa1,rubric_score`

Não preencher parâmetro TRI ausente. Registrar o procedimento de correspondência ao programa do SSA 1 fora da tabela e submeter classificações automáticas a amostra humana.
