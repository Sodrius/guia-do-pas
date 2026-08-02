# Registro de decisões

## 2026-08-01 — Hierarquia entre espelho, raio-x, matriz e conteúdo no SSA 3

- **Regra:** o espelho dita a matéria, a posição e os recursos estruturais; não dita o conteúdo. A matriz oficial define os conteúdos válidos e o raio-x longitudinal orienta prioridade e frequência.
- **Aplicação conservadora:** o par SSA3V1/V2 preserva 191 dos 202 conteúdos objetivos já planejados. Onze posições foram ajustadas para aliviar os maiores picos, compatibilizar obras ou acomodar quatro trocas explícitas de Sociologia por História.
- **Proximidade com o espelho:** tendências recentes continuam representadas, mas uma concentração de uma ou duas edições não é tratada automaticamente como padrão decenal.
- **Sugestões:** cada orientação deve indicar uma operação ou recorte compatível com o conteúdo; contexto regional não autoriza mudar o objeto cobrado.
- **Trava:** `pipeline_por_espelho.py` compara toda matéria com o raio-x do espelho, aceita somente as quatro exceções editoriais registradas e reprova concentrações acima dos limites conservadores por prova.

## 2026-07-28 — Auditoria cega e adversarial de semelhança SSA

- **Decisão:** criar a Skill `ssa-auditor` como camada distinta da revisão editorial existente. O sistema mede distinguibilidade após cegamento, pareamento, rodadas independentes, controles e análise estatística; checklist aparece somente no diagnóstico posterior.
- **Integração:** fonte versionada em `skills/ssa-auditor`, implantação detectável em `.agents/skills/ssa-auditor`, pipeline em `tools/ssa_auditor` e agentes estreitos/read-only em `.codex/agents`.
- **Corpus:** preservar `corpus/provas_oficiais`; splits são derivados e agrupados por prova/ano, com teste oculto e gabaritos separados.
- **Limite:** o proxy local mantém o pipeline testável, mas não sustenta conclusão substantiva sem julgadores Codex, controles aprovados e corpus estruturado.
- **Procedência:** o auditor distingue oficial de autoral e não tenta inferir uso de ferramentas de geração de texto.

## 2026-07-23 — Calibração de dificuldade como subprojeto independente

- **Decisão:** manter modelos, dados processados, esquemas e a skill `calibrar-dificuldade-provas` em `../calibracao_dificuldade/`; o revisor SSA delega a ela toda classificação de dificuldade.
- **Dados:** provas SSA e simulados permanecem canônicos no subprojeto SSA e são referenciados por manifesto. ZIPs ENEM, listões de trabalho, provas autorais transitórias e respostas individuais ficam fora do Git.
- **Método inicial:** cinco dimensões editoriais, comparação com três a seis itens oficiais, conversão monotônica baseada em itens ENEM comparáveis e restrição SSA apenas no nível agregado.
- **Rotulagem:** sem respostas locais, percentual é `estimativa provisória` e o selo é `proxy SSA`; item inválido é `não classificável`.
- **Validação ENEM:** reter uma edição inteira e exigir MAE de até 15 pontos percentuais e Spearman de pelo menos 0,50 antes de usar `calibração ENEM validada`.
- **Validação local:** preservar previsões pré-aplicação; usar `calibrado no Guia do PAS` somente após mais de 200 respondentes, MAE de até 12 pontos percentuais e superação dos baselines por área.
- **Privacidade:** listões geram apenas agregados sem nomes; respostas exigem código anônimo estável e rejeitam identificadores pessoais.

## 2026-07-20 — Raiz e escopo

- **Decisão:** usar `guia_do_pas/simulados_ssa_upe` como raiz da operação SSA/UPE.
- **Motivo:** separar o trabalho do cursinho de projetos independentes e distinguir infraestrutura permanente de cada simulado.
- **Responsável:** coordenador do projeto.
- **Impacto:** `NEBLI` permanece fora do escopo; todos os novos artefatos SSA/UPE ficam nesta raiz.
- **Revisão futura:** apenas se houver reorganização geral dos projetos do Guia do PAS.

## 2026-07-22 — Separação entre infraestrutura geral e operação SSA/UPE

- **Decisão:** manter em `guia_do_pas/estrutura_provas` os métodos, fluxos e modelos aplicáveis a diferentes provas; manter em `simulados_ssa_upe` apenas corpus, decisões, configurações, análises e automações específicas do SSA/UPE.
- **Motivo:** permitir o reaproveitamento da estrutura editorial sem transformar o subprojeto SSA em fonte de verdade para outras bancas.
- **Impacto:** referências ao método de espelho, fluxo, checklist, recrutamento e templates neutros passam a apontar para `../estrutura_provas/`.
- **Revisão futura:** especializações novas permanecem no subprojeto; só sobem para a camada compartilhada quando forem realmente independentes de banca.

## 2026-07-20 — Fases

- **Decisão:** a infraestrutura contemplará SSA 1, SSA 2 e SSA 3; os dois simulados imediatos serão SSA 1.
- **Motivo:** atender a demanda atual sem criar estrutura descartável.
- **Impacto:** coleta inicial e modelos priorizam SSA 1, mantendo campos obrigatórios de fase e edição.
- **Revisão futura:** não prevista para o escopo geral; cada simulado registra sua fase.

## 2026-07-20 — Prazos

