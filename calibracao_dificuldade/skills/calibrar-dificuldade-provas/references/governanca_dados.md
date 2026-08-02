# Governança de dados

## Proveniência obrigatória

Registrar em toda fonte ou tabela: instituição, edição, fase, aplicação, área, URL ou referência local, data de acesso, fórmula de pontuação e confiança. Registrar SHA-256 para arquivo bruto baixado; não inventar checksum quando o arquivo não estiver presente.

## Arquivos volumosos e sensíveis

Manter ZIPs do ENEM, listões de trabalho, provas autorais sem local canônico e respostas individuais fora do Git. Versionar somente URLs, checksums, esquemas, agregados, modelos e relatórios reproduzíveis.

## Listões SSA

Processar o arquivo somente em memória e publicar quantidade válida, média, mediana, desvio, percentis, zeros, ausências e regras de inclusão. Não copiar nome nem qualquer coluna identificadora para o resultado.

## Respostas do Guia do PAS

Exigir código anônimo estável entre aplicações. Rejeitar nome, e-mail, CPF, telefone, endereço, matrícula, IP e equivalentes. Detectar duplicidade por `aplicacao_id + usuario_anonimo_id + item_id`.

Tratar `ausente` e `anulada` fora do denominador de acerto; tratar `omitida` no denominador de presença e na taxa de omissão, não como alternativa. Calcular correlação item-total com total excluindo o próprio item.

Usar participantes presentes em mais de uma aplicação para estimar a diferença média de desempenho entre provas. Tratar essa equalização como camada comparativa; manter taxa de acerto, omissão, distratores e correlação item-total como leitura principal.

Avaliar previsões congeladas com `../../../scripts/avaliar_previsoes.py`. Exigir versão, data de congelamento e baseline por área; o script nunca reescreve o arquivo histórico.

## Mudanças de regime

Não misturar edições com fórmula, formato, quantidade de itens ou regra de ausência diferentes sem estrato explícito. Resultados agregados SSA restringem a prova ou o bloco, não itens isolados.
