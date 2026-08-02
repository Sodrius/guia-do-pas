# Fontes permanentes do braço direito revisor

## Princípio

Usar este arquivo como agenda de fontes, não como fotografia dos dados. IDs e caminhos são persistentes; abas, linhas, contagens e versões podem mudar. Conferir metadados e cabeçalhos a cada novo ciclo e informar a data de acesso no parecer.

## Planilhas conectadas

### Planilha mestra do projeto

- **Nome observado:** `control_ssa_1_e_2`
- **ID:** `1IeLJDazRVPkYHb1XANgMJugD58VOIpVlYzTgUqqRu1I`
- **URL:** https://docs.google.com/spreadsheets/d/1IeLJDazRVPkYHb1XANgMJugD58VOIpVlYzTgUqqRu1I/edit
- **Abas observadas:** `ITENS` (`gid=1200136001`), `PESSOAS` (`gid=311229031`) e `PLANEJAMENTO` (`gid=1707222026`).
- **Uso:** intenção editorial, IDs, espelhos, conteúdo planejado, ideias, habilidades, responsáveis, estado e planejamento do simulado.
- **Regra:** localizar itens pelo ID; o conteúdo real da questão prevalece sobre rótulo planejado para revisão. Preservar dados manuais e pedir aprovação antes de escrever.

### Matriz organizada

- **Nome observado:** `SSA_UPE_Conteudos`
- **ID:** `1kOMuufMz5A-RK3yeTtNpbL9YzInCihXFcT_H0iQUdDw`
- **URL:** https://docs.google.com/spreadsheets/d/1kOMuufMz5A-RK3yeTtNpbL9YzInCihXFcT_H0iQUdDw/edit
- **Abas observadas:** `Resumo` (`gid=700876836`), `SSA 1` (`gid=392713872`), `SSA 2` (`gid=1540169864`) e `SSA 3` (`gid=2093926845`).
- **Uso:** localizar objeto de conhecimento, capítulo e habilidades por fase.
- **Regra:** esta planilha organiza a matriz; quando houver dúvida de redação, vigência ou escopo, conferir o manual/programa oficial da UPE. Não atribuir todas as competências amplas da linha ao item.

### Raio-X histórico

- **ID:** `1h1xVeckfZYWmGXDuSuTTxkQ3KSTp2LbqMKtWgWHx7rc`
- **URL:** https://docs.google.com/spreadsheets/d/1h1xVeckfZYWmGXDuSuTTxkQ3KSTp2LbqMKtWgWHx7rc/edit?gid=743218440#gid=743218440
- **Aba observada:** `Supabase Snippet Provas e itens com conteúdo e hierarquia (2)` (`gid=743218440`).
- **Campos observados:** processo, prova, ano, número do item, matéria, frente e conteúdo.
- **Uso:** localizar recorrência, mudanças de regime e candidatos a comparadores.
- **Regra:** o raio-X não substitui a leitura do item original, não prova habilidade e não corrige a matriz. Aplicar as exclusões e ressalvas vigentes em `../../../docs/PLANEJAMENTO_BASEADO_EM_DADOS.md`.

## Corpus e rastreabilidade locais

- **Provas organizadas:** `../../../corpus/provas_oficiais/`
- **Índice e lacunas:** `../../../corpus/provas_oficiais/INDICE.md`
- **Originais imutáveis:** `../../../corpus/raw/ssa_upe/`
- **Derivados e itens segmentados:** `../../../corpus/processed/ssa_upe/`
- **Manifesto das provas:** `../../../research/manifesto_provas_oficiais.csv`
- **Catálogo de fontes, URLs e hashes:** `../../../research/fontes.csv`
- **Inventário SSA 1:** `../../../research/INVENTARIO_HISTORICO_SSA1.md`
- **Programa SSA 1 do processo 2026:** `../../../research/CONTEUDOS_PROGRAMATICOS_SSA1_PROCESSO_2026.md`
- **Estudo geral SSA 1:** `../../../analysis/ESTUDO_GERAL_SSA1_2017_2026.md`

Ler provas e gabaritos no conjunto organizado. Usar `raw` para auditoria da origem, nunca para escrita. Quando houver lacuna conhecida no índice, não fingir cobertura completa.

## Métodos e memória editorial

- `../../../../estrutura_provas/docs/METODO_ESPELHO.md`: função do espelho e originalidade.
- `../../../../estrutura_provas/docs/CHECKLIST_DE_REVISAO.md`: dimensões obrigatórias.
- `../../../docs/GUIA_DE_ESTILO_SSA_UPE.md`: hipóteses de estilo baseadas no corpus.
- `../../../docs/BANCO_DE_ERROS_RECORRENTES.md`: defeitos já observados pelo coordenador.
- `../../../docs/PLANEJAMENTO_BASEADO_EM_DADOS.md`: matriz, raio-X, frequência e exclusões.
- `../../../docs/DECISOES.md`: decisões permanentes do projeto.

Consultar apenas os arquivos pertinentes ao trabalho, mas sempre ler `DECISOES.md` quando a revisão puder alterar método, planilha ou padrão durável.

## Hierarquia em caso de conflito

1. Documento oficial vigente da UPE para programa, regras, prova, gabarito e resposta a recurso.
2. Cópia local verificada do documento oficial.
3. Matriz organizada para localização e operação cotidiana.
4. Planilha mestra para intenção editorial e estado do projeto.
5. Raio-X para classificação histórica e busca.
6. Inferência do agente, sempre rotulada e sujeita a validação.

Para conteúdo real de um item autoral, prevalece a leitura do arquivo mais recente identificado por versão. Para decisão editorial, prevalece a manifestação atual do coordenador.

## Roteamento rápido

- **Revisar um item:** linha da planilha mestra → matriz da fase → espelho → comparadores oficiais → recursos, se pertinentes.
- **Reescrever:** fontes da revisão → método de espelho → corpus comparável → matriz e equilíbrio do caderno.
- **Auditar caderno:** todas as linhas do simulado → matriz → raio-X → provas originais → planejamento.
- **Mapear habilidades:** item resolvido → matriz da fase → `mapeamento_habilidades_planilha.md` → prévia de escrita.
- **Avaliar recurso:** item e arquivo final → fontes citadas → respostas oficiais a recursos comparáveis.

Se uma planilha estiver inacessível, usar as fontes locais disponíveis, declarar a limitação e não apresentar dado possivelmente desatualizado como atual.