- **Decisão:** priorizar velocidade e marcos operacionais, sem data final fixa nesta fase.
- **Motivo:** a necessidade imediata é compreender o trabalho, recrutar elaboradores e distribuir demandas.
- **Impacto:** revisões ocorrerão continuamente e prazos de elaboradores serão definidos na matriz de cada simulado.
- **Revisão futura:** quando datas comerciais/editoriais forem definidas.

## 2026-07-20 — Espelhos dos dois primeiros simulados

> **Decisão superada:** o processo 2024 foi substituído pelo processo 2026 como espelho do Simulado 2.

- **Decisão:** o Simulado 1 do SSA 1 usa como espelho a prova do processo 2025; o Simulado 2 usa a prova do processo 2024.
- **Motivo:** manter uma correspondência explícita, item a item, entre cada simulado autoral e a edição oficial de referência.
- **Responsável:** coordenador do projeto.
- **Impacto:** as 90 linhas de cada simulado na planilha operacional já registram edição, dia e número da questão-espelho.
- **Revisão futura:** somente se o coordenador substituir formalmente alguma das provas de referência.

## 2026-07-20 — Atualização do espelho do Simulado 2

- **Decisão:** manter o processo 2025 como espelho do Simulado 1 e usar o processo 2026 como espelho do Simulado 2.
- **Motivo:** decisão operacional do coordenador para os dois cadernos atuais.
- **Responsável:** coordenador do projeto.
- **Impacto:** IDs passam a `SIM1-QNN` e `SIM2-QNN`; o corpus processado e a planilha devem vincular os 90 itens de 2025 e os 90 de 2026.
- **Revisão futura:** apenas mediante nova decisão formal do coordenador.

## 2026-07-20 — Controle simplificado e remuneração

- **Decisão:** manter uma planilha curta, com identificação item a item do espelho, criadores identificados por número e conclusão marcada por checkbox.
- **Motivo:** permitir distribuição e acompanhamento rápidos, sem burocracia desnecessária durante o recrutamento e a produção.
- **Responsável:** coordenador do projeto.
- **Impacto:** cada item marcado como feito gera automaticamente R$ 30 para o criador; obra ou imagem não altera o valor.
- **Revisão futura:** valor e campos poderão ser alterados se o modelo de remuneração ou o fluxo de revisão mudar.

## 2026-07-20 — Identificação visual e nomes duráveis

- **Decisão:** usar IDs curtos (`SIM1-Q01` e `SIM2-Q01`), dispensar uma coluna separada de simulado e nomear prints no padrão `NN_materia_ssaFase_ANO.png`.
- **Motivo:** facilitar busca, leitura e uso recorrente no Google Planilhas e no Google Drive.
- **Impacto:** amarelo indica entrada manual, verde indica checkbox e azul/cinza indica referência ou cálculo que não deve ser alterado.
- **Revisão futura:** manter a convenção para novos simulados, fases e edições; alterar apenas por migração registrada.

## 2026-07-21 — Banco de erros recorrentes a partir de áudios de correção

- **Decisão:** os áudios em que o coordenador corrige itens em voz alta passam a ser transformados em tópicos de um banco geral de erros recorrentes, organizado por categoria (não por elaborador).
- **Motivo:** permitir reenviar um tópico já registrado quando um elaborador repetir um erro, em vez de reexplicar do zero a cada ocorrência.
- **Responsável:** coordenador do projeto.
- **Impacto:** processo geral documentado em `../estrutura_provas/docs/PROCESSO_AUDIO_ERROS_RECORRENTES.md`; banco SSA vivo em `docs/BANCO_DE_ERROS_RECORRENTES.md`, com categorias herdadas de `../estrutura_provas/docs/CHECKLIST_DE_REVISAO.md`. Cada tópico guarda origem (item/elaborador) como metadado de auditoria, mesmo sem separar o banco por pessoa.
- **Revisão futura:** se o volume de tópicos por categoria crescer muito, avaliar separar em arquivos por categoria ou migrar para planilha.

## 2026-07-22 — Governança das planilhas e método reutilizável

- **Decisão:** nenhuma escrita em planilha conectada será feita sem apresentação prévia do escopo e aprovação explícita do coordenador.
- **Motivo:** a planilha é instrumento editorial vivo; mudanças precisam ser discutidas antes de afetar o trabalho em andamento.
- **Decisão:** estruturas de planejamento, cruzamento da matriz, Raio X, gráficos e processo de montagem devem ser documentadas e reproduzíveis para simulados futuros.
- **Impacto:** arquitetura registrada em `docs/PLANEJAMENTO_BASEADO_EM_DADOS.md`; implementações futuras devem preservar dados manuais e registrar origem e atualização das bases.
- **Revisão futura:** ajustar o desenho depois do primeiro uso do painel em um simulado real.

A coluna separada `Simulado` foi removida por redundância: o ID curto já identifica o simulado e o número do item.

O pagamento deixou de ser controlado item a item. Cada pessoa possui um fechamento separado para o Simulado 1 e o Simulado 2, com checkbox de pagamento integral na aba `PESSOAS`.

O valor-base permanece em R$ 30 por item concluído. A aba `PESSOAS` também registra se haverá bônus e calcula os cenários de 12% ou 25% sobre o total-base.

## 2026-07-20 — Uma aba por simulado e padrão visual

