/**
 * RECALIBRAÇÃO do conteúdo planejado da aba SSA3 — gerado em 2026-08-01 por
 * simulados/simulado_03_ssa3/planejamento/montar_recalibracao_ssa3.py.
 * NÃO EDITE ESTE ARQUIVO À MÃO: mexa em plano_recalibracao_ssa3.py e rode o
 * gerador de novo.
 *
 * Ponto de entrada: recalibrarConteudoSSA3()
 *
 * O que escreve, casando por ID (nunca por posição de linha):
 *   - Conteúdo planejado  → tópico do ANEXO V do manual do candidato 2027
 *   - LEVE SUGESTÃO do item
 *   - Obra
 *   - Texto autoral?      → TRUE quando texto e/ou imagem são 100% da banca
 *
 * O que NÃO toca: Matéria, Prova-espelho, Item do espelho, Print, Palavras,
 * Média por alternativa, Imagem?, 2 ou + textos, Nº do criador, Criador,
 * Feito, Pronto, R$, Original. Tudo isso é dado do espelho ou trabalho humano.
 *
 * Também desenha a borda dos BLOCOS DE TEXTO (um texto-base servindo a vários
 * itens consecutivos) na coluna da leve sugestão — sem merge(), que quebra a
 * formatação condicional e trava a ordenação.
 *
 * Roda a partir da planilha "Pagamentos das questões": alcança a aba SSA3 na
 * control_ssa_1_e_2 lendo o IMPORTRANGE da aba SSA1. Se você abrir o editor de
 * script já pela control, troque fx6_abaSSA3_ por getSheetByName('SSA3').
 */

