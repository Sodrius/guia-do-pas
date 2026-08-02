# -*- coding: utf-8 -*-
"""Alocação item a item da RECALIBRAÇÃO do esqueleto SSA 3 (SSA3V1 e SSA3V2).

Regra que rege a tabela abaixo (pedido do coordenador em 2026-08-01):

1. Todo "Conteúdo planejado" é um TÓPICO do programa do manual do candidato
   (ANEXO V do SSA3_2027_Manual.pdf), pego de catalogo_topicos_manual_ssa3.py.
   Nada de rótulo interno do raio-x.
2. A PRIORIDADE (quantas vezes um tópico aparece) vem da frequência do raio-x
   do SSA 3, 2018-2026 — os campeões repetem; o que nunca cai não entra.
3. O EQUILÍBRIO longitudinal: passar por grande parte do manual. As duas provas
   juntas cobrem a maior parte dos tópicos de cada bloco, mesmo os de baixa
   frequência, desde que o espelho ceda a vaga.
4. Conteúdo planejado repetido (na mesma prova ou entre V1 e V2) OBRIGA uma
   leve sugestão que diferencie os dois itens.
5. Blocos de texto: um único texto-base serve a vários itens consecutivos
   (BLOCOS_TEXTO).
6. Cota de Pernambuco distribuída por várias questões, em várias matérias e nas
   duas provas (conjunto PERNAMBUCO).
7. "Texto autoral?" (coluna M) = TRUE quando o texto E/OU a imagem do item são
   100% produzidos pela banca, sem fonte publicada. Ver AUTORAL.

COMO ESCREVER A LEVE SUGESTÃO (regra do coordenador, 2026-08-01):
    Uma ou duas frases, só direcionando o que cobrar. SEM metalinguagem — não
    falar do plano, do raio-x, do outro item nem da própria planilha. Nada de
    "repete o tópico do item X", "campeão do raio-x", "recorte deste", "cheque
    o V1". A única referência a outro item permitida é a do texto compartilhado
    ("Mesmo texto do item 10"), porque sem ela o criador não sabe reaproveitar.
    Modelo: a SSA1/SSA2, onde a sugestão é do tipo "ironia e tirinha".

A matéria, o print, as palavras, "Imagem?" e "2 ou + textos" NÃO são tocados:
vêm do espelho e já estão na planilha.
"""