- **Decisão:** cada simulado passa a ter sua própria aba (`SIMULADO 1`, `SIMULADO 2`), com 90 itens cada; a aba `PESSOAS` continua única e soma o pagamento das duas. A ordem das colunas de itens foi definida pelo coordenador: bloco de referência, `Gabarito`, `Nº do criador`, `Criador`, `Feito`, `Revisado`, `R$`, `Arquivo`, `Observações`.
- **Motivo:** separar visualmente os simulados é mais claro do que diferenciá-los por cor numa aba única; a nova ordem agrupa o fluxo de trabalho do item.
- **Impacto:** as fórmulas de pagamento em `PESSOAS` cruzam as duas abas (`COUNTIFS` por `SIMULADO 1`/`SIMULADO 2`). O nome do criador aparece automaticamente ao digitar o número (`VLOOKUP`), e os números são inteiros (sem `.0`) para o casamento funcionar.
- **Cores da linha:** verde ao marcar `Feito`, roxa ao marcar `Revisado` (roxo vence verde). Amarelo sinaliza "falta atribuir criador".
- **Totais:** a linha `TOTAIS` em `PESSOAS` soma o total geral a pagar e o saldo devido.
- **Padrão registrado:** o padrão visual completo (cores, bordas por estilo de tabela, larguras, formatação condicional) está em `docs/PADRAO_VISUAL_PLANILHA.md`, referenciado no `AGENTS.md` raiz para reuso em planilhas futuras.
- **Revisão futura:** manter a convenção; alterar apenas por decisão registrada.

## 2026-07-22 — Conjunto organizado de provas oficiais (corpus/provas_oficiais)

- **Decisão:** criar `corpus/provas_oficiais/SSA{1,2,3}/{ano}/` como conjunto curado, limpo e sem redundância das provas oficiais, para leitura/upload no Google. Nomes padronizados: `SSA{fase}_{ano}_Prova_Dia{n}.pdf`, `SSA{fase}_{ano}_Gabarito_Dia{n}.pdf`, `SSA{fase}_{ano}_Manual.pdf`. Um caderno e um gabarito (definitivo quando disponível; preliminar como fallback) por fase/ano/dia; manual do candidato quando existe.
- **Ano = "processo" da UPE** (a prova é aplicada em dez. do ano anterior), mantendo a convenção de `corpus/raw`.
- **Fonte:** `corpus/raw` (cópia quando já íntegro) + downloads oficiais a partir de `research/links_ssa{1,2,3}_descobertos.tsv` e `research/fontes.csv`. `raw` permanece intocado (regra 7).
- **Script:** `scripts/montar_provas_oficiais.ps1` (`-PlanOnly` mostra plano+lacunas; `-Filter` roda subconjunto). Valida cada PDF (%PDF + %%EOF), com retry. Gera `corpus/provas_oficiais/INDICE.md`, `research/manifesto_provas_oficiais.csv` e `research/log_provas_oficiais.txt`.
- **Lacunas conhecidas (reais):** manuais próprios de SSA2/SSA3 só existem em 2020 e 2021; nos demais anos a UPE publicou um manual único do programa (arquivado no SSA1). Não são inventados.
- **Revisão futura:** ao surgir novo processo, rodar o script novamente; itens já válidos são pulados.

## 2026-07-22 — Revisão de “cara de SSA” por comparação de corpus

- **Decisão:** o revisor não atribui aderência ao SSA por soma de regras ou marcas superficiais. Antes do parecer, lê itens oficiais no original e constrói uma amostra comparativa de várias edições e áreas.
- **Amostra por item:** 8 a 12 comparadores; 4 a 6 da mesma disciplina em pelo menos três edições, 2 a 4 de outras duas áreas com operação semelhante e 1 ou 2 contraexemplos oficiais.
- **Calibração ampla:** quando a base estiver ausente ou desatualizada, ler cadernos de pelo menos quatro processos, com edições recentes e antigas e os dois dias quando disponíveis.
- **Saída:** classificar como `compatível`, `plausível com ressalvas`, `genérico`, `superajustado` ou `divergente`, sempre citando os comparadores e descrevendo a experiência de resolução compartilhada.
- **Implementação:** skill `skills/revisar-questoes-ssa`, especialmente `references/leitura_comparativa_corpus.md`.
- **Extensão:** o parecer também compara o tamanho com questões reais do mesmo conteúdo em tipos diferentes. Medir separadamente estímulo, comando, alternativas, elementos visuais e etapas; não adotar limite universal de palavras. Procedimento em `references/calibracao_extensao.md`.
- **Reescritas:** quando o item for `genérico`, `superajustado`, `divergente`, exigir substituição ou precisar de reconstrução estrutural, entregar cinco versões completas e realmente diferentes para escolha do coordenador. Não acionar por correção local. Procedimento em `references/cinco_reescritas.md`.

## 2026-07-22 — Planejamento enxuto e orientado a decisão

- **Decisão:** a aba de planejamento deve abrir diretamente na tabela de conteúdos e manter apenas visualizações que alterem uma decisão editorial.
- **Padrão:** título e ressalvas em três linhas; tabela filtrável a partir da linha 4; colunas técnicas, histórico detalhado e bases de gráfico ocultos, mas preservados; recomendações concretas abaixo da tabela.
- **Gráficos:** manter somente o comparativo entre quantidade planejada e média recente por componente. Gráficos de cobertura, dispersão e recorrência foram removidos por acrescentarem leitura sem indicar ação clara.
- **Impacto:** novos simulados devem priorizar lacuna, concentração, item candidato e evidência, evitando painéis decorativos e indicadores redundantes.

