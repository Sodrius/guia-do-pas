# Calibração de dificuldade

Subprojeto permanente para estimar e, quando houver dados suficientes, calibrar a dificuldade de itens e provas. O foco inicial é o SSA 1; o ENEM funciona como ponte psicométrica, não como prova equivalente.

## Estado da primeira versão

- Selo operacional: `proxy SSA`.
- Percentuais sem respostas locais: `estimativa provisória`.
- Calibração ENEM: ainda não validada; os microdados de 2022–2025 estão catalogados, mas não são versionados nem baixados automaticamente.
- Espelhos prioritários: processos SSA 2025 e 2026, referenciados em seus locais canônicos.
- Dados individuais: nunca entram no Git. Somente esquemas, agregados sem identificação, modelos e relatórios reproduzíveis são versionados.

## Estrutura

- `manifestos/`: fontes, caminhos canônicos e versões.
- `dados/brutos/enem/`: ZIPs/microdados locais, ignorados pelo Git.
- `dados/processados/enem/itens/`: métricas clássicas por item.
- `dados/processados/ssa/resultados_agregados/`: estatísticas sem nomes.
- `dados/provas_autorais_sem_canonico/`: área transitória, ignorada pelo Git.
- `dados/respostas_anonimas/individuais/`: respostas em formato longo, ignoradas pelo Git.
- `dados/respostas_anonimas/agregados/`: métricas publicáveis por item.
- `modelos/`, `relatorios/`, `esquemas/`, `scripts/` e `tests/`: artefatos reproduzíveis.
- `skills/calibrar-dificuldade-provas/`: interface independente para o agente.

## Fluxo mínimo

1. Validar a estrutura com `python scripts/validar_projeto.py`.
2. Ingerir o ZIP oficial do Inep com `python scripts/ingerir_microdados_enem.py`, que produz os CSVs do contrato, e então processar com `python scripts/processar_enem_normalizado.py`. Para ter também o enunciado, rodar `python scripts/vincular_texto_dos_itens.py` por dia de prova e unir tudo com `python scripts/montar_corpus_enem.py`.
3. Treinar por área, retendo uma edição inteira, com `python scripts/treinar_modelo.py`.
4. Calibrar com `python scripts/calibrar.py item` ou `python scripts/calibrar.py prova`.
5. Quando houver aplicação, agregar respostas e avaliar as previsões congeladas com `python scripts/avaliar_previsoes.py`.

Durante o desenvolvimento do estimador, `python scripts/avaliar_benchmark_enem.py` mede previsões contra a taxa de acerto observada no ENEM (Spearman, RMSE, viés e calibração por faixa, sempre contra o baseline da área). É diagnóstico: não altera selo nem promove modelo, papel que continua sendo de `avaliar_previsoes.py` sobre uma aplicação real.

## Uso do ENEM como banco de aferição

O ENEM entra aqui porque tem taxa de acerto observada em escala nacional, não porque se pareça com o SSA.

Estado em 2026-07-25: a edição de 2024 está ingerida e processada em `dados/processados/enem/itens/`. São 187 itens com pelo menos mil respostas, sobre 12,3 milhões de respostas de 4,3 milhões de participantes. O resumo e a checagem de coerência saem de `python scripts/resumir_itens_enem.py`.

Duas verificações independentes sustentam esses números, e ambas devem ser refeitas a cada nova edição ingerida:

- O gabarito reconstruído a partir do mapa bate com o `TX_GABARITO` oficial em 1928 posições conferidas, sem divergência. Isso valida a cadeia posição→item→gabarito.
- A taxa de acerto empírica tem correlação de Spearman de -0,86 com o `tri_b` oficial do Inep, que é estimado por outro caminho. Correlação fraca aqui denunciaria desalinhamento.

O baseline a bater, medido nesses itens, é o erro absoluto médio de quem simplesmente prevê a média da área: 0,075 em matemática, 0,090 em natureza, 0,113 em humanas e 0,158 em linguagens. Matemática é o caso mais duro, porque os itens variam pouco entre si.

### Enunciado dos itens

Os microdados não trazem o texto das questões, e os PDFs de prova não trazem o `CO_ITEM`. A ponte entre os dois é a posição impressa, que corresponde ao `CO_POSICAO` oficial. O caderno é identificado por casamento de gabarito contra a sequência reconstruída de cada `CO_PROVA`, nunca pelo nome do arquivo, e o script para quando nenhum caderno bate em vez de adivinhar. Foi essa conferência que revelou que `TP_LINGUA` 0 é inglês e 1 é espanhol, e não o contrário.

O corpus de 2024 está em `dados/processados/enem/itens/enem_2024_corpus.json`: 184 itens com enunciado, alternativas, taxa de acerto observada e parâmetros TRI oficiais.

Limite conhecido e medido: 28 desses itens dependem de imagem, gráfico ou partitura, e em 17 deles as próprias alternativas são figuras, o que deixa o texto extraído praticamente vazio. Todos carregam a marca `provavel_dependencia_de_imagem`. Um estimador que só leia texto precisa tratá-los à parte, ou vai ser medido contra itens que ninguém conseguiria julgar sem ver a figura.

Três cuidados registrados:

- A taxa nacional bruta mistura treineiro, quem foi só a um dos dias e quem chutou a prova inteira. `--faixa-nota` na ingestão restringe os participantes a uma faixa de proficiência da própria área, o que aproxima a taxa do público que interessa. A partir de 2024 o Inep separou `PARTICIPANTES` de `RESULTADOS` sem chave comum, então `IN_TREINEIRO` não pode mais ser cruzado com as respostas: a faixa de nota é o único filtro de população disponível.
- A separação treino/validação/teste é por edição inteira, nunca por item sorteado: itens da mesma prova compartilham contexto e vazariam.
- O baseline honesto é a média da área. Previsão que não bate esse baseline não tem valor prático, por melhor que seja a correlação.

Os formatos completos estão em `esquemas/` e na skill. Executar `python -m unittest discover -s tests -v` para verificar o núcleo determinístico.

O contrato de preparação dos arquivos oficiais está em `manifestos/contrato_normalizacao_enem.md`. O estado dos critérios empíricos fica registrado em `relatorios/status_validacao_v0.1.0.json`; testes sintéticos não promovem o modelo.