# ---------------------------------------------------------------------------
# PLANO: (id, código do tópico no manual, leve sugestão)
# Sugestão vazia = o tópico já basta; o criador segue direto por ele.
# ---------------------------------------------------------------------------
PLANO = [

    # =========================== SSA3 V1 (espelho: Processo 2025) ===========================
    # --- Linguagens / Português (14) ---
    ("SSA3V1-Q01", "P3.3", ""),
    ("SSA3V1-Q02", "P5.5",
     "Ponto de vista da narração e construção do protagonista em A visão das plantas."),
    ("SSA3V1-Q03", "P1.1", ""),
    ("SSA3V1-Q04", "P5.5",
     "Memória, ancestralidade e herança da escravidão em Ponciá Vicêncio."),
    ("SSA3V1-Q05", "P6.3",
     "Dois textos em diálogo. Pedir a relação intertextual nomeada: paráfrase, alusão, epígrafe ou paródia."),
    ("SSA3V1-Q06", "P5.5",
     "O mito nacional e o eu lírico coletivo em Mensagem."),
    ("SSA3V1-Q09", "P5.4",
     "Mesmo texto do item 10, de Vestida de preto. Cobrar a ruptura modernista: coloquialidade brasileira e quebra da sintaxe de escola."),
    ("SSA3V1-Q10", "P5.4",
     "Mesmo texto do item 9, com um segundo texto para contraste. Cobrar o que o conto conserva da narrativa pré-modernista."),
    ("SSA3V1-Q11", "P6.6",
     "Recado do morro como base. Valor social do falar sertanejo e preconceito linguístico."),
    ("SSA3V1-Q12", "P1.6",
     "Charge ou tirinha de veículo pernambucano. Cobrar o efeito de sentido do recurso multissemiótico."),
    ("SSA3V1-Q14", "P6.5",
     "A paixão segundo G.H. como base, com pergunta linguística: modalizadores e impessoalização na voz da narradora."),
    ("SSA3V1-Q15", "P6.1",
     "Coesão lexical e progressão do texto."),
    ("SSA3V1-Q16", "P5.3",
     "Solo para vilarejo, de Cida Pedrosa. O vilarejo pernambucano como espaço poético."),
    ("SSA3V1-Q17", "P4.2", ""),

    # --- Língua Inglesa (6) ---
    ("SSA3V1-Q18I", "LI7.1a",
     "Um texto multissemiótico serve aos itens 18, 19 e 20. Aqui, compreensão global: diversidade e identidade."),
    ("SSA3V1-Q19I", "LI7.1b",
     "Mesmo texto do item 18. Formação de palavras, cognates e false cognates."),
    ("SSA3V1-Q20I", "LI7.1c",
     "Mesmo texto do item 18. Present Perfect, Past Perfect e linking words."),
    ("SSA3V1-Q21I", "LI7.2a",
     "Um trecho literário, poem ou lyrics, serve aos itens 21 e 22. Aqui, sentido implícito e conotação."),
    ("SSA3V1-Q22I", "LI7.2b",
     "Mesmo texto do item 21. Modal verbs, phrasal verbs e collocations."),
    ("SSA3V1-Q23I", "LI7.4a",
     "Tema transversal de meio ambiente ou de ciência e tecnologia."),

    # --- Língua Espanhola (6) ---
    ("SSA3V1-Q18E", "LE8.1",
     "Um texto expositivo serve aos itens 18 e 19. Aqui, estrutura e progressão do texto."),
    ("SSA3V1-Q19E", "LE8.4",
     "Mesmo texto do item 18. Tempos pretéritos e a temporalidade das ações narradas."),
    ("SSA3V1-Q20E", "LE8.7", ""),
    ("SSA3V1-Q21E", "LE8.3", ""),
    ("SSA3V1-Q22E", "LE8.6", ""),
    ("SSA3V1-Q23E", "LE8.13", ""),

    # --- Humanas — Sociologia (9) ---
    ("SSA3V1-Q07", "HUM2.1",
     "Manifestação cultural popular brasileira, com as duas imagens como objeto de análise."),
    ("SSA3V1-Q08", "HUM3.1",
     "Movimento social negro nas Américas."),
    ("SSA3V1-Q13", "HUM22.1",
     "Precarização e uberização do trabalho sob o neoliberalismo."),
    ("SSA3V1-Q24", "HUM16.2",
     "Tecnologia e garantia de direitos no mundo do trabalho."),
    ("SSA3V1-Q28", "HUM21.1", ""),
    ("SSA3V1-Q30", "HUM18.1", ""),
    ("SSA3V1-Q34", "HUM23",
     "Ligas Camponesas de Francisco Julião, na Zona da Mata."),
    ("SSA3V1-Q36", "HUM19.2", ""),
    ("SSA3V1-Q42", "HUM20.2", ""),

    # --- Humanas — Geografia (10) ---
    ("SSA3V1-Q25", "HUM12.3",
     "Um texto ou mapa sobre metropolização serve aos itens 25 e 26. Aqui, a dinâmica urbano-rural."),
    ("SSA3V1-Q26", "HUM11.2",
     "Mesma base do item 25. Globalização e a articulação entre a escala local e a mundial."),
    ("SSA3V1-Q29", "HUM14.1",
     "Zona da Mata canavieira: impacto socioambiental da monocultura."),
    ("SSA3V1-Q31", "HUM21.2", ""),
    ("SSA3V1-Q35", "HUM11.1", ""),
    ("SSA3V1-Q37", "HUM12.1", ""),
    ("SSA3V1-Q38", "HUM15.1", ""),
    ("SSA3V1-Q43", "HUM13.2", ""),
    ("SSA3V1-Q45", "HUM6.1",
     "Conflito no Oriente Médio."),
    ("SSA3V1-Q79", "HUM14.2",
     "Usos tradicionais do território no Sertão do Pajeú: fundo de pasto e comunidades quilombolas."),

    # --- Humanas — História (6) ---
    ("SSA3V1-Q32", "HUM10.1",
     "Ascensão dos fascismos no entreguerras europeu."),
    ("SSA3V1-Q33", "HUM1.1", ""),
    ("SSA3V1-Q39", "HUM8.1",
     "A Era Vargas como populismo de Estado."),
    ("SSA3V1-Q40", "HUM10.1",
     "Um documento serve aos itens 40 e 41. Aqui, a Ditadura Militar pela deposição de Miguel Arraes em 1964."),
    ("SSA3V1-Q41", "HUM5.1",
     "Mesmo documento do item 40. Bipolarização e Guerra Fria como pano de fundo do golpe."),
    ("SSA3V1-Q44", "HUM4.1", ""),

    # --- Humanas — Artes Visuais (1) ---
    ("SSA3V1-Q27", "HUM9.1",
     "Cícero Dias ou Francisco Brennand como entrada do multiculturalismo contra o eurocentrismo."),

    # --- Matemática (23) ---
    ("SSA3V1-Q46", "M2.1b", "Relações métricas no triângulo retângulo."),
    ("SSA3V1-Q47", "M1.2a", "Leitura de período, máximos e mínimos no gráfico."),
    ("SSA3V1-Q48", "M1.1a", "Descontos percentuais sucessivos."),
    ("SSA3V1-Q49", "M2.4a", "Equação da reta a partir de dois pontos."),
    ("SSA3V1-Q50", "M3.2b", "Eventos não mutuamente exclusivos, com a intersecção descontada."),
    ("SSA3V1-Q51", "M2.1a", "Semelhança: razão de semelhança e efeito sobre as áreas."),
    ("SSA3V1-Q52", "M3.1a", "Leitura e interpretação de histograma."),
    ("SSA3V1-Q53", "M2.4b", "Equação reduzida da circunferência: centro e raio."),
    ("SSA3V1-Q54", "M2.3", "Projeção ortogonal: vistas de um sólido."),
    ("SSA3V1-Q55", "M1.1b", "Grandezas diretamente proporcionais, com regra de três composta."),
    ("SSA3V1-Q56", "M2.1c", "Lei dos cossenos."),
    ("SSA3V1-Q57", "M3.2a", "Espaço amostral equiprovável, com contagem direta."),
    ("SSA3V1-Q58", "M1.1c", "Escala cartográfica: distância no mapa e distância real."),
    ("SSA3V1-Q59", "M1.2b", "Da tabela para o gráfico."),
    ("SSA3V1-Q60", "M3.1a", "Box plot com dados de municípios pernambucanos (IBGE)."),
    ("SSA3V1-Q61", "M2.4a", "Posição relativa entre retas: paralelas e perpendiculares."),
    ("SSA3V1-Q62", "M3.2c", "Probabilidade condicional lida em tabela de dupla entrada."),
    ("SSA3V1-Q63", "M2.1b", "Seno, cosseno e tangente aplicados no triângulo retângulo."),
    ("SSA3V1-Q64", "M2.4b", "Posição relativa entre reta e circunferência."),
    ("SSA3V1-Q65", "M3.2d", "Frequência relativa a partir de uma amostra real."),
    ("SSA3V1-Q66", "M3.1b", "Execução do fluxograma: rastrear a saída para uma entrada dada."),
    ("SSA3V1-Q67", "M1.1a", "Aumentos percentuais sucessivos."),
    ("SSA3V1-Q68", "M1.2a", "Lei de formação e cálculo algébrico da função periódica, sem gráfico."),

    # --- Ciências da Natureza — Biologia (8) ---
    ("SSA3V1-Q69", "BIO4.11",
     "Desmatamento dos remanescentes de Mata Atlântica em Pernambuco."),
    ("SSA3V1-Q74", "BIO1.1", ""),
    ("SSA3V1-Q75", "BIO4.6",
     "Relações interespecíficas: predatismo, parasitismo e mutualismo."),
    ("SSA3V1-Q82", "BIO3.2", ""),
    ("SSA3V1-Q85", "BIO2.8", ""),
    ("SSA3V1-Q88", "BIO4.4", ""),
    ("SSA3V1-Q90", "BIO4.2", ""),
    ("SSA3V1-Q95", "BIO1.4", ""),

    # --- Ciências da Natureza — Química (10) ---
    ("SSA3V1-Q70", "QUI11.3", "Montagem da pilha e sentido do fluxo de elétrons."),
    ("SSA3V1-Q73", "QUI10.4", "Isomeria plana."),
    ("SSA3V1-Q76", "QUI10.5", "Substituição e adição."),
    ("SSA3V1-Q80", "QUI11.4", ""),
    ("SSA3V1-Q81", "QUI10.3", "Compostos oxigenados e nitrogenados."),
    ("SSA3V1-Q86", "QUI10.2", ""),
    ("SSA3V1-Q87", "QUI11.1", ""),
    ("SSA3V1-Q92", "QUI9.3", ""),
    ("SSA3V1-Q93", "QUI10.6", ""),
    ("SSA3V1-Q94", "QUI10.9",
     "Refinaria Abreu e Lima e o complexo de Suape: matéria-prima, aplicação industrial e passivo ambiental."),

    # --- Ciências da Natureza — Física (8) ---
    ("SSA3V1-Q71", "FIS7.4", "Dilatação temporal com cálculo."),
    ("SSA3V1-Q72", "FIS6.19", "Leis de Faraday e Lenz com variação de fluxo."),
    ("SSA3V1-Q77", "FIS6.10", ""),
    ("SSA3V1-Q78", "FIS5.2", ""),
    ("SSA3V1-Q83", "FIS7.13", ""),
    ("SSA3V1-Q84", "FIS6.4", ""),
    ("SSA3V1-Q89", "FIS8.3", ""),
    ("SSA3V1-Q91", "FIS6.1", ""),

    # --- Redação (linha só de pagamento) ---
    ("SSA3V1-RED", "RED", "Não é encomendada neste ciclo."),

    # =========================== SSA3 V2 (espelho: Processo 2026) ===========================
    # --- Linguagens / Português (17) ---
    ("SSA3V2-Q01", "P1.4", ""),
    ("SSA3V2-Q02", "P1.7", ""),
    ("SSA3V2-Q03", "P5.5",
     "A voz da favela e o diário como gênero, em Quarto de despejo."),
    ("SSA3V2-Q04", "P4.1", ""),
    ("SSA3V2-Q05", "P1.6",
     "Uma peça multimodal serve aos itens 5 e 6. Aqui, o efeito de sentido dos recursos visuais."),
    ("SSA3V2-Q06", "P6.4",
     "Mesma peça do item 5. Operadores argumentativos e relação lógico-discursiva no texto verbal."),
    ("SSA3V2-Q07", "P3.4",
     "Futuro ancestral contra um texto normativo sobre território indígena. O povo Xukuru do Ororubá serve de caso."),
    ("SSA3V2-Q08", "P5.5",
     "Trabalho, terra e a narração em três vozes, em Torto arado."),
    ("SSA3V2-Q09", "P5.4",
     "Vestida de preto. Assimilação da estética modernista pela memória da infância."),
    ("SSA3V2-Q10", "P6.6",
     "Recado do morro. Contribuição indígena e africana na formação do português brasileiro."),
    ("SSA3V2-Q11", "P3.1", ""),
    ("SSA3V2-Q12", "P5.1", ""),
    ("SSA3V2-Q13", "P6.2", ""),
    ("SSA3V2-Q14", "P5.2", ""),
    ("SSA3V2-Q15", "P6.1",
     "A paixão segundo G.H. como base. Ambiguidade e expressividade do léxico."),
    ("SSA3V2-Q16", "P2.1", ""),
    ("SSA3V2-Q17", "P5.3",
     "Solo para vilarejo. A voz feminina e a memória do interior pernambucano."),

    # --- Língua Inglesa (6) ---
    ("SSA3V2-Q18I", "LI7.3a",
     "Uma postagem ou notícia digital serve aos itens 18, 19 e 20. Aqui, propósito, intencionalidade e checagem de fake news."),
    ("SSA3V2-Q19I", "LI7.3b",
     "Mesmo texto do item 18. Reference words e discurso direto e indireto."),
    ("SSA3V2-Q20I", "LI7.2c",
     "Mesmo texto do item 18. Relative clauses, passive voice e reflexive pronouns."),
    ("SSA3V2-Q21I", "LI7.4a",
     "Um texto serve aos itens 21 e 22. Aqui, tema transversal de saúde ou de economia."),
    ("SSA3V2-Q22I", "LI7.4b",
     "Mesmo texto do item 21. Variação linguística, compound words, determiners e -ing forms."),
    ("SSA3V2-Q23I", "LI7.2a",
     "Gênero literário: novel ou play."),

    # --- Língua Espanhola (6) ---
    ("SSA3V2-Q18E", "LE8.2", ""),
    ("SSA3V2-Q19E", "LE8.8", ""),
    ("SSA3V2-Q20E", "LE8.11",
     "Um texto do universo cultural hispanofalante serve aos itens 20 e 21. Aqui, a relação entre língua e cultura."),
    ("SSA3V2-Q21E", "LE8.5",
     "Mesmo texto do item 20. Pronomes complemento e a articulação entre as partes do enunciado."),
    ("SSA3V2-Q22E", "LE8.9", ""),
    ("SSA3V2-Q23E", "LE8.10", ""),

    # --- Humanas — Sociologia (8) ---
    ("SSA3V2-Q24", "HUM2.1",
     "Um texto serve aos itens 24 e 25. Aqui, cultura de massa e indústria cultural."),
    ("SSA3V2-Q25", "HUM22.1",
     "Mesma base do item 24. Consumo e individualização."),
    ("SSA3V2-Q26", "HUM22.2",
     "Polo de confecções do Agreste, em Caruaru e Toritama, como caso de transformação sociotecnológica."),
    ("SSA3V2-Q27", "HUM18.2", ""),
    ("SSA3V2-Q30", "HUM3.1",
     "Movimento feminista nas Américas."),
    ("SSA3V2-Q35", "HUM20.1", ""),
    ("SSA3V2-Q39", "HUM19.1", ""),
    ("SSA3V2-Q45", "HUM16.2",
     "Impacto populacional e migração do trabalho."),

    # --- Humanas — Geografia (8) ---
    ("SSA3V2-Q28", "HUM7.1", ""),
    ("SSA3V2-Q29", "HUM12.2", ""),
    ("SSA3V2-Q31", "HUM12.3",
     "Cidade média e rede urbana regional."),
    ("SSA3V2-Q32", "HUM13.1", ""),
    ("SSA3V2-Q33", "HUM11.3",
     "Complexo Industrial Portuário de Suape reorganizando o espaço."),
    ("SSA3V2-Q38", "HUM16.1", ""),
    ("SSA3V2-Q41", "HUM15.2", ""),
    ("SSA3V2-Q44", "HUM5.1",
     "Guerra Fria pela corrida armamentista e espacial."),

    # --- Humanas — História (5) ---
    ("SSA3V2-Q34", "HUM10.1",
     "Segunda Guerra Mundial e o pós-guerra."),
    ("SSA3V2-Q36", "HUM8.1",
     "Um texto serve aos itens 36 e 37. Aqui, os populismos da América Latina fora do Brasil, como Perón e Cárdenas."),
    ("SSA3V2-Q37", "HUM6.1",
     "Mesma base do item 36. Descolonização da Ásia e da África e os movimentos de libertação nacional."),
    ("SSA3V2-Q40", "HUM17.2", ""),
    ("SSA3V2-Q43", "HUM23",
     "Greve dos canaviais de 1963 na Zona da Mata."),

    # --- Humanas — Filosofia (1) ---
    ("SSA3V2-Q42", "HUM17.1", ""),

    # --- Matemática (23) ---
    ("SSA3V2-Q46", "M1.1a", "Porcentagem simples aplicada."),
    ("SSA3V2-Q47", "M3.2b", "Eventos mutuamente exclusivos e o evento complementar."),
    ("SSA3V2-Q48", "M2.4a", "Equação geral da reta e ponto de intersecção."),
    ("SSA3V2-Q49", "M1.2a", "Raízes e sinal da função."),
    ("SSA3V2-Q50", "M3.2c", "Probabilidade condicional em experimento sequencial, sem reposição."),
    ("SSA3V2-Q51", "M2.1b", "Relações métricas no triângulo retângulo, com figura."),
    ("SSA3V2-Q52", "M1.1b", "Grandezas inversamente proporcionais."),
    ("SSA3V2-Q53", "M2.4b", "Equação da circunferência a partir do centro e de pontos dados."),
    ("SSA3V2-Q54", "M3.2a", "Espaço amostral não equiprovável."),
    ("SSA3V2-Q55", "M2.2", "Transformações isométricas e homotéticas, sem cair em semelhança de triângulos."),
    ("SSA3V2-Q56", "M3.1a", "Histograma com dado real de Pernambuco: consumo de energia ou população dos municípios."),
    ("SSA3V2-Q57", "M2.1a", "Congruência e os casos LLL, LAL e ALA."),
    ("SSA3V2-Q58", "M1.1c", "Escala de planta ou maquete e o efeito da escala sobre a área."),
    ("SSA3V2-Q59", "M1.2b", "Do gráfico para a lei algébrica."),
    ("SSA3V2-Q60", "M2.4a", "Distância de ponto a reta."),
    ("SSA3V2-Q61", "M3.2d", "Estimativa de probabilidade por simulação computacional."),
    ("SSA3V2-Q62", "M1.1a", "Aumentos e descontos sucessivos, com a pegadinha do percentual composto."),
    ("SSA3V2-Q63", "M2.1c", "Lei dos senos."),
    ("SSA3V2-Q64", "M2.3", "Localização e movimentação: coordenadas e deslocamento no plano."),
    ("SSA3V2-Q65", "M2.1b", "Seno, cosseno e tangente numa situação-problema, sem figura pronta."),
    ("SSA3V2-Q66", "M3.1b", "Leitura crítica do fluxograma: qual condição está faltando."),
    ("SSA3V2-Q67", "M1.2a", "Amplitude, translação e leitura do gráfico da função periódica."),
    ("SSA3V2-Q68", "M2.4b", "Intersecção entre reta e circunferência."),

    # --- Ciências da Natureza — Biologia (9) ---
    ("SSA3V2-Q69", "BIO4.5", ""),
    ("SSA3V2-Q73", "BIO4.11",
     "Saneamento básico na Região Metropolitana do Recife."),
    ("SSA3V2-Q74", "BIO3.6", ""),
    ("SSA3V2-Q77", "BIO4.1", ""),
    ("SSA3V2-Q82", "BIO3.9", ""),
    ("SSA3V2-Q83", "BIO2.3", ""),
    ("SSA3V2-Q87", "BIO1.3", ""),
    ("SSA3V2-Q89", "BIO4.6",
     "Relações intraespecíficas: colônia, sociedade e competição."),
    ("SSA3V2-Q91", "BIO2.7",
     "Instituto Aggeu Magalhães (Fiocruz-PE) e a campanha de vacinação."),

    # --- Ciências da Natureza — Química (10) ---
    ("SSA3V2-Q70", "QUI11.3", "Cálculo da ddp a partir dos potenciais de redução."),
    ("SSA3V2-Q72", "QUI10.4", "Isomeria espacial: geométrica e óptica."),
    ("SSA3V2-Q78", "QUI10.5", "Eliminação e oxirredução."),
    ("SSA3V2-Q79", "QUI10.3", "Compostos halogenados e sulfurados."),
    ("SSA3V2-Q81", "QUI11.5", ""),
    ("SSA3V2-Q84", "QUI11.2", ""),
    ("SSA3V2-Q86", "QUI9.2",
     "Etanol da cana da Zona da Mata: balanço energético e impacto ambiental."),
    ("SSA3V2-Q90", "QUI9.1", ""),
    ("SSA3V2-Q92", "QUI10.8", ""),
    ("SSA3V2-Q94", "QUI9.4",
     "Geração solar no Sertão do São Francisco, em Petrolina."),

    # --- Ciências da Natureza — Física (8) ---
    ("SSA3V2-Q71", "FIS6.18", "Força magnética sobre carga e sobre condutor."),
    ("SSA3V2-Q75", "FIS6.6", ""),
    ("SSA3V2-Q76", "FIS7.10", ""),
    ("SSA3V2-Q80", "FIS7.15", ""),
    ("SSA3V2-Q85", "FIS6.14", ""),
    ("SSA3V2-Q88", "FIS5.4", ""),
    ("SSA3V2-Q93", "FIS6.5", ""),
    ("SSA3V2-Q95", "FIS8.1", ""),

    # --- Redação (linha só de pagamento) ---
    ("SSA3V2-RED", "RED", "Não é encomendada neste ciclo."),
]