## 2026-07-22 — Frequência histórica somente com correspondência direta

- **Decisão:** nenhum rótulo do Raio X será forçado para um capítulo da matriz apenas para obter cobertura total.
- **Estados do cruzamento:** `direto`, `parcial` e `fora da matriz atual`. Somente `direto` entra nas frequências por capítulo e por ano.
- **Auditoria inicial:** 952 registros válidos do SSA 1 = 780 diretos, 72 parciais e 100 fora da matriz atual; 38 registros anômalos continuam excluídos.
- **SIM1:** 76 posições diretas, 11 parciais e 3 fora da matriz consultada. Detalhes em `analysis/AUDITORIA_CRUZAMENTO_PLANEJAMENTO_2026-07-22.md`.
- **Motivo:** impedir que conteúdos antigos, rótulos amplos ou classificações incompletas produzam falsa recorrência e decisões erradas de espelho.

## 2026-07-22 — Gerador reutilizável da aba PLANEJAMENTO

- **Decisão de arquitetura:** usar configuração + fotografias das fontes + dicionário de cruzamento + log, acionados por Apps Script, em vez de remontar a aba ou espalhar `IMPORTRANGE` a cada simulado.
- **Uso futuro:** para um novo SSA 1, cadastrar prefixo/aba de itens e executar o menu; SSA 2 e SSA 3 exigem validar um dicionário próprio na primeira utilização.
- **Segurança:** não publicar se houver rótulo novo, contagem inconsistente ou perda de campo manual. Preservar decisões por ID.
- **Especificação:** `docs/RECRIAR_PLANEJAMENTO_SSA.md`.

## 2026-07-22 — Risco de recurso na revisão de itens

- **Decisão:** todo parecer do agente revisor separa `chance de contestação` de `força técnica do recurso`; não usa percentual sem denominador histórico confiável.
- **Teste obrigatório:** formular a melhor tese do candidato, tentar indeferi-la apenas com o item publicado e fontes adequadas e indicar elemento vulnerável, possível resposta da banca, desfecho e correção preventiva.
- **Escala:** contestação `baixa/média/alta`; força técnica `baixa/média/alta/crítica`. Força alta ou crítica bloqueia aprovação até a eliminação do fundamento.
- **Calibração:** usar respostas oficiais a recursos de várias edições e áreas, distinguindo manutenção, mudança de gabarito e anulação; não inferir o motivo apenas da comparação entre gabaritos.
- **Implementação:** `skills/revisar-questoes-ssa/references/risco_de_recurso.md` e seção própria no formato do parecer.

## 2026-07-22 — Auditoria integral do caderno contra matriz e histórico

- **Decisão:** ao receber uma prova inteira, o agente lê e classifica todas as posições, reconcilia o total lógico e cruza o conteúdo efetivamente cobrado com matriz vigente, planejamento, espelho, raio-X e provas oficiais.
- **Estados:** `direto`, `parcial`, `fora da matriz atual` e `não classificado`; somente correspondências diretas entram na frequência. Conteúdos secundários não criam posições adicionais.
- **Lacunas:** distinguir fora da matriz, sobra editorial, lacuna planejada, lacuna estrutural, oportunidade não usada e ausência neutra. Não exigir cobertura de toda a matriz em uma única prova.
- **Frequência:** comparar separadamente simulado, espelho, regime recente e regime anterior, usando posições lógicas, média, amplitude, presença por processo e última ocorrência. Frequência não é cota nem previsão.
- **Variantes:** Inglês e Espanhol contam como uma posição lógica nos totais, mas cada versão é validada separadamente.
- **Saída:** tabela item a item, distribuição comparativa, pendências priorizadas e plano de correção com o menor número de trocas.
- **Implementação:** `skills/revisar-questoes-ssa/references/auditoria_caderno_matriz_frequencia.md`.

## 2026-07-22 — Reescrita qualificada no formato funcional do SSA/UPE

- **Decisão:** o agente passa a reescrever itens em três níveis explícitos: correção local, reconstrução funcional ou substituição. A escolha depende do defeito e do que continua válido no original.
- **Método:** fixar matriz, habilidade, dificuldade e função; escolher uma família real do corpus; projetar correta e erros produtivos; só então redigir estímulo, comando e alternativas.
- **Anticlíche:** não produzir “cara de SSA” por texto longo, Pernambuco, tema atual, gráfico ou interdisciplinaridade decorativa. O parentesco deve estar na experiência de resolução.
- **Porta de qualidade:** toda reescrita é resolvida independentemente e testada em validade, distratores, fontes, extensão, originalidade, acessibilidade, risco de recurso e equilíbrio do caderno antes da entrega.
- **Saída:** item completo, gabarito, resolução, anatomia dos distratores, comparadores e quadro `antes → depois → motivo`. O original nunca é substituído silenciosamente.
- **Cinco versões:** quando acionadas, todas passam individualmente pela mesma porta de qualidade.
- **Implementação:** `skills/revisar-questoes-ssa/references/reescrita_qualificada.md`.

## 2026-07-22 — Mapeamento de habilidades por item e cobertura do caderno

