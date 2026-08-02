# Como montamos um simulado SSA/UPE

Este é o padrão reutilizável aprendido com as planilhas SSA1, SSA2 e SSA3.

## 1. Fontes e precedência

1. O Manual do Candidato vigente define o universo permitido e a nomenclatura da
   coluna `Conteúdo planejado`.
2. O Raio-X e as provas oficiais recentes definem os assuntos frequentes e a
   estrutura do espelho.
3. Provas mais antigas mostram a rotação e a cauda de tópicos que continuam
   possíveis, mesmo quando não aparecem nos dois processos mais recentes.
4. Um conteúdo frequente nunca autoriza manter assunto ausente do manual vigente.

O gerador deve falhar se encontrar um rótulo registrado em `NAO_ENCONTRADOS` no
catálogo do manual. A correção é trocar a encomenda por tópico vigente da mesma
área, não apenas maquiar o nome.

## 2. Distribuição editorial

Cada ciclo combina três camadas:

- âncoras frequentes, para a prova continuar reconhecível;
- rotação de assuntos que aparecem com regularidade menor;
- uma parcela pequena de cauda rara, desde que o tópico esteja no manual e tenha
  precedente em prova oficial ou pertença claramente à matriz vigente.

Não transformar o Raio-X em ranking dos únicos assuntos permitidos. Conferir a
distribuição por matéria e nas duas versões juntas, evitando que V1 e V2 sejam
duas cópias temáticas da mesma prova.

## 3. Leve sugestão

A coluna fica vazia por padrão. Preencher somente para:

- separar âncoras ou obras repetidas com risco real de colisão;
- garantir uma escolha editorial indispensável, como a cota de Pernambuco;
- esclarecer excepcionalmente a função de um suporte compartilhado.

Formato: uma frase curta, como `Cobrar pilhas e diferença de potencial.` A frase
delimita o tópico, mas deixa o elaborador criar uma abordagem nova, com raciocínio
de vestibular e sem reproduzir o recorte do item-espelho.

Quando houver blocos compartilhados, usar por prova um trio consecutivo e, logo
depois, um par com um segundo texto. Registrar o bloco somente no primeiro item:
`Bloco de 3: um texto-base para Q18I–Q20I.` e `Bloco de 2: novo texto-base para
Q21I–Q22I.`

## 4. Recursos e métricas

- `Média de palavras por alternativa` é calculada apenas quando as cinco
  alternativas foram identificadas com segurança; caso contrário, fica vazia.
- `Imagem?`: `FALSE` para zero, `TRUE` para uma e o número exato para duas ou mais.
- A auditoria destaca explicitamente moldes com três ou mais imagens.
- A linha da fonte não entra na contagem de palavras.

## 5. Revisão e pagamentos

O bloco de revisão fica na aba `PESSOAS`, abaixo do bloco de criação. O padrão é:

- 10 vagas iniciais de revisores;
- valor por etapa configurável por pessoa;
- 12 caixas, correspondentes a 6 versões × 2 dias;
- contagem automática de etapas e total automático por revisor;
- linha de totais após a décima vaga.

Ao gerar uma nova planilha, preservar fórmulas, validações, formatos e linhas
vazias utilizáveis — não apenas copiar os valores visíveis.

## 6. Verificação mínima antes da entrega

1. Nenhum conteúdo fora do manual vigente.
2. Mistura deliberada de âncora, rotação e cauda rara.
3. Sugestões em minoria clara e todas curtas.
4. Contagem de imagens e médias de alternativas verificadas.
5. Fórmulas de pagamento e novas linhas de revisores testadas.
6. Releitura das faixas alteradas na planilha de controle e na de pagamentos.