var RECAL_DADOS = [
  {
    "id": "SSA3V1-Q01",
    "conteudo": "Textos da esfera política: implícitos, modalizadores e estratégias argumentativas",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q02",
    "conteudo": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "sugestao": "Ponto de vista da narração e construção do protagonista em A visão das plantas.",
    "obra": "Djaimilia Pereira de Almeida — A visão das plantas",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q03",
    "conteudo": "Características dos textos jornalísticos em meio digital: multimodalidade, interatividade e hipertextualidade",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q04",
    "conteudo": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "sugestao": "Memória, ancestralidade e herança da escravidão em Ponciá Vicêncio.",
    "obra": "Conceição Evaristo — Ponciá Vicêncio",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q05",
    "conteudo": "Relações de intertextualidade e interdiscursividade: paráfrase, citação, epígrafe, alusão e paródia",
    "sugestao": "Dois textos em diálogo. Pedir a relação intertextual nomeada: paráfrase, alusão, epígrafe ou paródia.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q06",
    "conteudo": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "sugestao": "O mito nacional e o eu lírico coletivo em Mensagem.",
    "obra": "Fernando Pessoa — Mensagem",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q09",
    "conteudo": "Estéticas pré-modernistas, modernistas e pós-modernistas: assimilações, rupturas e permanências",
    "sugestao": "Mesmo texto do item 10, de Vestida de preto. Cobrar a ruptura modernista: coloquialidade brasileira e quebra da sintaxe de escola.",
    "obra": "Mário de Andrade — Vestida de preto e outros contos",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q10",
    "conteudo": "Estéticas pré-modernistas, modernistas e pós-modernistas: assimilações, rupturas e permanências",
    "sugestao": "Mesmo texto do item 9, com um segundo texto para contraste. Cobrar o que o conto conserva da narrativa pré-modernista.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q11",
    "conteudo": "Formação sociolinguística do português brasileiro: valores sociais, variação e preconceito linguístico",
    "sugestao": "Recado do morro como base. Valor social do falar sertanejo e preconceito linguístico.",
    "obra": "Guimarães Rosa — Recado do morro",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q12",
    "conteudo": "Efeitos de sentido dos recursos linguísticos e multissemióticos",
    "sugestao": "Charge ou tirinha de veículo pernambucano. Cobrar o efeito de sentido do recurso multissemiótico.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q14",
    "conteudo": "Aspectos linguísticos do português brasileiro: modalizadores e estratégias de impessoalização",
    "sugestao": "A paixão segundo G.H. como base, com pergunta linguística: modalizadores e impessoalização na voz da narradora.",
    "obra": "Clarice Lispector — A paixão segundo G.H.",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q15",
    "conteudo": "Estudo de elementos lexicais: ambiguidade, expressividade, coesão lexical e progressão",
    "sugestao": "Coesão lexical e progressão do texto.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q16",
    "conteudo": "Literatura de autoria feminina local e regional",
    "sugestao": "Solo para vilarejo, de Cida Pedrosa. O vilarejo pernambucano como espaço poético.",
    "obra": "Cida Pedrosa — Solo para vilarejo",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q17",
    "conteudo": "Leitura e análise das especificidades dos gêneros de divulgação científica",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q18I",
    "conteudo": "Leitura de textos multissemióticos em língua inglesa: diversidade, identidade e respeito",
    "sugestao": "Um texto multissemiótico serve aos itens 18, 19 e 20. Aqui, compreensão global: diversidade e identidade.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q19I",
    "conteudo": "Análise linguística: processos de formação de palavras, cognates, false cognates e idioms",
    "sugestao": "Mesmo texto do item 18. Formação de palavras, cognates e false cognates.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q20I",
    "conteudo": "Análise linguística: tempos verbais compostos (Present Perfect, Past Perfect) e linking words",
    "sugestao": "Mesmo texto do item 18. Present Perfect, Past Perfect e linking words.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q21I",
    "conteudo": "Significados literais e implícitos em gêneros literários (poems, lyrics, novels e plays)",
    "sugestao": "Um trecho literário, poem ou lyrics, serve aos itens 21 e 22. Aqui, sentido implícito e conotação.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q22I",
    "conteudo": "Análise linguística: modal verbs, phrasal verbs e collocations",
    "sugestao": "Mesmo texto do item 21. Modal verbs, phrasal verbs e collocations.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q23I",
    "conteudo": "Letramento crítico e temas contemporâneos transversais em língua inglesa",
    "sugestao": "Tema transversal de meio ambiente ou de ciência e tecnologia.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q18E",
    "conteudo": "Estrutura e funcionamento de textos dissertativos e expositivos em língua espanhola",
    "sugestao": "Um texto expositivo serve aos itens 18 e 19. Aqui, estrutura e progressão do texto.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q19E",
    "conteudo": "Relações de temporalidade em ações passadas: estrutura e funcionamento dos tempos pretéritos",
    "sugestao": "Mesmo texto do item 18. Tempos pretéritos e a temporalidade das ações narradas.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q20E",
    "conteudo": "Função de marcadores e conectores linguísticos para a coesão e a coerência textual",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q21E",
    "conteudo": "Falsos cognatos e relações de sentido construídas pelo processo de formação de palavras",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q22E",
    "conteudo": "Efeitos de sentido provocados pelo uso de determinadas palavras ou expressões",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q23E",
    "conteudo": "Meio ambiente e consumo, Direitos Humanos e temas científicos no universo hispanofalante",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q07",
    "conteudo": "Política, cultura e manifestações culturais no Brasil durante os séculos XX e XXI",
    "sugestao": "Manifestação cultural popular brasileira, com as duas imagens como objeto de análise.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q08",
    "conteudo": "Questões femininas, movimentos sociais negros e manifestações culturais nas Américas nos séculos XX e XXI",
    "sugestao": "Movimento social negro nas Américas.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q13",
    "conteudo": "Relações sociais no mundo capitalista contemporâneo: o sistema neoliberal",
    "sugestao": "Precarização e uberização do trabalho sob o neoliberalismo.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q24",
    "conteudo": "Relações sociais e mundo do trabalho: novas tecnologias, impactos populacionais e garantia de direitos",
    "sugestao": "Tecnologia e garantia de direitos no mundo do trabalho.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q28",
    "conteudo": "Identidade e reconhecimento dos diferentes grupos populacionais",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q30",
    "conteudo": "O pensamento político do mundo ocidental: liberalismo e neoliberalismo",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q34",
    "conteudo": "As lutas operárias ao longo do tempo: a relação entre história e sociedade",
    "sugestao": "Ligas Camponesas de Francisco Julião, na Zona da Mata.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q36",
    "conteudo": "Revolução Francesa e a Declaração dos Direitos do Homem e do Cidadão",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q42",
    "conteudo": "O Antropoceno: o impacto do homem sobre o planeta e o futuro da humanidade",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q25",
    "conteudo": "Constituição e dinâmica dos territórios urbanos e rurais: campo, cidade e natureza em diferentes escalas",
    "sugestao": "Um texto ou mapa sobre metropolização serve aos itens 25 e 26. Aqui, a dinâmica urbano-rural.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q26",
    "conteudo": "Processo de globalização: aspectos econômicos, populacionais, ambientais, políticos e culturais em múltiplas escalas",
    "sugestao": "Mesma base do item 25. Globalização e a articulação entre a escala local e a mundial.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q29",
    "conteudo": "Aspectos socioambientais decorrentes das transformações da natureza pelo trabalho humano no campo",
    "sugestao": "Zona da Mata canavieira: impacto socioambiental da monocultura.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q31",
    "conteudo": "A relação entre migrações e processos culturais",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q35",
    "conteudo": "Aspectos econômicos, políticos e sociais dos blocos econômicos e suas especificidades",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q37",
    "conteudo": "Diversos usos da terra e do território: processos produtivos, capital, relações de trabalho e impactos no meio",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q38",
    "conteudo": "Processo histórico da industrialização e suas revoluções tecnológicas",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q43",
    "conteudo": "A economia global e suas articulações com o local e o regional: aspectos energéticos, ambientais e do trabalho",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q45",
    "conteudo": "Descolonização, movimentos de libertação nacional na Ásia e África e conflitos no Oriente Médio",
    "sugestao": "Conflito no Oriente Médio.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q79",
    "conteudo": "Relações de sustentabilidade e os usos tradicionais do território",
    "sugestao": "Usos tradicionais do território no Sertão do Pajeú: fundo de pasto e comunidades quilombolas.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q32",
    "conteudo": "As duas guerras mundiais, conservadorismo, fascismos, ditaduras e processos sociais nos séculos XX e XXI",
    "sugestao": "Ascensão dos fascismos no entreguerras europeu.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q33",
    "conteudo": "Crise do Império, advento da República e novas formas de organização política e social",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q39",
    "conteudo": "Populismos, Estado, reformas políticas e regimes políticos na América Latina nos séculos XX e XXI",
    "sugestao": "A Era Vargas como populismo de Estado.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q40",
    "conteudo": "As duas guerras mundiais, conservadorismo, fascismos, ditaduras e processos sociais nos séculos XX e XXI",
    "sugestao": "Um documento serve aos itens 40 e 41. Aqui, a Ditadura Militar pela deposição de Miguel Arraes em 1964.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q41",
    "conteudo": "Crises econômicas, bipolarização do mundo, Guerra Fria e os socialismos ao longo do século XX",
    "sugestao": "Mesmo documento do item 40. Bipolarização e Guerra Fria como pano de fundo do golpe.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q44",
    "conteudo": "Modernização, urbanização, industrialização e revoluções na América Latina no século XX",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q27",
    "conteudo": "Arte e cultura nos séculos XX e XXI: do eurocentrismo ao multiculturalismo",
    "sugestao": "Cícero Dias ou Francisco Brennand como entrada do multiculturalismo contra o eurocentrismo.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q46",
    "conteudo": "Relações métricas e trigonométricas no triângulo retângulo",
    "sugestao": "Relações métricas no triângulo retângulo.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q47",
    "conteudo": "Funções seno, cosseno e tangente: domínio, imagem, período, valores máximos e mínimos e raízes",
    "sugestao": "Leitura de período, máximos e mínimos no gráfico.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q48",
    "conteudo": "Razão e proporção: porcentagem, aumentos e descontos percentuais sucessivos",
    "sugestao": "Descontos percentuais sucessivos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q49",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da reta",
    "sugestao": "Equação da reta a partir de dois pontos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q50",
    "conteudo": "Probabilidade da união e da intersecção de eventos",
    "sugestao": "Eventos não mutuamente exclusivos, com a intersecção descontada.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q51",
    "conteudo": "Triângulos: congruência e semelhança de triângulos",
    "sugestao": "Semelhança: razão de semelhança e efeito sobre as áreas.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q52",
    "conteudo": "Análise de gráficos e diagramas: leitura e interpretação de histograma e box plot",
    "sugestao": "Leitura e interpretação de histograma.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q53",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da circunferência",
    "sugestao": "Equação reduzida da circunferência: centro e raio.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q54",
    "conteudo": "Espaço e forma: projeção ortogonal, localização e movimentação",
    "sugestao": "Projeção ortogonal: vistas de um sólido.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q55",
    "conteudo": "Razão e proporção: grandezas proporcionais",
    "sugestao": "Grandezas diretamente proporcionais, com regra de três composta.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q56",
    "conteudo": "Lei dos senos e lei dos cossenos",
    "sugestao": "Lei dos cossenos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q57",
    "conteudo": "Probabilidade: espaços amostrais equiprováveis e não-equiprováveis",
    "sugestao": "Espaço amostral equiprovável, com contagem direta.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q58",
    "conteudo": "Razão e proporção: escala",
    "sugestao": "Escala cartográfica: distância no mapa e distância real.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q59",
    "conteudo": "Funções periódicas: relações entre as representações algébrica, tabular e no plano cartesiano",
    "sugestao": "Da tabela para o gráfico.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q60",
    "conteudo": "Análise de gráficos e diagramas: leitura e interpretação de histograma e box plot",
    "sugestao": "Box plot com dados de municípios pernambucanos (IBGE).",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q61",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da reta",
    "sugestao": "Posição relativa entre retas: paralelas e perpendiculares.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q62",
    "conteudo": "Probabilidade condicional",
    "sugestao": "Probabilidade condicional lida em tabela de dupla entrada.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q63",
    "conteudo": "Relações métricas e trigonométricas no triângulo retângulo",
    "sugestao": "Seno, cosseno e tangente aplicados no triângulo retângulo.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q64",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da circunferência",
    "sugestao": "Posição relativa entre reta e circunferência.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q65",
    "conteudo": "Cálculo de probabilidades a partir das frequências relativas da ocorrência de um evento",
    "sugestao": "Frequência relativa a partir de uma amostra real.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q66",
    "conteudo": "Análise de gráficos e diagramas: leitura, análise e execução de fluxogramas",
    "sugestao": "Execução do fluxograma: rastrear a saída para uma entrada dada.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q67",
    "conteudo": "Razão e proporção: porcentagem, aumentos e descontos percentuais sucessivos",
    "sugestao": "Aumentos percentuais sucessivos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q68",
    "conteudo": "Funções seno, cosseno e tangente: domínio, imagem, período, valores máximos e mínimos e raízes",
    "sugestao": "Lei de formação e cálculo algébrico da função periódica, sem gráfico.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q69",
    "conteudo": "Problemas ambientais: mudanças climáticas, desmatamento, uso do solo, saneamento básico e poluição",
    "sugestao": "Desmatamento dos remanescentes de Mata Atlântica em Pernambuco.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q74",
    "conteudo": "Hereditariedade e diversidade da vida: padrões mendelianos e não mendelianos, interação gênica e alelos múltiplos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q75",
    "conteudo": "Relações entre os seres vivos",
    "sugestao": "Relações interespecíficas: predatismo, parasitismo e mutualismo.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q82",
    "conteudo": "Evidências da evolução",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q85",
    "conteudo": "Biotecnologia e sistemática",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q88",
    "conteudo": "Ciclos biogeoquímicos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q90",
    "conteudo": "A comunidade biológica: teia alimentar, sucessão ecológica e comunidade clímax",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q95",
    "conteudo": "Mutações gênicas e alterações cromossômicas",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q70",
    "conteudo": "Pilhas",
    "sugestao": "Montagem da pilha e sentido do fluxo de elétrons.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q73",
    "conteudo": "Isomeria",
    "sugestao": "Isomeria plana.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q76",
    "conteudo": "Reações orgânicas: substituição, adição, eliminação e oxirredução",
    "sugestao": "Substituição e adição.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q80",
    "conteudo": "Eletrólise: definição, Leis de Faraday e equação de Nernst",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q81",
    "conteudo": "Estrutura, classificação e propriedades de compostos halogenados, oxigenados, nitrogenados e sulfurados",
    "sugestao": "Compostos oxigenados e nitrogenados.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q86",
    "conteudo": "Estrutura, classificação, propriedades e métodos de obtenção de hidrocarbonetos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q87",
    "conteudo": "Reações de oxirredução",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q92",
    "conteudo": "Química e meio ambiente: relações de sustentabilidade",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q93",
    "conteudo": "Macromoléculas naturais e sintéticas: composição e função biológica",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q94",
    "conteudo": "Química do petróleo: matéria-prima, aplicações industriais e econômicas e meio ambiente",
    "sugestao": "Refinaria Abreu e Lima e o complexo de Suape: matéria-prima, aplicação industrial e passivo ambiental.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q71",
    "conteudo": "Dilatação temporal",
    "sugestao": "Dilatação temporal com cálculo.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q72",
    "conteudo": "Indução eletromagnética: Leis de Faraday e Lenz",
    "sugestao": "Leis de Faraday e Lenz com variação de fluxo.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q77",
    "conteudo": "Relações entre grandezas elétricas: tensão, corrente, potência e energia",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q78",
    "conteudo": "Movimento harmônico simples",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q83",
    "conteudo": "Modelo atômico de Bohr",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q84",
    "conteudo": "Energia potencial elétrica e potencial elétrico",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-Q89",
    "conteudo": "Evolução estelar: formação, supernovas e origem dos elementos químicos",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V1-Q91",
    "conteudo": "Carga e corrente elétrica: Lei de Coulomb",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V1-RED",
    "conteudo": "Redação dissertativo-argumentativa (competências da produção escrita do SSA 3)",
    "sugestao": "Não é encomendada neste ciclo.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q01",
    "conteudo": "Tratamento da informação: a informação como mercadoria e a checagem de informação",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q02",
    "conteudo": "Graus de (im)parcialidade: comparação de relatos e recorte de fatos e dados",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q03",
    "conteudo": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "sugestao": "A voz da favela e o diário como gênero, em Quarto de despejo.",
    "obra": "Carolina Maria de Jesus — Quarto de despejo",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q04",
    "conteudo": "Marcas do discurso reportado, paráfrases e citações em resumos e resenhas",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q05",
    "conteudo": "Efeitos de sentido dos recursos linguísticos e multissemióticos",
    "sugestao": "Uma peça multimodal serve aos itens 5 e 6. Aqui, o efeito de sentido dos recursos visuais.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q06",
    "conteudo": "Relações lógico-semânticas: operadores argumentativos e relações lógico-discursivas",
    "sugestao": "Mesma peça do item 5. Operadores argumentativos e relação lógico-discursiva no texto verbal.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q07",
    "conteudo": "Textos reivindicatórios e normativos: consumo consciente e consciência socioambiental",
    "sugestao": "Futuro ancestral contra um texto normativo sobre território indígena. O povo Xukuru do Ororubá serve de caso.",
    "obra": "Ailton Krenak — Futuro ancestral",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q08",
    "conteudo": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "sugestao": "Trabalho, terra e a narração em três vozes, em Torto arado.",
    "obra": "Itamar Vieira Júnior — Torto arado",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q09",
    "conteudo": "Estéticas pré-modernistas, modernistas e pós-modernistas: assimilações, rupturas e permanências",
    "sugestao": "Vestida de preto. Assimilação da estética modernista pela memória da infância.",
    "obra": "Mário de Andrade — Vestida de preto e outros contos",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q10",
    "conteudo": "Formação sociolinguística do português brasileiro: valores sociais, variação e preconceito linguístico",
    "sugestao": "Recado do morro. Contribuição indígena e africana na formação do português brasileiro.",
    "obra": "Guimarães Rosa — Recado do morro",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q11",
    "conteudo": "Análise crítica de diferentes discursos e visões de mundo nas mídias sociais",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q12",
    "conteudo": "Ciberliteratura: literatura produzida na web, remidiação, multimídia e transmídia",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q13",
    "conteudo": "Especificidades do texto argumentativo: estratégias de convencimento e sustentação da opinião",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q14",
    "conteudo": "Sequência expandida: literatura contemporânea impressa e digital",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q15",
    "conteudo": "Estudo de elementos lexicais: ambiguidade, expressividade, coesão lexical e progressão",
    "sugestao": "A paixão segundo G.H. como base. Ambiguidade e expressividade do léxico.",
    "obra": "Clarice Lispector — A paixão segundo G.H.",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q16",
    "conteudo": "Gêneros de apresentação pessoal: perfis, gifs biográficos, biodata e currículo web",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q17",
    "conteudo": "Literatura de autoria feminina local e regional",
    "sugestao": "Solo para vilarejo. A voz feminina e a memória do interior pernambucano.",
    "obra": "Cida Pedrosa — Solo para vilarejo",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q18I",
    "conteudo": "Discursos em meios digitais: propósitos, intencionalidades e identificação de fake news",
    "sugestao": "Uma postagem ou notícia digital serve aos itens 18, 19 e 20. Aqui, propósito, intencionalidade e checagem de fake news.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q19I",
    "conteudo": "Análise linguística: reference words, direct and reported speech e indirect questions",
    "sugestao": "Mesmo texto do item 18. Reference words e discurso direto e indireto.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q20I",
    "conteudo": "Análise linguística: relative clauses, passive voice e reflexive pronouns",
    "sugestao": "Mesmo texto do item 18. Relative clauses, passive voice e reflexive pronouns.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q21I",
    "conteudo": "Letramento crítico e temas contemporâneos transversais em língua inglesa",
    "sugestao": "Um texto serve aos itens 21 e 22. Aqui, tema transversal de saúde ou de economia.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q22I",
    "conteudo": "Análise linguística: variação linguística, compound words, determiners, infinitive e -ing forms",
    "sugestao": "Mesmo texto do item 21. Variação linguística, compound words, determiners e -ing forms.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q23I",
    "conteudo": "Significados literais e implícitos em gêneros literários (poems, lyrics, novels e plays)",
    "sugestao": "Gênero literário: novel ou play.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q18E",
    "conteudo": "Organização linguística e funcionamento social de gêneros digitais em língua espanhola",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q19E",
    "conteudo": "Relações sintático-semânticas entre partes de um texto: oposição, causa, consequência e condição",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q20E",
    "conteudo": "A relação entre o universo cultural hispanofalante e a língua espanhola",
    "sugestao": "Um texto do universo cultural hispanofalante serve aos itens 20 e 21. Aqui, a relação entre língua e cultura.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q21E",
    "conteudo": "Pronomes complemento e a interdependência entre as partes de um enunciado",
    "sugestao": "Mesmo texto do item 20. Pronomes complemento e a articulação entre as partes do enunciado.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q22E",
    "conteudo": "Efeitos de sentido originados pela diagramação do texto e por recursos multimodais",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q23E",
    "conteudo": "A variação linguística como aspecto constitutivo da língua espanhola",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q24",
    "conteudo": "Política, cultura e manifestações culturais no Brasil durante os séculos XX e XXI",
    "sugestao": "Um texto serve aos itens 24 e 25. Aqui, cultura de massa e indústria cultural.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q25",
    "conteudo": "Relações sociais no mundo capitalista contemporâneo: o sistema neoliberal",
    "sugestao": "Mesma base do item 24. Consumo e individualização.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q26",
    "conteudo": "Transformações sociotecnológicas e os efeitos socioecológicos",
    "sugestao": "Polo de confecções do Agreste, em Caruaru e Toritama, como caso de transformação sociotecnológica.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q27",
    "conteudo": "A ressurgência do regime fascista, da nova direita radical e a crise do sistema democrático",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q30",
    "conteudo": "Questões femininas, movimentos sociais negros e manifestações culturais nas Américas nos séculos XX e XXI",
    "sugestao": "Movimento feminista nas Américas.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q35",
    "conteudo": "A relação entre biotecnologia e a ética",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q39",
    "conteudo": "O conceito de liberdade nas civilizações clássicas",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q45",
    "conteudo": "Relações sociais e mundo do trabalho: novas tecnologias, impactos populacionais e garantia de direitos",
    "sugestao": "Impacto populacional e migração do trabalho.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q28",
    "conteudo": "Nova ordem mundial, reconfiguração pós-URSS, expansão do mundo urbano e impacto das novas tecnologias",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q29",
    "conteudo": "Processo de acesso à terra, relações de poder e disputas no contexto da questão agrária brasileira",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q31",
    "conteudo": "Constituição e dinâmica dos territórios urbanos e rurais: campo, cidade e natureza em diferentes escalas",
    "sugestao": "Cidade média e rede urbana regional.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q32",
    "conteudo": "Características e processo histórico da economia global e as particularidades produtivas entre os países",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q33",
    "conteudo": "Avanços tecnológicos e sua influência no modo de vida e na organização espacial dos grupos sociais",
    "sugestao": "Complexo Industrial Portuário de Suape reorganizando o espaço.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q38",
    "conteudo": "O papel das inovações tecnológicas e das redes de comunicação e transporte na dinâmica do território",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q41",
    "conteudo": "Produção e consumo, desindustrialização e reestruturação das condições de trabalho",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q44",
    "conteudo": "Crises econômicas, bipolarização do mundo, Guerra Fria e os socialismos ao longo do século XX",
    "sugestao": "Guerra Fria pela corrida armamentista e espacial.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q34",
    "conteudo": "As duas guerras mundiais, conservadorismo, fascismos, ditaduras e processos sociais nos séculos XX e XXI",
    "sugestao": "Segunda Guerra Mundial e o pós-guerra.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q36",
    "conteudo": "Populismos, Estado, reformas políticas e regimes políticos na América Latina nos séculos XX e XXI",
    "sugestao": "Um texto serve aos itens 36 e 37. Aqui, os populismos da América Latina fora do Brasil, como Perón e Cárdenas.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q37",
    "conteudo": "Descolonização, movimentos de libertação nacional na Ásia e África e conflitos no Oriente Médio",
    "sugestao": "Mesma base do item 36. Descolonização da Ásia e da África e os movimentos de libertação nacional.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q40",
    "conteudo": "Revolução científica e industrial nos séculos XVIII e XIX",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q43",
    "conteudo": "As lutas operárias ao longo do tempo: a relação entre história e sociedade",
    "sugestao": "Greve dos canaviais de 1963 na Zona da Mata.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q42",
    "conteudo": "O Renascimento e a compreensão sobre o mundo",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q46",
    "conteudo": "Razão e proporção: porcentagem, aumentos e descontos percentuais sucessivos",
    "sugestao": "Porcentagem simples aplicada.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q47",
    "conteudo": "Probabilidade da união e da intersecção de eventos",
    "sugestao": "Eventos mutuamente exclusivos e o evento complementar.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q48",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da reta",
    "sugestao": "Equação geral da reta e ponto de intersecção.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q49",
    "conteudo": "Funções seno, cosseno e tangente: domínio, imagem, período, valores máximos e mínimos e raízes",
    "sugestao": "Raízes e sinal da função.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q50",
    "conteudo": "Probabilidade condicional",
    "sugestao": "Probabilidade condicional em experimento sequencial, sem reposição.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q51",
    "conteudo": "Relações métricas e trigonométricas no triângulo retângulo",
    "sugestao": "Relações métricas no triângulo retângulo, com figura.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q52",
    "conteudo": "Razão e proporção: grandezas proporcionais",
    "sugestao": "Grandezas inversamente proporcionais.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q53",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da circunferência",
    "sugestao": "Equação da circunferência a partir do centro e de pontos dados.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q54",
    "conteudo": "Probabilidade: espaços amostrais equiprováveis e não-equiprováveis",
    "sugestao": "Espaço amostral não equiprovável.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q55",
    "conteudo": "Transformações geométricas: transformações isométricas e homotéticas",
    "sugestao": "Transformações isométricas e homotéticas, sem cair em semelhança de triângulos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q56",
    "conteudo": "Análise de gráficos e diagramas: leitura e interpretação de histograma e box plot",
    "sugestao": "Histograma com dado real de Pernambuco: consumo de energia ou população dos municípios.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q57",
    "conteudo": "Triângulos: congruência e semelhança de triângulos",
    "sugestao": "Congruência e os casos LLL, LAL e ALA.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q58",
    "conteudo": "Razão e proporção: escala",
    "sugestao": "Escala de planta ou maquete e o efeito da escala sobre a área.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q59",
    "conteudo": "Funções periódicas: relações entre as representações algébrica, tabular e no plano cartesiano",
    "sugestao": "Do gráfico para a lei algébrica.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q60",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da reta",
    "sugestao": "Distância de ponto a reta.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q61",
    "conteudo": "Cálculo de probabilidades a partir das frequências relativas da ocorrência de um evento",
    "sugestao": "Estimativa de probabilidade por simulação computacional.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q62",
    "conteudo": "Razão e proporção: porcentagem, aumentos e descontos percentuais sucessivos",
    "sugestao": "Aumentos e descontos sucessivos, com a pegadinha do percentual composto.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q63",
    "conteudo": "Lei dos senos e lei dos cossenos",
    "sugestao": "Lei dos senos.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q64",
    "conteudo": "Espaço e forma: projeção ortogonal, localização e movimentação",
    "sugestao": "Localização e movimentação: coordenadas e deslocamento no plano.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q65",
    "conteudo": "Relações métricas e trigonométricas no triângulo retângulo",
    "sugestao": "Seno, cosseno e tangente numa situação-problema, sem figura pronta.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q66",
    "conteudo": "Análise de gráficos e diagramas: leitura, análise e execução de fluxogramas",
    "sugestao": "Leitura crítica do fluxograma: qual condição está faltando.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q67",
    "conteudo": "Funções seno, cosseno e tangente: domínio, imagem, período, valores máximos e mínimos e raízes",
    "sugestao": "Amplitude, translação e leitura do gráfico da função periódica.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q68",
    "conteudo": "Geometria analítica: representações algébrica e gráfica da equação da circunferência",
    "sugestao": "Intersecção entre reta e circunferência.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q69",
    "conteudo": "Biociclos: terrestre, de água doce e marinho",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q73",
    "conteudo": "Problemas ambientais: mudanças climáticas, desmatamento, uso do solo, saneamento básico e poluição",
    "sugestao": "Saneamento básico na Região Metropolitana do Recife.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q74",
    "conteudo": "Fatores evolutivos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q77",
    "conteudo": "Ecossistemas e seus fatores bióticos e abióticos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q82",
    "conteudo": "Noções de probabilidade e genética de populações",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q83",
    "conteudo": "Tecnologia do DNA recombinante",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q87",
    "conteudo": "Herança e determinação do sexo e cromossomos sexuais",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q89",
    "conteudo": "Relações entre os seres vivos",
    "sugestao": "Relações intraespecíficas: colônia, sociedade e competição.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q91",
    "conteudo": "Racismo, eugenia, vacinas e diversidades",
    "sugestao": "Instituto Aggeu Magalhães (Fiocruz-PE) e a campanha de vacinação.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q70",
    "conteudo": "Pilhas",
    "sugestao": "Cálculo da ddp a partir dos potenciais de redução.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q72",
    "conteudo": "Isomeria",
    "sugestao": "Isomeria espacial: geométrica e óptica.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q78",
    "conteudo": "Reações orgânicas: substituição, adição, eliminação e oxirredução",
    "sugestao": "Eliminação e oxirredução.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q79",
    "conteudo": "Estrutura, classificação e propriedades de compostos halogenados, oxigenados, nitrogenados e sulfurados",
    "sugestao": "Compostos halogenados e sulfurados.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q81",
    "conteudo": "Cálculos envolvendo pilhas e eletroquímica",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q84",
    "conteudo": "Potenciais padrão de redução",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q86",
    "conteudo": "Combustíveis e biocombustíveis: questões energéticas e impactos ambientais",
    "sugestao": "Etanol da cana da Zona da Mata: balanço energético e impacto ambiental.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q90",
    "conteudo": "A Química no cotidiano, na indústria, na saúde, na agricultura e nos alimentos",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q92",
    "conteudo": "Química e vida: a Química na manutenção da vida e os ciclos naturais do carbono, enxofre e nitrogênio",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q94",
    "conteudo": "Fontes alternativas de energia",
    "sugestao": "Geração solar no Sertão do São Francisco, em Petrolina.",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q71",
    "conteudo": "Força e indução magnética",
    "sugestao": "Força magnética sobre carga e sobre condutor.",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q75",
    "conteudo": "Resistores: associação de resistores",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q76",
    "conteudo": "Efeito fotoelétrico",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q80",
    "conteudo": "Natureza ondulatória da matéria e dualidade onda-partícula",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q85",
    "conteudo": "Potência e consumo de energia em dispositivos elétricos",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-Q88",
    "conteudo": "Cinemática e dinâmica do movimento oscilatório: pêndulos",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q93",
    "conteudo": "Capacitores: associação de capacitores",
    "sugestao": "",
    "obra": "",
    "autoral": true
  },
  {
    "id": "SSA3V2-Q95",
    "conteudo": "Teoria do Big Bang: origem e expansão do Universo",
    "sugestao": "",
    "obra": "",
    "autoral": false
  },
  {
    "id": "SSA3V2-RED",
    "conteudo": "Redação dissertativo-argumentativa (competências da produção escrita do SSA 3)",
    "sugestao": "Não é encomendada neste ciclo.",
    "obra": "",
    "autoral": false
  }
];