- **Decisão:** o agente lê a questão resolvida e separa habilidade `principal`, `secundária`, apenas `mobilizada` e `não demonstrável`; somente principal e secundária entram na cobertura.
- **Matriz:** registrar texto oficial, segmento efetivamente evidenciado, rótulo operacional, evidência, confiança e revisão da fonte. Não atribuir toda competência ampla a um item por afinidade temática.
- **Planilha atual:** o controle possui a coluna `ITENS!I:I` com cabeçalho `Habilidades`; não há aba separada `HABILIDADES` no retrato de 22/07/2026. Localizar sempre pelo cabeçalho antes de agir.
- **Registro completo:** preferir tabela normalizada com uma linha por relação item–habilidade e manter na coluna de itens apenas uma síntese legível. Qualquer nova aba exige proposta e aprovação.
- **Cobertura:** mostrar habilidades robustas, únicas, secundárias, concentradas, ausentes mas compatíveis com a prova e amplas não demonstráveis no formato objetivo.
- **Variantes:** auditar Inglês e Espanhol separadamente e calcular dois percursos; não somar as versões como se o candidato respondesse ambas.
- **Governança:** antes de escrever, apresentar abas, faixas, conflitos e amostra; preservar valores manuais e reler após aprovação.
- **Implementação:** `skills/revisar-questoes-ssa/references/mapeamento_habilidades_planilha.md`.

## 2026-07-22 — Memória operacional do braço direito revisor

- **Decisão:** manter dentro da skill um registro permanente das planilhas mestra, matriz e raio-X, além do corpus, manifestos, análises e documentos de método.
- **Natureza da memória:** guardar IDs, URLs, caminhos, finalidade, prioridade e regras de conflito; não copiar números ou células como se fossem permanentes. Conferir metadados e cabeçalhos a cada ciclo.
- **Hierarquia:** fonte oficial UPE e cópia verificada prevalecem em conteúdo e regras; matriz organizada apoia localização; planilha mestra governa intenção editorial e estado; raio-X apoia histórico; inferências são rotuladas.
- **Atuação:** o agente passa a se apresentar como `Braço Direito Revisor SSA`, antecipando verificações úteis sem criar retrabalho, preservando autoria válida e destacando decisões humanas necessárias.
- **Governança:** a memória não concede escrita automática. Toda alteração em planilha conectada continua sujeita a escopo, amostra e aprovação explícita.
- **Implementação:** `skills/revisar-questoes-ssa/references/fontes_permanentes.md`.

## 2026-07-22 — Modos item, lote e prova completa

- **Decisão:** o braço direito detecta e declara três modos de entrada: `item individual`, `lote parcial` e `prova completa`. Material truncado não pode ser tratado como caderno completo.
- **Item:** revisão comparativa profunda e parecer autocontido.
- **Lote:** todos os itens são revisados, mas conclusões globais ficam limitadas ao conjunto recebido.
- **Prova completa:** revisão em duas passagens — cobertura de todas as posições e aprofundamento orientado a risco — com relatório executivo, auditoria global e anexo item a item.
- **Escala:** a calibração de corpus pode ser compartilhada por área e família; nenhum item fica sem solução, validade, matriz, habilidade e risco. A amostra completa de comparadores é obrigatória para bloqueadores, itens duvidosos, divergentes ou reescritos e para âncoras de calibração de cada área.
- **Entregas longas:** dividir por blocos numerados e manter índice de progresso; não declarar conclusão enquanto restar posição sem análise.
- **Implementação:** `skills/revisar-questoes-ssa/references/modos_de_entrada.md`.

## 2026-07-22 — Diagnóstico de redação artificial e voz SSA

- **Decisão:** separar dois eixos: indícios de redação artificial/padronizada e aderência à voz institucional do SSA. Um texto pode ser humano e pouco compatível com a banca, ou assistido por ferramenta e editorialmente adequado.
- **Limite:** texto isolado não prova autoria humana, autoria por IA nem grau de assistência. O agente não acusa autores e não trata pontuação de detector como verdade; registra sinais, contraevidências, explicações humanas plausíveis, confiança e bloco afetado.
- **Método:** analisar separadamente texto citado, adaptação, comando, alternativas e resolução; procurar constelações de sinais funcionais e comparar com várias provas oficiais. Em lote ou prova inteira, verificar moldes repetidos, sem converter repetição em prova de ferramenta comum.
- **Critério editorial:** uso de IA não é defeito por si. Bloqueiam ou exigem ajuste a invalidade, genericidade, artificialidade, fonte insegura, distração vazia e afastamento institucional que prejudiquem o item.
- **Correção:** remover fórmulas e uniformidade mecânica sem introduzir erro, estranheza ou informalidade deliberada para tentar enganar detectores.
- **Implementação:** `skills/revisar-questoes-ssa/references/diagnostico_ia_e_voz_ssa.md`.

## 2026-07-22 — Dificuldade editorial de 0 a 10