# ---------------------------------------------------------------------------
# BLOCOS DE TEXTO — um único texto-base servindo a vários itens consecutivos.
# Espalhados por Português, Língua Estrangeira, Sociologia, Geografia e
# História, nas duas provas (o ciclo anterior só tinha bloco em Inglês).
# ---------------------------------------------------------------------------
BLOCOS_TEXTO = [
    ["SSA3V1-Q09", "SSA3V1-Q10"],
    ["SSA3V1-Q18I", "SSA3V1-Q19I", "SSA3V1-Q20I"],
    ["SSA3V1-Q21I", "SSA3V1-Q22I"],
    ["SSA3V1-Q18E", "SSA3V1-Q19E"],
    ["SSA3V1-Q25", "SSA3V1-Q26"],
    ["SSA3V1-Q40", "SSA3V1-Q41"],

    ["SSA3V2-Q05", "SSA3V2-Q06"],
    ["SSA3V2-Q18I", "SSA3V2-Q19I", "SSA3V2-Q20I"],
    ["SSA3V2-Q21I", "SSA3V2-Q22I"],
    ["SSA3V2-Q20E", "SSA3V2-Q21E"],
    ["SSA3V2-Q24", "SSA3V2-Q25"],
    ["SSA3V2-Q36", "SSA3V2-Q37"],
]