var RECAL_BLOCOS = [["SSA3V1-Q09", "SSA3V1-Q10"], ["SSA3V1-Q18I", "SSA3V1-Q19I", "SSA3V1-Q20I"], ["SSA3V1-Q21I", "SSA3V1-Q22I"], ["SSA3V1-Q18E", "SSA3V1-Q19E"], ["SSA3V1-Q25", "SSA3V1-Q26"], ["SSA3V1-Q40", "SSA3V1-Q41"], ["SSA3V2-Q05", "SSA3V2-Q06"], ["SSA3V2-Q18I", "SSA3V2-Q19I", "SSA3V2-Q20I"], ["SSA3V2-Q21I", "SSA3V2-Q22I"], ["SSA3V2-Q20E", "SSA3V2-Q21E"], ["SSA3V2-Q24", "SSA3V2-Q25"], ["SSA3V2-Q36", "SSA3V2-Q37"]];


function recalibrarConteudoSSA3() {
  var aba = fx6_abaSSA3_();
  var col = fx6_mapa_(aba);

  var cId = col('ID');
  var cConteudo = col('Conteúdo planejado');
  var cSug = col('LEVE SUGESTÃO do item') || col('Leve sugestão pro item');
  var cObra = col('Obra');
  var cAutoral = col('Texto autoral?');
  if (!cId || !cConteudo || !cSug || !cObra) {
    throw new Error('Cabeçalho faltando na aba SSA3. Encontrados: ' + fx6_cabecalhos_(aba).join(' | '));
  }
  if (!cAutoral) {
    throw new Error('Coluna "Texto autoral?" não encontrada — confirme o cabeçalho antes de rodar.');
  }

  var linhaPorId = fx6_linhaPorId_(aba, cId);
  var escritos = 0;
  var naoAchados = [];

  // Escreve coluna a coluna em bloco (uma chamada por coluna, não por célula).
  var ultima = aba.getLastRow();
  var conteudo = aba.getRange(2, cConteudo, ultima - 1, 1).getValues();
  var sugestao = aba.getRange(2, cSug, ultima - 1, 1).getValues();
  var obra = aba.getRange(2, cObra, ultima - 1, 1).getValues();
  var autoral = aba.getRange(2, cAutoral, ultima - 1, 1).getValues();

  RECAL_DADOS.forEach(function (reg) {
    var linha = linhaPorId[reg.id];
    if (!linha) { naoAchados.push(reg.id); return; }
    var i = linha - 2;
    conteudo[i][0] = reg.conteudo;
    sugestao[i][0] = reg.sugestao;
    obra[i][0] = reg.obra;
    autoral[i][0] = reg.autoral;
    escritos++;
  });

  aba.getRange(2, cConteudo, ultima - 1, 1).setValues(conteudo);
  aba.getRange(2, cSug, ultima - 1, 1).setValues(sugestao);
  aba.getRange(2, cObra, ultima - 1, 1).setValues(obra);
  aba.getRange(2, cAutoral, ultima - 1, 1).setValues(autoral);

  aba.getRange(2, cConteudo, ultima - 1, 1).setWrap(true).setVerticalAlignment('middle');
  aba.getRange(2, cSug, ultima - 1, 1).setWrap(true).setVerticalAlignment('top');

  fx6_desenharBlocos_(aba, cConteudo, cSug, linhaPorId);

  SpreadsheetApp.flush();
  var msg = escritos + ' itens recalibrados'
    + (naoAchados.length ? ' | IDs NÃO ENCONTRADOS: ' + naoAchados.join(', ') : ' | nenhum ID perdido');
  Logger.log(msg);
  SpreadsheetApp.getActive().toast(msg, 'SSA 3 — recalibração', 12);
}