- **Decisão:** todo item válido pode receber nota inteira de dificuldade entre 0 e 10, relativa à fase do SSA, à posição do espelho e a itens oficiais comparáveis. Sem microdados de resposta, a nota é estimativa editorial, não parâmetro psicométrico.
- **Rubrica:** somar cinco dimensões de 0 a 2: domínio do conteúdo, operação cognitiva, etapas dependentes, tratamento de informação/representação e discriminação das alternativas.
- **Ruído:** ambiguidade, ilegibilidade, excesso verbal, pegadinha e conteúdo fora da matriz não aumentam dificuldade legítima. Item inválido ou sem resposta única é `não classificável`; a versão corrigida pode receber nota separada.
- **Âncoras:** comparar o item autoral com o espelho pela mesma rubrica e com três a seis questões oficiais semelhantes, informando mediana, faixa, diferença e confiança. Diferença de 0–1 indica alinhamento, 2 exige atenção e 3 ou mais indica desalinhamento, salvo desenho editorial aprovado.
- **Prova inteira:** avaliar posição a posição e também média, mediana, amplitude, faixas, sequência, picos e distribuição por dia, área e componente. Não padronizar apenas pela média.
- **Planilha:** localizar `Nível (0 a 10)` pelo cabeçalho e o item pelo ID. Qualquer escrita continua dependendo de escopo, amostra, conflitos e aprovação explícita do coordenador.
- **Implementação:** `skills/revisar-questoes-ssa/references/calibracao_dificuldade_0_10.md`.

## 2026-07-22 — Prompt portátil de auto-revisão para elaboradores

- **Decisão:** disponibilizar uma versão autocontida do Braço Direito Revisor SSA para que cada elaborador revise o item antes de enviá-lo à coordenação.
- **Uso:** o elaborador informa fase, disciplina, posição, conteúdo, espelho, dificuldade pretendida, item, gabarito, resolução e fontes. A saída deve declarar `PRONTO PARA ENVIO` ou `NÃO ENVIAR AINDA`.
- **Cobertura:** validade, matriz, habilidades, comparação de corpus, originalidade, extensão, dificuldade 0–10, redação artificial, voz SSA, risco de recurso e reescrita qualificada; em lote ou prova, inclui auditoria global.
- **Limite:** o prompt não substitui documentos inacessíveis por memória nem autoriza escrita nas planilhas. Fontes indisponíveis permanecem explicitamente inconclusivas.
- **Implementação:** `docs/PROMPT_AUTO_REVISAO_ELABORADOR_SSA.md`.

## 2026-07-27 — Recursos do espelho (imagem/texto) e cota de obras indicadas

- **Colunas `Imagem?` e `2 ou + textos`:** valem para todos os simulados e são derivadas do espelho, não do item autoral. `Imagem?` recebe `FALSE` (nenhuma figura), `TRUE` (uma) ou o número (`2`, `3`, ...) quando o espelho tem mais de uma. `2 ou + textos` é `TRUE` quando o item exige dois ou mais textos distintos.
- **O que conta como figura:** foto, gráfico, mapa, charge, tirinha, esquema e figura geométrica. Tabela, quadro de texto, fórmula em linha e tarja de seção **não** contam — o elaborador os monta como texto.
- **Intervalo do item:** vai do fim da alternativa `e)` do item anterior ao fim da alternativa `e)` do próprio item, para incluir o estímulo que antecede o número da questão.
- **Automático vs. olho:** a detecção automática é ponto de partida; itens com duas ou mais figuras, itens cuja única figura é vetorial e provas escaneadas são conferidos a olho, e a conferência manda. O registro fica em `analysis/recursos_espelhos_conferencia_manual.csv`.
- **Obras indicadas — dia:** ficam no 1º dia, no bloco de Português/Linguagens. Em 2017–2026 houve zero ocorrências no 2º dia do SSA 1 e uma no SSA 2 (2020, Q25, adaptação em quadrinhos de *O Cortiço*).
- **Obras indicadas — cota:** cada simulado leva **pelo menos uma questão por obra da lista do manual vigente** (6 no SSA 1, 8 no SSA 2), mesmo quando a obra cai menos de uma vez por prova no histórico. A cobertura de estudo prevalece sobre a fidelidade estatística nesse ponto; o histórico real é 2,6 questões por prova no SSA 1 e 3,6 no SSA 2.
- **Implementação:** `scripts/analisar_recursos_espelhos.py`, `scripts/analisar_obras_indicadas.py`, `scripts/gerar_marcacao_planilha.py`, `templates/google_sheets/marcar_imagens_textos.gs` e o relatório `analysis/RELATORIO_IMAGENS_TEXTOS_E_OBRAS_2026-07-27.md`.

## 2026-07-31 — Esqueleto e conteúdo planejado do SSA 3 (SSA3V1/V2)