# ---------------------------------------------------------------------------
# Cota de Pernambuco — itens cuja sugestão ancora o contexto no estado.
# Conjunto explícito (antes era inferido de um marcador dentro do texto, que
# saiu junto com a metalinguagem).
# ---------------------------------------------------------------------------
PERNAMBUCO = {
    "SSA3V1-Q12", "SSA3V1-Q16", "SSA3V1-Q27", "SSA3V1-Q29", "SSA3V1-Q34",
    "SSA3V1-Q40", "SSA3V1-Q60", "SSA3V1-Q69", "SSA3V1-Q79", "SSA3V1-Q94",
    "SSA3V2-Q07", "SSA3V2-Q17", "SSA3V2-Q26", "SSA3V2-Q33", "SSA3V2-Q43",
    "SSA3V2-Q56", "SSA3V2-Q73", "SSA3V2-Q86", "SSA3V2-Q91", "SSA3V2-Q94",
}


# ---------------------------------------------------------------------------
# "Texto autoral?" (coluna M) = TRUE quando o texto E/OU a imagem do item são
# 100% produzidos pela banca, sem fonte publicada.
#
# Critério aplicado (documentado para auditoria):
#   * Matemática — autoral, salvo quando o item pede DADO REAL (histograma/box
#     plot com estatística do IBGE): aí a fonte é externa.
#   * Física e Química — autoral nos itens de estrutura, esquema e cálculo;
#     externo nos itens CTS/ambientais e nos de divulgação científica.
#   * Biologia — autoral em heredograma, esquema, teia e problema de genética;
#     externo em ecologia aplicada, ambiental e nos temas sociais.
#   * Português, Língua Estrangeira e Humanas — externo por natureza (texto
#     literário, jornalístico, documento, mapa, charge), salvo o item de
#     apresentação pessoal do V2, cujo perfil/currículo é escrito pela banca.
# ---------------------------------------------------------------------------
AUTORAL = {
    # Matemática V1 — todos autorais menos os dois de gráfico com dado real.
    "SSA3V1-Q46", "SSA3V1-Q47", "SSA3V1-Q48", "SSA3V1-Q49", "SSA3V1-Q50",
    "SSA3V1-Q51", "SSA3V1-Q53", "SSA3V1-Q54", "SSA3V1-Q55", "SSA3V1-Q56",
    "SSA3V1-Q57", "SSA3V1-Q58", "SSA3V1-Q59", "SSA3V1-Q61", "SSA3V1-Q62",
    "SSA3V1-Q63", "SSA3V1-Q64", "SSA3V1-Q65", "SSA3V1-Q66", "SSA3V1-Q67",
    "SSA3V1-Q68",
    # Matemática V2 — idem (fora o Q56, histograma com dado real de PE).
    "SSA3V2-Q46", "SSA3V2-Q47", "SSA3V2-Q48", "SSA3V2-Q49", "SSA3V2-Q50",
    "SSA3V2-Q51", "SSA3V2-Q52", "SSA3V2-Q53", "SSA3V2-Q54", "SSA3V2-Q55",
    "SSA3V2-Q57", "SSA3V2-Q58", "SSA3V2-Q59", "SSA3V2-Q60", "SSA3V2-Q61",
    "SSA3V2-Q62", "SSA3V2-Q63", "SSA3V2-Q64", "SSA3V2-Q65", "SSA3V2-Q66",
    "SSA3V2-Q67", "SSA3V2-Q68",

    # Física — autorais (situação-problema + figura da banca).
    "SSA3V1-Q71", "SSA3V1-Q72", "SSA3V1-Q77", "SSA3V1-Q78", "SSA3V1-Q84",
    "SSA3V1-Q91",
    "SSA3V2-Q71", "SSA3V2-Q75", "SSA3V2-Q76", "SSA3V2-Q80", "SSA3V2-Q88",
    "SSA3V2-Q93",

    # Química — autorais (estrutura, esquema de pilha, cálculo).
    "SSA3V1-Q70", "SSA3V1-Q73", "SSA3V1-Q76", "SSA3V1-Q80", "SSA3V1-Q81",
    "SSA3V1-Q86", "SSA3V1-Q87", "SSA3V1-Q93",
    "SSA3V2-Q70", "SSA3V2-Q72", "SSA3V2-Q78", "SSA3V2-Q79", "SSA3V2-Q81",
    "SSA3V2-Q84",

    # Biologia — autorais (heredograma, teia, cariótipo, problema).
    "SSA3V1-Q74", "SSA3V1-Q75", "SSA3V1-Q82", "SSA3V1-Q88", "SSA3V1-Q90",
    "SSA3V1-Q95",
    "SSA3V2-Q74", "SSA3V2-Q77", "SSA3V2-Q82", "SSA3V2-Q87", "SSA3V2-Q89",

    # Português — único caso: perfil/biodata/currículo web escrito pela banca.
    "SSA3V2-Q16",
}