/**
 * Borda em volta de cada grupo que compartilha um único texto-base.
 * Limpa antes as bordas de Conteúdo E de Sugestão: a rodada anterior desenhou
 * com outro layout de colunas (a aba tinha "Palavras s/ alternativas", que foi
 * removida), então sobrou borda no lugar errado.
 */
function fx6_desenharBlocos_(aba, cConteudo, cSug, linhaPorId) {
  var ultima = aba.getLastRow();
  var largura = Math.abs(cSug - cConteudo) + 1;
  aba.getRange(2, Math.min(cConteudo, cSug), ultima - 1, largura)
     .setBorder(false, false, false, false, false, false);
  RECAL_BLOCOS.forEach(function (bloco) {
    var linhas = bloco.map(function (id) { return linhaPorId[id]; });
    var consecutivo = linhas.every(function (l, i) {
      return l && (i === 0 || l === linhas[i - 1] + 1);
    });
    if (!consecutivo) {
      Logger.log('Bloco não consecutivo, borda ignorada: ' + bloco.join('+') + ' -> ' + linhas.join('/'));
      return;
    }
    aba.getRange(linhas[0], cSug, bloco.length, 1)
       .setBorder(true, true, true, true, null, null, '#666666', SpreadsheetApp.BorderStyle.SOLID_MEDIUM);
  });
}