- **Segmentação do 2025 Dia 1 destravada:** as 17 âncoras que `scripts/segmentar_ssa3.py` não achava por OCR foram localizadas visualmente e registradas em `MANUAL_ANCHORS`; corrigido também um bug em `crop_region` que subestimava o fim do conteúdo em páginas majoritariamente imagem (sem camada de texto). `corpus/processed/ssa_upe/ssa3/processo_2025/itens/` e `metadados_itens.csv` agora têm os 95/95 recortes. Isso destrava a recontagem das seções 3, 6 e 9 de `analysis/ESTUDO_GERAL_SSA3_2017_2026.md` (hoje cobrem só 145 dos 190 itens) — pendente para quem retomar aquele estudo.
- **ID da aba SSA3 segue a posição real do espelho:** `Q01`…`Q17`, `Q18I`…`Q23I` (Inglês), `Q18E`…`Q23E` (Espanhol, linha própria), `Q24`…`Q95`, `RED` — 102 linhas por prova (101 objetivas + 1 redação).
- **Obra — 14 slots fixos** (7 por prova, as 10 obras do manual 2027, 4 repetidas: Mário de Andrade, Guimarães Rosa, Clarice Lispector, Cida Pedrosa, cada repetição com recorte/tema diferente). Posições V2 reaproveitam as 7 que o espelho real 2026 já usa (Q3, 7, 8, 9, 10, 15, 17); posições V1 são 7 posições Português análogas em 2025. Racional completo em `simulados/simulado_03_ssa3/planejamento/montar_conteudo_ssa3.py`.
- **Decisão superada em 2026-08-01:** a classificação do raio-x foi usada indevidamente como conteúdo posição a posição. A partir da correção registrada acima, `classificacao_raiox_ssa3.csv` fornece a matéria-base; o conteúdo é definido pelo plano editorial dentro da matriz e calibrado pelas frequências longitudinais. A matéria só pode divergir nas quatro exceções editoriais explícitas do par atual.
- **Habilidades BNCC e Nível (0-10) ficaram de fora**, decisão consciente: não há crosswalk BNCC confiável no repositório para gerar códigos reais item a item, e o Nível exige rodar `calibracao_dificuldade/scripts/calibrar.py` com julgamento qualitativo (5 dimensões) sobre os itens reais do espelho — não feito neste ciclo. Ambas as colunas ficam como herdadas da SSA2, sem dado novo.
- **Palavras/recursos do item 17 (2025 e 2026) não são confiáveis:** bloco de texto de Língua Estrangeira sem número próprio contamina a fronteira âncora-a-âncora (mesmo achado do estudo, seção 5) — precisa conferência manual antes de aprovar.
- **Implementação:** `templates/google_sheets/01_auditar_antes_ssa3.gs` → `02_adicionarAbaSSA3.gs` → `03_arrumar_pessoas_e_revisao_ssa3.gs` → `04_preencher_conteudo_ssa3.gs` (ordem obrigatória), gerados a partir de `simulados/simulado_03_ssa3/planejamento/{medir_recursos_ssa3.py, montar_conteudo_ssa3.py, gerar_04_gs.py}`.

## 2026-07-31 (revisão final) — Bugs achados na auditoria da aba SSA3 e como foram fechados

Auditoria feita já com a aba SSA3 escrita e viva. Achou defeito real; o registro
abaixo existe para que o próximo ciclo não repita nenhum deles.

- **Colisão de rótulo entre Dia 1 e Dia 2 — o pior deles.** `montar_conteudo_ssa3.py`
  indexava `recursos_palavras_ssa3.csv` por `(ano, rotulo)`, mas o rótulo reinicia em
  "1" no Dia 2 e colide com o do Dia 1: 78 das 202 linhas se sobrescreviam. Resultado
  na planilha: **76 itens (Q01–Q17 e Q24–Q45 das duas provas) exibiam contagem de
  palavras, `Imagem?` e `2 ou + textos` do item errado** — o elaborador receberia um
  alvo de tamanho falso. A chave passou a ser `(ano, dia, rotulo)` (0 colisões;
  `numero_global` não serve porque Inglês e Espanhol dividem os números 18–23) e a
  função agora **levanta erro** se encontrar chave duplicada. Conferido depois:
  200 de 202 linhas batem com a fonte, e as 2 divergências são exatamente os Q17
  contaminados, que devem mesmo ficar em branco.
- **Bleed-through da SSA2 em três camadas.** A aba nasce de um `copyTo` da SSA2, então
  célula "vazia" na verdade tem dado antigo por baixo. Qualquer padrão do tipo
  `if (valor) escreve` preserva o lixo. Corrigido em três lugares: os IDs
  (`ssa3_preencherIds_` forçava o valor herdado), as colunas estruturais
  (`ssa3_limparColunasHerdadas_`) e o conteúdo (`gerar_04_gs.py` agora emite
  `setValue` **incondicional** — antes o `.gs` tinha sido corrigido à mão mas o
  gerador não, e regerar reintroduziria o bug silenciosamente).
- **Bloco "RESUMO" da SSA2 colado nas colunas 22–27**, fora do cabeçalho da SSA3,
  ainda dizendo "SSA 2 V1 (2025)". Limpo por `limparResiduoSSA2NaSSA3()`.
- **`SSA3V2-Q68` sem Conteúdo planejado.** O raio-x oficial não classificou esse item
  (`status_validacao=materia_recuperada_conteudo_pendente`). Em vez de deixar em
  branco, entrou `CONTEUDO_PENDENTE` no gerador: escolha pela frequência real da
  matéria no corpus, preferindo conteúdo recorrente ausente naquela prova — no caso,
  "Razão, proporção e regra de 3" — com nota avisando o elaborador de que a
  coordenação definiu o conteúdo.
- **Diferenciador de conteúdo repetido passou a ser automático.** Antes só a
  Eletroquímica avisava; 24 dos 25 pares repetidos entre V1 e V2 não avisavam nada, o
  que permitia dois elaboradores entregarem o mesmo item. `aplicar_diferenciadores()`
  agora marca todo conteúdo repetido **entre** as provas e também **dentro** da mesma
  prova (dizendo qual ocorrência é, de quantas, e quais são as irmãs).
