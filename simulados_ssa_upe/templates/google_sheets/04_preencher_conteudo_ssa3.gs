/**
 * ETAPA E-H — escreve o conteúdo planejado dos 204 itens na aba SSA3.
 *
 * ORDEM: depois de 01 (auditoria), 02 (esqueleto da aba SSA3) e 03 (arrumar
 * PESSOAS). Rode preencherConteudoSSA3 por último.
 *
 * Gerado por simulados/simulado_03_ssa3/planejamento/gerar_04_gs.py a partir
 * de conteudo_planejado_ssa3.csv (não editar os arrays abaixo à mão — edite o
 * CSV e regenere). A matéria vem de classificacao_raiox_ssa3.csv (Etapa B);
 * o conteúdo vem do plano editorial próprio, regulado pelo raio-x longitudinal
 * e pela matriz do manual, sem herdar o tema da questão-espelho. As métricas
 * estruturais vêm de corpus/processed/.../metadados_itens.csv (Etapa A) e
 * recursos_palavras_ssa3.csv (Etapa C). Obras, rebalanceamento conservador e
 * alertas de Leve sugestão estão documentados em montar_conteudo_ssa3.py.
 *
 * NÃO escreve Habilidades BNCC nem Nível (0-10): não há fonte local
 * confiável para gerar códigos BNCC reais item a item (inventar seria pior
 * que deixar em branco), e o Nível pede a calibração qualitativa por 5
 * dimensões (calibracao_dificuldade/scripts/calibrar.py) sobre os itens REAIS
 * do espelho — isso não foi rodado neste ciclo. Ambas as colunas ficam
 * como estão (herdadas da SSA2) até uma rodada dedicada.
 *
 * A distribuição combina âncoras, rotação e cauda rara. Conteúdos do espelho
 * ausentes do programa vigente são substituídos por tópicos expressos no
 * manual; o gerador Python falha se algum rótulo conhecido como fora do
 * programa reaparecer. A Leve sugestão fica vazia por padrão.
 *
 * Idempotente: casa cada linha pelo ID (coluna A) e só escreve nas colunas
 * de conteúdo — não mexe em Feito/Pronto/Nº do criador nem formatação.
 */