/** Confere o que está escrito contra o plano, sem alterar nada. */
function auditarRecalibracaoSSA3() {
  var aba = fx6_abaSSA3_();
  var col = fx6_mapa_(aba);
  var cId = col('ID');
  var cConteudo = col('Conteúdo planejado');
  var cAutoral = col('Texto autoral?');
  var linhaPorId = fx6_linhaPorId_(aba, cId);
  var divergentes = [], vazios = [];
  RECAL_DADOS.forEach(function (reg) {
    var linha = linhaPorId[reg.id];
    if (!linha) return;
    var atual = String(aba.getRange(linha, cConteudo).getValue()).trim();
    if (!atual) vazios.push(reg.id);
    else if (atual !== reg.conteudo) divergentes.push(reg.id);
  });
  Logger.log('Auditoria: ' + RECAL_DADOS.length + ' itens no plano | vazios: '
    + (vazios.join(', ') || 'nenhum') + ' | divergentes: ' + (divergentes.join(', ') || 'nenhum')
    + ' | coluna Texto autoral?: ' + (cAutoral ? 'ok' : 'AUSENTE'));
}


// ===================== utilitários =====================

function fx6_abaSSA3_() {
  var atual = SpreadsheetApp.getActive();
  var propria = atual.getSheetByName('SSA3') || atual.getSheetByName('SSA 3');
  // Na "Pagamentos das questões" a aba SSA3 é um espelho: o IMPORTRANGE fica em
  // A1 (não em A2). Escrever nela não faria nada — é preciso ir para a control.
  if (propria && String(propria.getRange(1, 1).getFormula()).indexOf('IMPORTRANGE') < 0) {
    return propria;  // já estamos na control_ssa_1_e_2
  }
  var f = atual.getSheetByName('SSA1').getRange(1, 1).getFormula();
  var achado = f.match(/IMPORTRANGE\("([^"]+)"/);
  if (!achado) throw new Error('Não achei o IMPORTRANGE da aba SSA1 para chegar na control.');
  var alvo = SpreadsheetApp.openById(achado[1]).getSheetByName('SSA3');
  if (!alvo) throw new Error('A control não tem aba "SSA3".');
  return alvo;
}

function fx6_cabecalhos_(aba) {
  return aba.getRange(1, 1, 1, aba.getLastColumn()).getDisplayValues()[0];
}

function fx6_norm_(v) {
  return String(v || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

function fx6_mapa_(aba) {
  var cab = fx6_cabecalhos_(aba);
  var porNome = {};
  cab.forEach(function (h, i) { if (String(h).trim()) porNome[fx6_norm_(h)] = i + 1; });
  return function (nome) { return porNome[fx6_norm_(nome)] || 0; };
}

function fx6_linhaPorId_(aba, cId) {
  var ultima = aba.getLastRow();
  var ids = aba.getRange(2, cId, ultima - 1, 1).getValues();
  var out = {};
  ids.forEach(function (v, i) { if (v[0]) out[String(v[0]).trim()] = i + 2; });
  return out;
}