- **Mesclagem dos blocos de texto era destrutiva.** `merge()` + `setValue()` apagava a
  sugestão que já estava na célula (cota de Pernambuco, alerta SSA-não-ENEM), abria
  vão branco na formatação condicional, matava a borda entre os dois itens e travava a
  ordenação da aba. Agora **não se mescla**: a nota é ACRESCENTADA às duas linhas e o
  par é marcado com borda. Os blocos passaram de 8 para **12 pares** (3 do Dia 1 + 1
  do Dia 2 + os 2 de Língua Estrangeira, por prova, como o plano pedia).
- **Ordem obrigatória do conserto:** desfazer mesclagens **antes** de formatar. Um
  `copyTo` que cruze parcialmente célula mesclada lança "collage qui recoupe
  partiellement des cellules fusionnées" e aborta o resto.
- **Formatação:** as linhas criadas ao crescer a aba de 193 para 205 não herdavam
  validação de dados nem caixas de seleção (`PASTE_FORMAT` não leva validação), a
  zebra e o filtro paravam na altura antiga, a formatação condicional de linha inteira
  não cobria as colunas criadas na ponta direita, os cabeçalhos das 3 colunas de
  palavras não cabiam em 95px, essas colunas herdaram formato de texto da coluna
  Matéria, e o texto longo era escrito sem `wrap`. Tudo em `formatarAbaSSA3()`.
- **Implementação nova:** `templates/google_sheets/05_finalizar_ssa3.gs`, ponto de
  entrada `finalizarSSA3()`. A ordem 01 → 02 → 03 → 04 continua valendo, com **05 no
  fim**.
- **Estado final conferido na planilha viva:** 204 linhas, zero campo obrigatório
  vazio, 14 obras (7 por prova), 12 blocos marcados, 154 sugestões, resíduo da SSA2
  ausente, `Palavras (total)` preenchido em tudo fora os dois Q17 contaminados.
- **Segue em aberto (não é regressão, é escopo):** Habilidades BNCC e Nível; a meta de
  ≥110 conteúdos distintos (99 hoje — exige ler a matriz longitudinal, que este ciclo
  não leu); `Palavras s/ alternativas` e `Média` vazias em ~70 itens porque o
  `SOURCE_RE` de `medir_recursos_ssa3.py` apaga comando e alternativas quando a linha
  de fonte vem antes do comando; `2 ou + textos` conta o rótulo "Texto N" em vez do
  comando do enunciado; o manifesto/INDICE não registram o corpus 2026-2027; e o
  `.gitignore` ainda não exclui PDF/PNG do corpus (há binários em stage).

## 2026-08-02 — coluna F (Total de palavras por item) da aba SSA3

A coluna estava vazia nas 202 linhas objetivas. Ao preencher, apareceram **dois bugs
reais de medição** em `medir_recursos_ssa3.py`, os dois já corrigidos:

- **Página escaneada com resíduo de camada de texto.** As páginas 13, 18, 19, 22 e
  25-28 do 2025 Dia 1 são escaneadas, mas carregam de 10 a 262 palavras soltas de
  camada de texto — contra 257 a 615 que o OCR extrai. Como `scan_candidates` só manda
  pra OCR página com menos de 40 caracteres, essas 8 nunca entraram no cache; e como
  `region_text` fazia `if not words: ocr`, esse resíduo bastava pra dar a página por
  lida. Resultado: **17 itens com `palavras_total` menor que a soma das próprias
  alternativas** (9 zerados). Agora `region_text` fica com a fonte que rende MAIS
  palavras na faixa; em página de texto limpo não existe cache de OCR, então nada muda
  para 2026 nem para o Dia 2. **21 totais corrigidos** (ex.: item 34 de 0 → 173,
  item 19i de 0 → 213, item 11 de 305 → 572).
- **Fronteira do item 17 agora é cortada de fato.** O bloco de Língua Estrangeira não
  tem número próprio, então nenhuma âncora o separava do item 17 e a medição saía com
  item + bloco inteiro. Em vez de marcar `contaminado` e deixar a célula vazia, o corte
  é feito na frase "As questões de 18 a 23 avaliam...", que abre o bloco nos dois anos:
  2025 caiu de 1153 → **503** palavras e 2026 de 962 → **264**. Validação independente:
  a média por alternativa que o script agora mede para o 2026 (3,2) bate exatamente com
  a que a revisão manual de 2026-08-01 tinha posto na planilha. Não há mais nenhum item
  marcado como contaminado.

**Escrita na planilha:** `templates/google_sheets/07_preencher_palavras_ssa3.gs`
(gerado por `simulados/simulado_03_ssa3/planejamento/gerar_07_gs.py`), que toca
**só a coluna F**, casando por ID. Existe separado do 04 de propósito: o 04 é anterior
à recalibração de 2026-08-01 e reescreveria Conteúdo planejado, Leve sugestão e Obra —
**o 04 não deve mais ser rodado nesta aba**. Conferido na planilha viva: 202/202
preenchidas, mínimo 27, máximo 573, média 187, as duas linhas de redação em branco,
`Imagem?` (coluna K) intacta.

**Achado que ficou de fora do escopo:** com o OCR correto, `n_textos` muda em 5 itens
do 2025 Dia 1 (itens 11, 12, 13, 22e e 23e) — ou seja, a coluna L (`2 ou + textos`)
está desatualizada nesses 5. Não foi escrita porque o pedido era a coluna F; some-se
isso ao problema já registrado de a contagem usar o rótulo "Texto N" em vez do comando.