var C4_DADOS = [
  ["SSA3V1-Q01", "SSA 3 — Processo 2025", 1, "itens/01_portugues_ssa3_2025.png", "Português", 118, 50, 13.6, "Estratégias argumentativas e posicionamento autoral em entrevista", "", "", false, false],
  ["SSA3V1-Q02", "SSA 3 — Processo 2025", 2, "itens/02_portugues_ssa3_2025.png", "Português", 463, 44, 83.8, "Análise de obra significativa da literatura portuguesa contemporânea", "Cobrar perspectiva narrativa e construção da personagem em A visão das plantas.", "Djaimilia Pereira de Almeida — A visão das plantas", true, false],
  ["SSA3V1-Q03", "SSA 3 — Processo 2025", 3, "itens/03_portugues_ssa3_2025.png", "Português", 99, '', 11.6, "Gêneros jornalísticos digitais: hipertextualidade e circulação", "", "", false, false],
  ["SSA3V1-Q04", "SSA 3 — Processo 2025", 4, "itens/04_portugues_ssa3_2025.png", "Português", 321, '', 4.8, "Literaturas afro-brasileira e africana", "", "Conceição Evaristo — Ponciá Vicêncio", false, false],
  ["SSA3V1-Q05", "SSA 3 — Processo 2025", 5, "itens/05_portugues_ssa3_2025.png", "Português", 310, '', 7.0, "Estéticas pré-modernistas, modernistas e pós-modernistas", "", "", false, false],
  ["SSA3V1-Q06", "SSA 3 — Processo 2025", 6, "itens/06_portugues_ssa3_2025.png", "Português", 573, 33, 108.0, "Recursos estilísticos e estéticos em múltiplos textos", "", "Fernando Pessoa — Mensagem", false, false],
  ["SSA3V1-Q07", "SSA 3 — Processo 2025", 7, "itens/07_sociologia_ssa3_2025.png", "Sociologia", 304, 47, 51.4, "Política, cultura e manifestações culturais no Brasil", "", "", false, false],
  ["SSA3V1-Q08", "SSA 3 — Processo 2025", 8, "itens/08_sociologia_ssa3_2025.png", "Sociologia", 301, 46, 51.0, "Identidade e reconhecimento dos grupos populacionais", "", "", false, false],
  ["SSA3V1-Q09", "SSA 3 — Processo 2025", 9, "itens/09_portugues_ssa3_2025.png", "Português", 384, '', 9.0, "Estéticas pré-modernistas, modernistas e pós-modernistas", "Cobrar o Modernismo pela linguagem coloquial brasileira.", "Mário de Andrade — Vestida de preto e outros contos", false, false],
  ["SSA3V1-Q10", "SSA 3 — Processo 2025", 10, "itens/10_portugues_ssa3_2025.png", "Português", 394, 51, 68.6, "Estéticas pré-modernistas, modernistas e pós-modernistas", "", "", false, false],
  ["SSA3V1-Q11", "SSA 3 — Processo 2025", 11, "itens/11_portugues_ssa3_2025.png", "Português", 305, 106, 39.8, "Valores sociais do português popular falado e escrito", "Cobrar oralidade e regionalismo.", "Guimarães Rosa — Recado do morro", true, false],
  ["SSA3V1-Q12", "SSA 3 — Processo 2025", 12, "itens/12_portugues_ssa3_2025.png", "Português", 0, '', 6.2, "Modalização de obrigação em textos normativos: verbos e advérbios", "", "", false, false],
  ["SSA3V1-Q13", "SSA 3 — Processo 2025", 13, "itens/13_sociologia_ssa3_2025.png", "Sociologia", 292, 0, 58.4, "A liberdade, direitos humanos e o pensamento filosófico", "Cobrar a tensão entre liberdade individual, cidadania e direitos coletivos.", "", false, false],
  ["SSA3V1-Q14", "SSA 3 — Processo 2025", 14, "itens/14_portugues_ssa3_2025.png", "Português", 410, 62, 69.6, "Literatura contemporânea impressa e digital", "Cobrar introspecção e fluxo de consciência.", "Clarice Lispector — A paixão segundo G.H.", false, false],
  ["SSA3V1-Q15", "SSA 3 — Processo 2025", 15, "itens/15_portugues_ssa3_2025.png", "Português", 118, 66, 10.4, "Literaturas afro-brasileira e africana", "", "", false, false],
  ["SSA3V1-Q16", "SSA 3 — Processo 2025", 16, "itens/16_portugues_ssa3_2025.png", "Português", 183, 159, 4.8, "Assimilações, rupturas e permanências nas estéticas literárias", "Cobrar metapoesia em Solo para vilarejo.", "Cida Pedrosa — Solo para vilarejo", true, false],
  ["SSA3V1-Q17", "SSA 3 — Processo 2025", 17, "itens/17_portugues_ssa3_2025.png", "Português", '', '', 2.0, "Análise de obras e textos significativos das literaturas", "", "", true, false],
  ["SSA3V1-Q18I", "SSA 3 — Processo 2025", 18, "itens/18_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 37, '', 31.6, "Compreensão de informações explícitas em texto argumentativo", "Bloco de 3: um texto-base para Q18I–Q20I.", "", false, false],
  ["SSA3V1-Q19I", "SSA 3 — Processo 2025", 19, "itens/19_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 30.2, "Síntese e paráfrase de ideias em texto argumentativo", "", "", false, false],
  ["SSA3V1-Q20I", "SSA 3 — Processo 2025", 20, "itens/20_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 6.6, "Gramática em contexto: estruturas interrogativas e efeitos pragmático-argumentativos", "", "", false, false],
  ["SSA3V1-Q21I", "SSA 3 — Processo 2025", 21, "itens/21_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 10, '', 5.4, "Expressões idiomáticas e equivalência de sentido em contexto", "Bloco de 2: novo texto-base para Q21I–Q22I.", "", false, false],
  ["SSA3V1-Q22I", "SSA 3 — Processo 2025", 22, "itens/22_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 10, '', 29.0, "Inferência e construção do humor em tiras", "", "", true, false],
  ["SSA3V1-Q23I", "SSA 3 — Processo 2025", 23, "itens/23_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 511, 10, 100.2, "Inferência pragmática em tira", "", "", false, false],
  ["SSA3V1-Q18E", "SSA 3 — Processo 2025", 18, "itens/18_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 199, 15, 36.8, "Compreensão global de notícia e variação lexical contemporânea", "", "", false, false],
  ["SSA3V1-Q19E", "SSA 3 — Processo 2025", 19, "itens/19_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 295, 16, 55.8, "Síntese e identificação da ideia central em notícia", "", "", false, false],
  ["SSA3V1-Q20E", "SSA 3 — Processo 2025", 20, "itens/20_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 374, 15, 71.8, "Inferência crítica sobre língua, colonização e povos originários", "", "", false, false],
  ["SSA3V1-Q21E", "SSA 3 — Processo 2025", 21, "itens/21_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 2.0, "Gramática em contexto: pronome complemento e regência verbal", "", "", false, false],
  ["SSA3V1-Q22E", "SSA 3 — Processo 2025", 22, "itens/22_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 0, '', 9.4, "Localização de informação explícita em texto de divulgação", "", "", false, false],
  ["SSA3V1-Q23E", "SSA 3 — Processo 2025", 23, "itens/23_lingua_estrangeira_ssa3_2025.png", "Língua estrangeira", 106, 9, 19.4, "Leitura de infográfico e integração verbo-visual", "", "", true, false],
  ["SSA3V1-Q24", "SSA 3 — Processo 2025", 24, "itens/24_sociologia_ssa3_2025.png", "Sociologia", 146, '', 2.6, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", false, false],
  ["SSA3V1-Q25", "SSA 3 — Processo 2025", 25, "itens/25_geografia_ssa3_2025.png", "Geografia", 125, '', 7.8, "Aspectos socioambientais e relações de sustentabilidade", "", "", true, false],
  ["SSA3V1-Q26", "SSA 3 — Processo 2025", 26, "itens/26_geografia_ssa3_2025.png", "Geografia", 145, 84, 12.2, "Aspectos socioambientais e relações de sustentabilidade", "", "", false, false],
  ["SSA3V1-Q27", "SSA 3 — Processo 2025", 27, "itens/27_artes_visuais_ssa3_2025.png", "Artes Visuais", 68, 41, 5.4, "Arte e cultura nos séculos XX e XXI", "Cobrar o Movimento Armorial e a relação entre cultura popular e erudita.", "", true, false],
  ["SSA3V1-Q28", "SSA 3 — Processo 2025", 28, "itens/28_sociologia_ssa3_2025.png", "Sociologia", 143, 45, 19.6, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V1-Q29", "SSA 3 — Processo 2025", 29, "itens/29_geografia_ssa3_2025.png", "Geografia", 66, 46, 4.0, "Economia global e suas articulações com o local e o regional", "", "", true, false],
  ["SSA3V1-Q30", "SSA 3 — Processo 2025", 30, "itens/30_sociologia_ssa3_2025.png", "Sociologia", 0, '', 19.0, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V1-Q31", "SSA 3 — Processo 2025", 31, "itens/31_geografia_ssa3_2025.png", "Geografia", 0, '', 2.8, "Avanços tecnológicos e sua influência na organização espacial dos grupos sociais", "Analisar como redes de comunicação e transporte reorganizam o território.", "", true, false],
  ["SSA3V1-Q32", "SSA 3 — Processo 2025", 32, "itens/32_historia_ssa3_2025.png", "História", 5, '', 3.0, "Lutas operárias, sindicalismo e conquista de direitos sociais", "", "", true, false],
  ["SSA3V1-Q33", "SSA 3 — Processo 2025", 33, "itens/33_historia_ssa3_2025.png", "História", 67, 16, 10.2, "Ditaduras e processos sociais nos séculos XX e XXI", "", "", true, false],
  ["SSA3V1-Q34", "SSA 3 — Processo 2025", 34, "itens/34_sociologia_ssa3_2025.png", "Sociologia", 0, '', 1.8, "Identidade e reconhecimento dos grupos populacionais", "", "", true, false],
  ["SSA3V1-Q35", "SSA 3 — Processo 2025", 35, "itens/35_geografia_ssa3_2025.png", "Geografia", 0, '', 4.4, "A relação entre migrações e processos culturais", "", "", false, false],
  ["SSA3V1-Q36", "SSA 3 — Processo 2025", 36, "itens/36_sociologia_ssa3_2025.png", "Sociologia", 21, '', 8.4, "O pensamento político do mundo ocidental", "Cobrar liberalismo e neoliberalismo em uma política contemporânea.", "", false, false],
  ["SSA3V1-Q37", "SSA 3 — Processo 2025", 37, "itens/37_geografia_ssa3_2025.png", "Geografia", 213, 64, 29.8, "Economia global e suas articulações com o local e o regional", "", "", false, false],
  ["SSA3V1-Q38", "SSA 3 — Processo 2025", 38, "itens/38_geografia_ssa3_2025.png", "Geografia", 171, 61, 22.0, "Dinâmica dos territórios urbanos e rurais", "", "", true, false],
  ["SSA3V1-Q39", "SSA 3 — Processo 2025", 39, "itens/39_historia_ssa3_2025.png", "História", 4, '', 3.0, "Industrialização, revoluções tecnológicas e reestruturação do trabalho", "", "", true, false],
  ["SSA3V1-Q40", "SSA 3 — Processo 2025", 40, "itens/40_sociologia_ssa3_2025.png", "História", 101, '', 6.4, "Ditaduras e processos sociais nos séculos XX e XXI", "Cobrar repressão, resistência e disputa pela memória durante a ditadura brasileira.", "", true, false],
  ["SSA3V1-Q41", "SSA 3 — Processo 2025", 41, "itens/41_sociologia_ssa3_2025.png", "História", 147, '', 4.6, "Populismos, Estado e reformas políticas na América Latina", "Cobrar populismo e reformas políticas na Era Vargas em perspectiva latino-americana.", "", false, false],
  ["SSA3V1-Q42", "SSA 3 — Processo 2025", 42, "itens/42_sociologia_ssa3_2025.png", "Sociologia", 319, 161, 31.6, "Movimentos sociais negros e questões femininas nas Américas", "Cobrar racismo estrutural e ação coletiva.", "", false, false],
  ["SSA3V1-Q43", "SSA 3 — Processo 2025", 43, "itens/43_geografia_ssa3_2025.png", "Geografia", 129, 24, 21.0, "Atividades econômicas no campo e suas relações com a cidade", "Cobrar a Zona da Mata canavieira e seus impactos sociais.", "", true, false],
  ["SSA3V1-Q44", "SSA 3 — Processo 2025", 44, "itens/44_historia_ssa3_2025.png", "História", 108, 43, 13.0, "Conservadorismo e fascismos nos séculos XX e XXI", "", "", true, false],
  ["SSA3V1-Q45", "SSA 3 — Processo 2025", 45, "itens/45_geografia_ssa3_2025.png", "Geografia", 101, '', 9.6, "A relação entre migrações e processos culturais", "", "", true, false],
  ["SSA3V1-Q46", "SSA 3 — Processo 2025", 46, "itens/46_matematica_ssa3_2025.png", "Matemática", 126, 115, 2.2, "Razão e proporção: Escala", "", "", true, false],
  ["SSA3V1-Q47", "SSA 3 — Processo 2025", 47, "itens/47_matematica_ssa3_2025.png", "Matemática", 331, 211, 24.0, "Geometria analítica: equação da reta", "", "", true, false],
  ["SSA3V1-Q48", "SSA 3 — Processo 2025", 48, "itens/48_matematica_ssa3_2025.png", "Matemática", 97, 86, 2.2, "Funções seno, cosseno e tangente", "Cobrar amplitude e período em gráfico senoidal.", "", false, false],
  ["SSA3V1-Q49", "SSA 3 — Processo 2025", 49, "itens/49_matematica_ssa3_2025.png", "Matemática", 229, 202, 5.4, "Relações métricas e trigonométricas no triângulo retângulo", "Cobrar altura inacessível por tangente.", "", false, false],
  ["SSA3V1-Q50", "SSA 3 — Processo 2025", 50, "itens/50_matematica_ssa3_2025.png", "Matemática", 114, 94, 4.0, "Probabilidade da união, da intersecção e condicional", "Cobrar união de eventos não mutuamente exclusivos.", "", false, false],
  ["SSA3V1-Q51", "SSA 3 — Processo 2025", 51, "itens/51_matematica_ssa3_2025.png", "Matemática", 78, 66, 2.4, "Funções seno, cosseno e tangente", "", "", true, false],
  ["SSA3V1-Q52", "SSA 3 — Processo 2025", 52, "itens/52_matematica_ssa3_2025.png", "Matemática", 98, 71, 5.4, "Triângulos: congruência e semelhança de triângulos", "Cobrar semelhança de triângulos em uma medida indireta.", "", true, false],
  ["SSA3V1-Q53", "SSA 3 — Processo 2025", 53, "itens/53_matematica_ssa3_2025.png", "Matemática", 84, 67, 3.4, "Lei dos senos e lei dos cossenos em problemas de triangulação", "Exigir a escolha entre a lei dos senos e a lei dos cossenos.", "", true, false],
  ["SSA3V1-Q54", "SSA 3 — Processo 2025", 54, "itens/54_matematica_ssa3_2025.png", "Matemática", 201, 190, 2.2, "Razão e proporção", "Cobrar regra de três composta.", "", false, false],
  ["SSA3V1-Q55", "SSA 3 — Processo 2025", 55, "itens/55_matematica_ssa3_2025.png", "Matemática", 200, 177, 4.6, "Razão e proporção: Escala", "Cobrar cálculo de distância real em mapa de Pernambuco.", "", false, false],
  ["SSA3V1-Q56", "SSA 3 — Processo 2025", 56, "itens/56_matematica_ssa3_2025.png", "Matemática", 114, 99, 3.0, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V1-Q57", "SSA 3 — Processo 2025", 57, "itens/57_matematica_ssa3_2025.png", "Matemática", 74, 50, 4.8, "Geometria analítica: equação da circunferência", "Cobrar centro e raio pela equação reduzida.", "", false, false],
  ["SSA3V1-Q58", "SSA 3 — Processo 2025", 58, "itens/58_matematica_ssa3_2025.png", "Matemática", 112, 91, 4.2, "Funções seno, cosseno e tangente", "", "", false, false],
  ["SSA3V1-Q59", "SSA 3 — Processo 2025", 59, "itens/59_matematica_ssa3_2025.png", "Matemática", 55, 29, 5.2, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V1-Q60", "SSA 3 — Processo 2025", 60, "itens/60_matematica_ssa3_2025.png", "Matemática", 127, 34, 18.6, "Geometria analítica: representações algébricas e gráficas", "Cobrar distância entre dois pontos.", "", false, false],
  ["SSA3V1-Q61", "SSA 3 — Processo 2025", 61, "itens/61_matematica_ssa3_2025.png", "Matemática", 54, 18, 7.2, "Porcentagem: aumentos e descontos percentuais sucessivos", "Cobrar aumento e desconto sucessivos.", "", false, false],
  ["SSA3V1-Q62", "SSA 3 — Processo 2025", 62, "itens/62_matematica_ssa3_2025.png", "Matemática", 79, 57, 4.4, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V1-Q63", "SSA 3 — Processo 2025", 63, "itens/63_matematica_ssa3_2025.png", "Matemática", 80, 56, 4.8, "Transformações geométricas: reflexão e propriedades preservadas em dobraduras", "", "", true, false],
  ["SSA3V1-Q64", "SSA 3 — Processo 2025", 64, "itens/64_matematica_ssa3_2025.png", "Matemática", 79, 58, 4.2, "Probabilidade da união, da intersecção e condicional", "", "", true, false],
  ["SSA3V1-Q65", "SSA 3 — Processo 2025", 65, "itens/65_matematica_ssa3_2025.png", "Matemática", 176, 148, 5.6, "Razão e proporção", "", "", false, false],
  ["SSA3V1-Q66", "SSA 3 — Processo 2025", 66, "itens/66_matematica_ssa3_2025.png", "Matemática", 109, 79, 6.0, "Análise de gráficos e diagramas: histograma e box plot", "Comparar a distribuição de dados do Semiárido pernambucano em histograma ou box plot.", "", true, false],
  ["SSA3V1-Q67", "SSA 3 — Processo 2025", 67, "itens/67_matematica_ssa3_2025.png", "Matemática", 160, 134, 5.2, "Geometria analítica: equação da reta", "", "", false, false],
  ["SSA3V1-Q68", "SSA 3 — Processo 2025", 68, "itens/68_matematica_ssa3_2025.png", "Matemática", 187, 39, 29.6, "Relações métricas e trigonométricas no triângulo retângulo", "", "", false, false],
  ["SSA3V1-Q69", "SSA 3 — Processo 2025", 69, "itens/69_biologia_ssa3_2025.png", "Biologia", 170, 40, 26.0, "Padrões não mendelianos: interação gênica e alelos múltiplos", "", "", true, false],
  ["SSA3V1-Q70", "SSA 3 — Processo 2025", 70, "itens/70_quimica_ssa3_2025.png", "Química", 270, 248, 4.4, "Estrutura e classificação dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q71", "SSA 3 — Processo 2025", 71, "itens/71_fisica_ssa3_2025.png", "Física", 287, 132, 31.0, "Movimento harmônico simples", "", "", false, false],
  ["SSA3V1-Q72", "SSA 3 — Processo 2025", 72, "itens/72_fisica_ssa3_2025.png", "Física", 74, '', 4.0, "Força e indução magnética", "", "", true, false],
  ["SSA3V1-Q73", "SSA 3 — Processo 2025", 73, "itens/73_quimica_ssa3_2025.png", "Química", 120, 91, 5.8, "Propriedades dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q74", "SSA 3 — Processo 2025", 74, "itens/74_biologia_ssa3_2025.png", "Biologia", 191, 91, 20.0, "Problemas ambientais: mudanças climáticas, desmatamento e poluição", "", "", false, false],
  ["SSA3V1-Q75", "SSA 3 — Processo 2025", 75, "itens/75_biologia_ssa3_2025.png", "Biologia", 98, 82, 3.2, "Relações entre os seres vivos", "Cobrar relação ecológica a partir de uma situação concreta.", "", false, false],
  ["SSA3V1-Q76", "SSA 3 — Processo 2025", 76, "itens/76_quimica_ssa3_2025.png", "Química", 165, 140, 5.0, "Combustíveis e biocombustíveis: questões energéticas e impactos ambientais", "", "", false, false],
  ["SSA3V1-Q77", "SSA 3 — Processo 2025", 77, "itens/77_fisica_ssa3_2025.png", "Física", 107, 61, 9.2, "Movimento harmônico simples", "", "", false, false],
  ["SSA3V1-Q78", "SSA 3 — Processo 2025", 78, "itens/78_fisica_ssa3_2025.png", "Física", 159, 117, 8.4, "Lei de Coulomb e campo elétrico", "", "", true, false],
  ["SSA3V1-Q79", "SSA 3 — Processo 2025", 79, "itens/79_geografia_ssa3_2025.png", "Geografia", 180, 67, 22.6, "Aspectos socioambientais e relações de sustentabilidade", "Cobrar usos tradicionais do território e sustentabilidade no campo pernambucano.", "", false, false],
  ["SSA3V1-Q80", "SSA 3 — Processo 2025", 80, "itens/80_quimica_ssa3_2025.png", "Química", 149, 124, 5.0, "Eletroquímica: pilhas e eletrólise", "", "", false, false],
  ["SSA3V1-Q81", "SSA 3 — Processo 2025", 81, "itens/81_quimica_ssa3_2025.png", "Química", 156, 139, 3.4, "Estrutura e classificação dos compostos orgânicos", "", "", false, false],
  ["SSA3V1-Q82", "SSA 3 — Processo 2025", 82, "itens/82_biologia_ssa3_2025.png", "Biologia", 161, 115, 9.2, "Mutações gênicas e alterações cromossômicas", "", "", true, false],
  ["SSA3V1-Q83", "SSA 3 — Processo 2025", 83, "itens/83_fisica_ssa3_2025.png", "Física", 113, 57, 11.2, "Indução magnética: Leis de Faraday e Lenz", "Cobrar sentido da corrente induzida pela Lei de Lenz.", "", false, false],
  ["SSA3V1-Q84", "SSA 3 — Processo 2025", 84, "itens/84_fisica_ssa3_2025.png", "Física", 158, 139, 3.8, "Relatividade Restrita: postulados e dilatação temporal", "Cobrar dilatação temporal em viagem relativística.", "", false, false],
  ["SSA3V1-Q85", "SSA 3 — Processo 2025", 85, "itens/85_biologia_ssa3_2025.png", "Biologia", 134, 89, 9.0, "Ciclos biogeoquímicos", "Cobrar ciclo do carbono e intensificação do efeito estufa.", "", false, false],
  ["SSA3V1-Q86", "SSA 3 — Processo 2025", 86, "itens/86_quimica_ssa3_2025.png", "Química", 111, 90, 4.2, "Eletroquímica: pilhas e eletrólise", "", "", true, false],
  ["SSA3V1-Q87", "SSA 3 — Processo 2025", 87, "itens/87_quimica_ssa3_2025.png", "Química", 132, 90, 8.4, "Reações Orgânicas: Substituição, Adição, Eliminação e Oxirredução", "Cobrar produto de uma reação de substituição.", "", false, false],
  ["SSA3V1-Q88", "SSA 3 — Processo 2025", 88, "itens/88_biologia_ssa3_2025.png", "Biologia", 500, 229, 54.2, "Noções de probabilidade e genética de populações", "", "", false, false],
  ["SSA3V1-Q89", "SSA 3 — Processo 2025", 89, "itens/89_fisica_ssa3_2025.png", "Física", 245, 219, 5.2, "Capacitores: associação de capacitores", "Cobrar capacitância equivalente em associação em série.", "", false, false],
  ["SSA3V1-Q90", "SSA 3 — Processo 2025", 90, "itens/90_biologia_ssa3_2025.png", "Biologia", 334, 153, 36.2, "Dinâmica de populações, conservação e recuperação de ecossistemas", "", "", true, false],
  ["SSA3V1-Q91", "SSA 3 — Processo 2025", 91, "itens/91_fisica_ssa3_2025.png", "Física", 135, 113, 4.4, "Natureza ondulatória da matéria e dualidade onda-partícula", "", "", false, false],
  ["SSA3V1-Q92", "SSA 3 — Processo 2025", 92, "itens/92_quimica_ssa3_2025.png", "Química", 183, 109, 14.8, "Eletroquímica: pilhas e eletrólise", "Cobrar pilhas e diferença de potencial.", "", false, false],
  ["SSA3V1-Q93", "SSA 3 — Processo 2025", 93, "itens/93_quimica_ssa3_2025.png", "Química", 276, 148, 25.6, "Química e meio ambiente: relações de sustentabilidade", "Cobrar transformação química associada a poluente atmosférico.", "", false, false],
  ["SSA3V1-Q94", "SSA 3 — Processo 2025", 94, "itens/94_quimica_ssa3_2025.png", "Química", 149, 54, 19.0, "Isomeria", "Cobrar isomeria plana de função.", "", false, false],
  ["SSA3V1-Q95", "SSA 3 — Processo 2025", 95, "itens/95_biologia_ssa3_2025.png", "Biologia", 325, 136, 37.8, "Biotecnologia e sistemática", "Cobrar cladograma pela ancestralidade compartilhada.", "", true, false],
  ["SSA3V1-RED", "SSA 3 — Processo 2025", '', "", "Redação", '', '', '', "", "", "", false, false],
  ["SSA3V2-Q01", "SSA 3 — Processo 2026", 1, "itens/01_portugues_ssa3_2026.png", "Português", 225, 78, 29.4, "Literatura contemporânea impressa e digital", "Usar texto de autoria recifense e cobrar voz narrativa ou efeito de sentido.", "", true, false],
  ["SSA3V2-Q02", "SSA 3 — Processo 2026", 2, "itens/02_portugues_ssa3_2026.png", "Português", 210, 75, 27.0, "Campo da vida pessoal: perfil profissional digital e seleção lexical", "", "", true, false],
  ["SSA3V2-Q03", "SSA 3 — Processo 2026", 3, "itens/03_portugues_ssa3_2026.png", "Português", 237, 139, 19.6, "Análise de obras e textos significativos da literatura brasileira", "", "Carolina Maria de Jesus — Quarto de despejo", false, false],
  ["SSA3V2-Q04", "SSA 3 — Processo 2026", 4, "itens/04_portugues_ssa3_2026.png", "Português", 539, 441, 19.6, "Campo da vida pública: argumentação em carta aberta", "", "", false, false],
  ["SSA3V2-Q05", "SSA 3 — Processo 2026", 5, "itens/05_portugues_ssa3_2026.png", "Português", 217, 154, 12.6, "Formação sociolinguística do português brasileiro", "", "", false, false],
  ["SSA3V2-Q06", "SSA 3 — Processo 2026", 6, "itens/06_portugues_ssa3_2026.png", "Português", 319, 105, 42.8, "Campo jornalístico-midiático: reconfiguração de gêneros entre impresso e rede social", "", "", false, false],
  ["SSA3V2-Q07", "SSA 3 — Processo 2026", 7, "itens/07_portugues_ssa3_2026.png", "Português", 360, 278, 16.4, "Literatura brasileira indígena e contemporânea", "", "Ailton Krenak — Futuro ancestral", true, false],
  ["SSA3V2-Q08", "SSA 3 — Processo 2026", 8, "itens/08_portugues_ssa3_2026.png", "Português", 425, 240, 37.0, "Análise de obras da literatura brasileira contemporânea", "", "Itamar Vieira Júnior — Torto arado", false, false],
  ["SSA3V2-Q09", "SSA 3 — Processo 2026", 9, "itens/09_portugues_ssa3_2026.png", "Português", 274, 216, 11.6, "Análise de obras significativas da literatura brasileira", "Cobrar o conto urbano pelo registro coloquial.", "Mário de Andrade — Vestida de preto e outros contos", false, false],
  ["SSA3V2-Q10", "SSA 3 — Processo 2026", 10, "itens/10_portugues_ssa3_2026.png", "Português", 318, 248, 14.0, "Visões de mundo e contexto de produção nas obras literárias", "Cobrar narrador e ponto de vista.", "Guimarães Rosa — Recado do morro", false, false],
  ["SSA3V2-Q11", "SSA 3 — Processo 2026", 11, "itens/11_portugues_ssa3_2026.png", "Português", 197, 144, 10.6, "Efeitos de sentido dos recursos linguísticos e multissemióticos", "", "", true, false],
  ["SSA3V2-Q12", "SSA 3 — Processo 2026", 12, "itens/12_portugues_ssa3_2026.png", "Português", 175, 94, 16.2, "Modo imperativo e estratégias de impessoalização em textos da vida pública", "", "", true, false],
  ["SSA3V2-Q13", "SSA 3 — Processo 2026", 13, "itens/13_portugues_ssa3_2026.png", "Português", 244, 193, 10.2, "Literatura contemporânea impressa e digital", "", "", false, false],
  ["SSA3V2-Q14", "SSA 3 — Processo 2026", 14, "itens/14_portugues_ssa3_2026.png", "Português", 345, 263, 16.4, "Checagem de fatos no jornalismo: transparência, objetividade e metodologia", "", "", false, false],
  ["SSA3V2-Q15", "SSA 3 — Processo 2026", 15, "itens/15_portugues_ssa3_2026.png", "Português", 194, 149, 9.0, "Aspectos estéticos, estilísticos e discursivos das obras", "Cobrar a estrutura fragmentária da narrativa.", "Clarice Lispector — A paixão segundo G.H.", false, false],
  ["SSA3V2-Q16", "SSA 3 — Processo 2026", 16, "itens/16_portugues_ssa3_2026.png", "Português", 437, 284, 30.6, "Discurso reportado e verbos de elocução em resenha", "", "", false, false],
  ["SSA3V2-Q17", "SSA 3 — Processo 2026", 17, "itens/17_portugues_ssa3_2026.png", "Português", '', '', 3.2, "Obras significativas e suas diferentes matrizes culturais", "Cobrar oralidade, ritmo e matrizes populares na poesia contemporânea pernambucana.", "Cida Pedrosa — Solo para vilarejo", true, false],
  ["SSA3V2-Q18I", "SSA 3 — Processo 2026", 18, "itens/18_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 77, 36, 8.2, "Modalização e posicionamento autoral em texto argumentativo", "Bloco de 3: um texto-base para Q18I–Q20I. Usar texto sobre inovação no Semiárido e cobrar a tese central.", "", false, false],
  ["SSA3V2-Q19I", "SSA 3 — Processo 2026", 19, "itens/19_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 130, 22, 21.6, "Marcadores discursivos de certeza e identificação de posicionamento", "", "", false, false],
  ["SSA3V2-Q20I", "SSA 3 — Processo 2026", 20, "itens/20_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 358, 20, 67.6, "Gramática em contexto: advérbios, conectores e relações lógico-semânticas", "", "", false, false],
  ["SSA3V2-Q21I", "SSA 3 — Processo 2026", 21, "itens/21_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 252, 20, 46.4, "Integração de textos multimodais e propósito comunicativo", "Bloco de 2: novo texto-base para Q21I–Q22I.", "", false, false],
  ["SSA3V2-Q22I", "SSA 3 — Processo 2026", 22, "itens/22_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 158, 18, 28.0, "Inferência e humor em tiras sobre inteligência artificial", "", "", false, false],
  ["SSA3V2-Q23I", "SSA 3 — Processo 2026", 23, "itens/23_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 397, 24, 74.6, "Falsos cognatos e sentido lexical em contexto", "", "", false, false],
  ["SSA3V2-Q18E", "SSA 3 — Processo 2026", 18, "itens/18_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 98, 14, 16.8, "Identificação do objetivo comunicativo em notícia", "", "", false, false],
  ["SSA3V2-Q19E", "SSA 3 — Processo 2026", 19, "itens/19_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 69, 19, 10.0, "Sentido contextual de locuções indefinidas", "", "", true, false],
  ["SSA3V2-Q20E", "SSA 3 — Processo 2026", 20, "itens/20_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 116, 13, 20.6, "Ironia e jogo interlinguístico em tira", "", "", false, false],
  ["SSA3V2-Q21E", "SSA 3 — Processo 2026", 21, "itens/21_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 148, 13, 27.0, "Gramática em contexto: pronomes complemento, classes de palavras e pontuação", "", "", true, false],
  ["SSA3V2-Q22E", "SSA 3 — Processo 2026", 22, "itens/22_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 81, 9, 14.4, "Leitura e interpretação de dados em gráfico", "", "", false, false],
  ["SSA3V2-Q23E", "SSA 3 — Processo 2026", 23, "itens/23_lingua_estrangeira_ssa3_2026.png", "Língua estrangeira", 114, 18, 19.2, "Paráfrase de título e marcas de previsão", "", "", false, false],
  ["SSA3V2-Q24", "SSA 3 — Processo 2026", 24, "itens/24_sociologia_ssa3_2026.png", "Sociologia", 152, 31, 24.2, "A liberdade, direitos humanos e o pensamento filosófico", "", "", true, false],
  ["SSA3V2-Q25", "SSA 3 — Processo 2026", 25, "itens/25_sociologia_ssa3_2026.png", "Sociologia", 163, 63, 20.0, "Relações sociais e mundo do trabalho no sistema neoliberal", "Cobrar plataformização do trabalho no polo tecnológico do Recife.", "", false, false],
  ["SSA3V2-Q26", "SSA 3 — Processo 2026", 26, "itens/26_sociologia_ssa3_2026.png", "Sociologia", 81, 48, 6.6, "Movimentos sociais negros e questões femininas nas Américas", "", "", true, false],
  ["SSA3V2-Q27", "SSA 3 — Processo 2026", 27, "itens/27_sociologia_ssa3_2026.png", "Sociologia", 241, 178, 12.6, "Movimentos sociais negros e questões femininas nas Américas", "", "", false, false],
  ["SSA3V2-Q28", "SSA 3 — Processo 2026", 28, "itens/28_geografia_ssa3_2026.png", "Geografia", 204, 46, 31.6, "Aspectos socioambientais e relações de sustentabilidade", "Cobrar desertificação no Semiárido nordestino.", "", true, false],
  ["SSA3V2-Q29", "SSA 3 — Processo 2026", 29, "itens/29_geografia_ssa3_2026.png", "Geografia", 195, 94, 20.2, "Dinâmica dos territórios urbanos e rurais", "Cobrar metropolização do Recife e desigualdade socioespacial.", "", false, false],
  ["SSA3V2-Q30", "SSA 3 — Processo 2026", 30, "itens/30_sociologia_ssa3_2026.png", "Sociologia", 106, 71, 7.0, "Política, cultura e manifestações culturais no Brasil", "Cobrar maracatu, frevo ou coco como identidade e resistência.", "", false, false],
  ["SSA3V2-Q31", "SSA 3 — Processo 2026", 31, "itens/31_geografia_ssa3_2026.png", "Geografia", 121, 27, 18.8, "Bipolarização do mundo, Guerra Fria e os socialismos", "", "", true, false],
  ["SSA3V2-Q32", "SSA 3 — Processo 2026", 32, "itens/32_geografia_ssa3_2026.png", "Geografia", 174, 140, 6.8, "Aspectos socioambientais e relações de sustentabilidade", "", "", false, false],
  ["SSA3V2-Q33", "SSA 3 — Processo 2026", 33, "itens/33_geografia_ssa3_2026.png", "Geografia", 267, 87, 36.0, "Nova ordem mundial e processo de globalização", "", "", true, false],
  ["SSA3V2-Q34", "SSA 3 — Processo 2026", 34, "itens/34_historia_ssa3_2026.png", "História", 127, 82, 9.0, "Crise do Império e advento da República", "", "", false, false],
  ["SSA3V2-Q35", "SSA 3 — Processo 2026", 35, "itens/35_sociologia_ssa3_2026.png", "Sociologia", 68, 44, 4.8, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", true, false],
  ["SSA3V2-Q36", "SSA 3 — Processo 2026", 36, "itens/36_sociologia_ssa3_2026.png", "História", 167, 117, 10.0, "Conservadorismo e fascismos nos séculos XX e XXI", "Cobrar autoritarismo, ultranacionalismo e construção do inimigo nos fascismos.", "", false, false],
  ["SSA3V2-Q37", "SSA 3 — Processo 2026", 37, "itens/37_sociologia_ssa3_2026.png", "História", 152, 135, 3.4, "As duas guerras mundiais e os conflitos do século XX", "Cobrar causas e consequências da Segunda Guerra Mundial a partir de documento histórico.", "", false, false],
  ["SSA3V2-Q38", "SSA 3 — Processo 2026", 38, "itens/38_geografia_ssa3_2026.png", "Geografia", 80, 23, 11.4, "Nova ordem mundial e processo de globalização", "", "", true, false],
  ["SSA3V2-Q39", "SSA 3 — Processo 2026", 39, "itens/39_sociologia_ssa3_2026.png", "Sociologia", 125, 53, 14.4, "O pensamento político do mundo ocidental", "", "", false, false],
  ["SSA3V2-Q40", "SSA 3 — Processo 2026", 40, "itens/40_historia_ssa3_2026.png", "História", 135, 84, 10.2, "Descolonização, movimentos de libertação nacional e conflitos globais", "", "", false, false],
  ["SSA3V2-Q41", "SSA 3 — Processo 2026", 41, "itens/41_geografia_ssa3_2026.png", "Geografia", 78, 38, 8.0, "Aspectos socioambientais e relações de sustentabilidade", "", "", true, false],
  ["SSA3V2-Q42", "SSA 3 — Processo 2026", 42, "itens/42_filosofia_ssa3_2026.png", "Filosofia", 215, 58, 31.4, "Ética no mundo contemporâneo", "", "", false, false],
  ["SSA3V2-Q43", "SSA 3 — Processo 2026", 43, "itens/43_historia_ssa3_2026.png", "História", 147, 91, 11.2, "Ditaduras e processos sociais nos séculos XX e XXI", "Cobrar resistência à ditadura em Pernambuco.", "", false, false],
  ["SSA3V2-Q44", "SSA 3 — Processo 2026", 44, "itens/44_geografia_ssa3_2026.png", "Geografia", 202, 62, 28.0, "Atividades econômicas no campo e suas relações com a cidade", "Cobrar fruticultura irrigada no Vale do São Francisco.", "", true, false],
  ["SSA3V2-Q45", "SSA 3 — Processo 2026", 45, "itens/45_sociologia_ssa3_2026.png", "Sociologia", 130, 89, 8.2, "Relações sociais e mundo do trabalho no sistema neoliberal", "", "", false, false],
  ["SSA3V2-Q46", "SSA 3 — Processo 2026", 46, "itens/46_matematica_ssa3_2026.png", "Matemática", 207, 69, 27.6, "Análise de gráficos e diagramas: histograma e box plot", "Comparar dados do Agreste e do Sertão pernambucano em histograma ou box plot.", "", false, false],
  ["SSA3V2-Q47", "SSA 3 — Processo 2026", 47, "itens/47_matematica_ssa3_2026.png", "Matemática", 38, 15, 4.6, "Geometria analítica: representações algébricas e gráficas", "", "", false, false],
  ["SSA3V2-Q48", "SSA 3 — Processo 2026", 48, "itens/48_matematica_ssa3_2026.png", "Matemática", 55, 32, 4.6, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q49", "SSA 3 — Processo 2026", 49, "itens/49_matematica_ssa3_2026.png", "Matemática", 46, 25, 4.2, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q50", "SSA 3 — Processo 2026", 50, "itens/50_matematica_ssa3_2026.png", "Matemática", 114, 81, 6.6, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V2-Q51", "SSA 3 — Processo 2026", 51, "itens/51_matematica_ssa3_2026.png", "Matemática", 238, 58, 36.0, "Análise de gráficos e diagramas: histograma e box plot", "", "", true, false],
  ["SSA3V2-Q52", "SSA 3 — Processo 2026", 52, "itens/52_matematica_ssa3_2026.png", "Matemática", 38, 22, 3.2, "Geometria analítica: equação da reta", "", "", false, false],
  ["SSA3V2-Q53", "SSA 3 — Processo 2026", 53, "itens/53_matematica_ssa3_2026.png", "Matemática", 28, 13, 3.0, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q54", "SSA 3 — Processo 2026", 54, "itens/54_matematica_ssa3_2026.png", "Matemática", 31, 9, 4.4, "Razão e proporção: Escala", "Cobrar cálculo de escala em mapa ou modelo.", "", false, false],
  ["SSA3V2-Q55", "SSA 3 — Processo 2026", 55, "itens/55_matematica_ssa3_2026.png", "Matemática", 109, 45, 12.8, "Funções seno, cosseno e tangente", "", "", true, false],
  ["SSA3V2-Q56", "SSA 3 — Processo 2026", 56, "itens/56_matematica_ssa3_2026.png", "Matemática", 116, 38, 15.6, "Análise de gráficos e diagramas: histograma e box plot", "", "", true, false],
  ["SSA3V2-Q57", "SSA 3 — Processo 2026", 57, "itens/57_matematica_ssa3_2026.png", "Matemática", 153, 127, 5.2, "Geometria analítica: representações algébricas e gráficas", "", "", true, false],
  ["SSA3V2-Q58", "SSA 3 — Processo 2026", 58, "itens/58_matematica_ssa3_2026.png", "Matemática", 115, 96, 3.8, "Geometria analítica: equação da circunferência", "", "", false, false],
  ["SSA3V2-Q59", "SSA 3 — Processo 2026", 59, "itens/59_matematica_ssa3_2026.png", "Matemática", 162, 89, 14.6, "Porcentagem: aumentos e descontos percentuais sucessivos", "", "", false, false],
  ["SSA3V2-Q60", "SSA 3 — Processo 2026", 60, "itens/60_matematica_ssa3_2026.png", "Matemática", 27, 10, 3.4, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q61", "SSA 3 — Processo 2026", 61, "itens/61_matematica_ssa3_2026.png", "Matemática", 43, 11, 6.4, "Triângulos: congruência e semelhança de triângulos", "", "", false, false],
  ["SSA3V2-Q62", "SSA 3 — Processo 2026", 62, "itens/62_matematica_ssa3_2026.png", "Matemática", 91, 71, 4.0, "Probabilidade da união, da intersecção e condicional", "Cobrar independência entre eventos.", "", false, false],
  ["SSA3V2-Q63", "SSA 3 — Processo 2026", 63, "itens/63_matematica_ssa3_2026.png", "Matemática", 146, 68, 15.6, "Funções seno, cosseno e tangente", "", "", false, false],
  ["SSA3V2-Q64", "SSA 3 — Processo 2026", 64, "itens/64_matematica_ssa3_2026.png", "Matemática", 189, 91, 19.6, "Relações métricas e trigonométricas no triângulo retângulo", "Cobrar trigonometria em topografia do Sertão.", "", true, false],
  ["SSA3V2-Q65", "SSA 3 — Processo 2026", 65, "itens/65_matematica_ssa3_2026.png", "Matemática", 119, 99, 4.0, "Lei dos senos e lei dos cossenos em problemas de triangulação", "", "", false, false],
  ["SSA3V2-Q66", "SSA 3 — Processo 2026", 66, "itens/66_matematica_ssa3_2026.png", "Matemática", 205, 185, 4.0, "Relações métricas e trigonométricas no triângulo retângulo", "", "", true, false],
  ["SSA3V2-Q67", "SSA 3 — Processo 2026", 67, "itens/67_matematica_ssa3_2026.png", "Matemática", 225, 127, 19.6, "Probabilidade da união, da intersecção e condicional", "", "", false, false],
  ["SSA3V2-Q68", "SSA 3 — Processo 2026", 68, "itens/68_matematica_ssa3_2026.png", "Matemática", 122, 32, 18.0, "Razão e proporção", "", "", true, false],
  ["SSA3V2-Q69", "SSA 3 — Processo 2026", 69, "itens/69_biologia_ssa3_2026.png", "Biologia", 155, 57, 19.6, "Biotecnologia e sistemática", "", "", false, false],
  ["SSA3V2-Q70", "SSA 3 — Processo 2026", 70, "itens/70_quimica_ssa3_2026.png", "Química", 194, 61, 26.6, "Eletroquímica: pilhas e eletrólise", "Cobrar corrosão eletroquímica em ambiente litorâneo.", "", true, false],
  ["SSA3V2-Q71", "SSA 3 — Processo 2026", 71, "itens/71_fisica_ssa3_2026.png", "Física", 324, 303, 4.2, "Fenômenos oscilatórios e ondulatórios", "", "", true, false],
  ["SSA3V2-Q72", "SSA 3 — Processo 2026", 72, "itens/72_quimica_ssa3_2026.png", "Química", 114, 70, 8.8, "Reações Orgânicas: Substituição, Adição, Eliminação e Oxirredução", "", "", false, false],
  ["SSA3V2-Q73", "SSA 3 — Processo 2026", 73, "itens/73_biologia_ssa3_2026.png", "Biologia", 89, 38, 10.2, "Evidências da evolução e fatores evolutivos", "Cobrar seleção natural em um caso de resistência.", "", true, false],
  ["SSA3V2-Q74", "SSA 3 — Processo 2026", 74, "itens/74_biologia_ssa3_2026.png", "Biologia", 142, 104, 7.6, "Relações entre os seres vivos", "", "", false, false],
  ["SSA3V2-Q75", "SSA 3 — Processo 2026", 75, "itens/75_fisica_ssa3_2026.png", "Física", 136, 89, 9.4, "Energia potencial elétrica e potencial elétrico", "Cobrar trabalho elétrico entre pontos de potenciais diferentes.", "", true, false],
  ["SSA3V2-Q76", "SSA 3 — Processo 2026", 76, "itens/76_fisica_ssa3_2026.png", "Física", 274, 251, 4.6, "Circuitos elétricos: Lei de Ohm, potência e consumo de energia", "", "", false, false],
  ["SSA3V2-Q77", "SSA 3 — Processo 2026", 77, "itens/77_biologia_ssa3_2026.png", "Biologia", 268, 146, 24.4, "Evidências da evolução e fatores evolutivos", "", "", true, false],
  ["SSA3V2-Q78", "SSA 3 — Processo 2026", 78, "itens/78_quimica_ssa3_2026.png", "Química", 123, 86, 7.4, "Propriedades dos compostos orgânicos", "", "", false, false],
  ["SSA3V2-Q79", "SSA 3 — Processo 2026", 79, "itens/79_quimica_ssa3_2026.png", "Química", 144, 48, 19.2, "Propriedades dos compostos orgânicos", "", "", true, false],
  ["SSA3V2-Q80", "SSA 3 — Processo 2026", 80, "itens/80_fisica_ssa3_2026.png", "Física", 286, 262, 4.8, "Astronomia: teoria do Big Bang e expansão do Universo", "", "", false, false],
  ["SSA3V2-Q81", "SSA 3 — Processo 2026", 81, "itens/81_quimica_ssa3_2026.png", "Química", 180, 46, 26.8, "Isomeria", "", "", false, false],
  ["SSA3V2-Q82", "SSA 3 — Processo 2026", 82, "itens/82_biologia_ssa3_2026.png", "Biologia", 329, 209, 24.0, "Noções de probabilidade e genética de populações", "Calcular frequências alélicas em populações do bioma Caatinga.", "", false, false],
  ["SSA3V2-Q83", "SSA 3 — Processo 2026", 83, "itens/83_biologia_ssa3_2026.png", "Biologia", 224, 108, 23.2, "Tecnologia do DNA recombinante, células-tronco e aspectos éticos", "", "", true, false],
  ["SSA3V2-Q84", "SSA 3 — Processo 2026", 84, "itens/84_quimica_ssa3_2026.png", "Química", 201, 64, 27.4, "Eletroquímica: pilhas e eletrólise", "", "", false, false],
  ["SSA3V2-Q85", "SSA 3 — Processo 2026", 85, "itens/85_fisica_ssa3_2026.png", "Física", 295, 132, 32.6, "Relatividade Restrita: postulados e dilatação temporal", "", "", false, false],
  ["SSA3V2-Q86", "SSA 3 — Processo 2026", 86, "itens/86_quimica_ssa3_2026.png", "Química", 210, 93, 23.4, "Química e meio ambiente: relações de sustentabilidade", "", "", false, false],
  ["SSA3V2-Q87", "SSA 3 — Processo 2026", 87, "itens/87_biologia_ssa3_2026.png", "Biologia", 317, 192, 25.0, "Problemas ambientais: mudanças climáticas, desmatamento e poluição", "Relacionar dados de poluição do rio Capibaribe a causas e medidas de mitigação.", "", false, false],
  ["SSA3V2-Q88", "SSA 3 — Processo 2026", 88, "itens/88_fisica_ssa3_2026.png", "Física", 132, 101, 6.2, "Efeito fotoelétrico e quantização da energia", "Cobrar frequência de corte e energia do fóton no efeito fotoelétrico.", "", true, false],
  ["SSA3V2-Q89", "SSA 3 — Processo 2026", 89, "itens/89_biologia_ssa3_2026.png", "Biologia", 129, 70, 11.8, "Herança e determinação do sexo e cromossomos sexuais", "", "", false, false],
  ["SSA3V2-Q90", "SSA 3 — Processo 2026", 90, "itens/90_quimica_ssa3_2026.png", "Química", 194, 94, 20.0, "Isomeria", "", "", true, false],
  ["SSA3V2-Q91", "SSA 3 — Processo 2026", 91, "itens/91_biologia_ssa3_2026.png", "Biologia", 267, 169, 19.6, "Ciclos biogeoquímicos", "", "", false, false],
  ["SSA3V2-Q92", "SSA 3 — Processo 2026", 92, "itens/92_quimica_ssa3_2026.png", "Química", 188, 84, 20.8, "Eletroquímica: pilhas e eletrólise", "Cobrar eletrólise aquosa ou ígnea.", "", false, false],
  ["SSA3V2-Q93", "SSA 3 — Processo 2026", 93, "itens/93_fisica_ssa3_2026.png", "Física", 201, 172, 5.8, "Indução magnética: Leis de Faraday e Lenz", "", "", true, false],
  ["SSA3V2-Q94", "SSA 3 — Processo 2026", 94, "itens/94_quimica_ssa3_2026.png", "Química", 228, 102, 25.2, "Macromoléculas naturais e sintéticas: composição e função biológica", "", "", false, false],
  ["SSA3V2-Q95", "SSA 3 — Processo 2026", 95, "itens/95_fisica_ssa3_2026.png", "Física", 192, 182, 2.0, "Capacitores: associação de capacitores", "", "", false, false],
  ["SSA3V2-RED", "SSA 3 — Processo 2026", '', "", "Redação", '', '', '', "", "", "", false, false],
];


function preencherConteudoSSA3() {
  var ss = SpreadsheetApp.getActive();
  var aba = ss.getSheetByName('SSA3');
  if (!aba) throw new Error('Aba SSA3 não encontrada — rode antes o arquivo 02.');

  var cab = aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0]
    .map(function (v) { return String(v).trim(); });

  // Casamento de cabeçalho por normalização (sem acento, sem caixa, sem
  // pontuação): os rótulos reais da planilha divergem do texto do plano —
  // "LEVE SUGESTÃO do item" (não "Leve sugestão pro item") e "Imagem? " com
  // espaço no fim. Comparar string crua quebra a cada ajuste do coordenador.
  function normalizar(v) {
    return String(v || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }
  var indicePorNome = {};
  cab.forEach(function (h, i) { indicePorNome[normalizar(h)] = i + 1; });
  var mapa = {};
  ['ID', 'Prova-espelho', 'Item do espelho', 'Print do espelho', 'Matéria',
   'Palavras (total)', 'Palavras s/ alternativas', 'Média palavras/alternativa',
   'Conteúdo planejado', 'LEVE SUGESTÃO do item', 'Obra', 'Imagem?', '2 ou + textos'
  ].forEach(function (h) {
    var col = indicePorNome[normalizar(h)];
    if (!col) throw new Error('Cabeçalho equivalente a "' + h + '" não encontrado na aba SSA3: ' + JSON.stringify(cab));
    mapa[h] = col;
  });

  var ultimaLinha = aba.getLastRow();
  var ids = aba.getRange(2, mapa['ID'], ultimaLinha - 1, 1).getValues();
  var idParaLinha = {};
  for (var i = 0; i < ids.length; i++) {
    if (ids[i][0]) idParaLinha[String(ids[i][0]).trim()] = i + 2;
  }

  var naoEncontrados = [];
  C4_DADOS.forEach(function (d) {
    var linha = idParaLinha[d[0]];
    if (!linha) { naoEncontrados.push(d[0]); return; }
    // Escrita SEMPRE incondicional: a aba nasceu de um copyTo da SSA2, então a
    // célula "vazia" na verdade tem o dado da SSA2 por baixo. Um `if (d[x])`
    // aqui deixa o texto antigo aparecendo como se fosse do SSA3.
    aba.getRange(linha, mapa['Prova-espelho']).setValue(d[1]);
    aba.getRange(linha, mapa['Item do espelho']).setValue(d[2]);
    aba.getRange(linha, mapa['Print do espelho']).setValue(d[3]);
    aba.getRange(linha, mapa['Matéria']).setValue(d[4]);
    aba.getRange(linha, mapa['Palavras (total)']).setValue(d[5]);
    aba.getRange(linha, mapa['Palavras s/ alternativas']).setValue(d[6]);
    aba.getRange(linha, mapa['Média palavras/alternativa']).setValue(d[7]);
    aba.getRange(linha, mapa['Conteúdo planejado']).setValue(d[8]);
    aba.getRange(linha, mapa['LEVE SUGESTÃO do item']).setValue(d[9]);
    aba.getRange(linha, mapa['Obra']).setValue(d[10]);
    aba.getRange(linha, mapa['Imagem?']).setValue(d[11]);
    aba.getRange(linha, mapa['2 ou + textos']).setValue(d[12]);
  });

  SpreadsheetApp.flush();
  var msg = 'Conteúdo escrito em ' + (C4_DADOS.length - naoEncontrados.length) + ' de ' + C4_DADOS.length + ' linhas.';
  if (naoEncontrados.length) msg += ' IDs não encontrados na aba (rode o 02 de novo?): ' + naoEncontrados.join(', ');
  ss.toast(msg, 'SSA 3 — Etapa E-H', 10);
  Logger.log(msg);
}
