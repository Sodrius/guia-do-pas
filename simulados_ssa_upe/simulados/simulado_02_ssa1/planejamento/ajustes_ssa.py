# -*- coding: utf-8 -*-
"""
Ajustes que aproximam as ideias da cara real da prova (ver ANATOMIA_ITEM_SSA.md).

Aplicados por gerar_paste_ideias.py sobre os bancos ideias_*.py:

1. PARES        — dois itens sobre um mesmo texto-base, como o SSA faz (4 pares de
                  conteúdo por prova + o bloco de Língua Estrangeira dividido em pares).
2. REESCRITAS   — troca de estímulo: mais charge/tirinha/cartum (o SSA usa ~4 por prova)
                  e retirada das obras excedentes (o SSA usa de 1 a 4 por prova).
3. SEM_OBRA     — linhas que deixam de carregar leitura indicada.
4. FORMATO      — todo item ganha a estrutura de alternativas do SSA.
5. HABILIDADES  — passa a variar de 3 a 5 códigos por item.

Chaves: (bloco, linha na planilha).
"""

# ---------------------------------------------------------------------------
# 1. Textos-base compartilhados por dois itens
#    (bloco, linha_a, linha_b): (texto-base,
#                                (comando_a, foco_a, armadilha_a),
#                                (comando_b, foco_b, armadilha_b))
# ---------------------------------------------------------------------------
PARES = {
    # ---------------- SIM2 (SSA 1) ----------------
    ("SIM2", 113, 114): (
        "uma reportagem local sobre saúde mental de adolescentes seguida da seção de comentários dos leitores, reproduzida na íntegra",
        ("pedir a característica do gênero jornalístico que a reportagem materializa",
         "condições de produção, circulação e recepção do texto jornalístico; projeto editorial",
         "distratores que descrevem características de artigo de opinião ou de divulgação científica como se fossem da reportagem"),
        ("pedir o que os comentários revelam sobre a recepção do texto",
         "gêneros da cultura digital e impacto do texto nas relações interpessoais",
         "alternativa que toma um comentário isolado como a posição do veículo")),
    ("SIM2", 123, 124): (
        "um perfil topográfico do trecho Recife–Garanhuns com tipos de rocha e espessura do solo, acompanhado de uma foto aérea de área degradada por extração mineral",
        ("pedir a relação entre estrutura geológica, relevo e formação dos solos no trecho",
         "morfoestruturas e morfoesculturas; intemperismo e formação de solos",
         "distrator que atribui o relevo do Planalto da Borborema a dobramentos modernos"),
        ("pedir qual instrumento de gestão ambiental se aplica à área degradada e por quê",
         "impacto ambiental, instrumentos de gestão e desenvolvimento sustentável",
         "alternativa que confunde recuperação de área degradada com licenciamento ambiental")),
    ("SIM2", 145, 146): (
        "a planta baixa de uma praça reformada, dividida em canteiro em setor circular, passeio retangular e área gramada, com todas as cotas em metros",
        ("pedir a razão entre a área do canteiro e a área total da praça",
         "razão e proporção entre grandezas geométricas",
         "distrator que devolve a diferença entre as áreas em vez da razão"),
        ("pedir a área a ser gramada",
         "área de figuras planas limitadas por segmentos de reta e arcos de circunferência",
         "alternativa que calcula a área do círculo inteiro em vez do setor")),
    ("SIM2", 172, 173): (
        "o relatório de um teste de impacto de capacete, com sensor de desaceleração, duas espumas de tempos de contato diferentes e o gráfico força-tempo de cada uma",
        ("pedir por que a espuma com maior tempo de contato reduz a força sobre a cabeça",
         "impulso, quantidade de movimento e teorema do impulso",
         "alternativa que afirma que a variação da quantidade de movimento é menor no capacete melhor"),
        ("pedir a energia dissipada no impacto",
         "trabalho, energia cinética e dissipação de energia mecânica",
         "distrator que trata o choque como perfeitamente elástico")),
    ("SIM2", 115, 116): (
        "a short news article in English about urban beekeeping on rooftops, with a photo caption",
        ("ask for the main idea of the text (not a detail)",
         "leitura global: ideia principal versus ideia secundária",
         "distrator que reproduz literalmente uma frase do texto que expressa ideia secundária"),
        ("ask for the value of a highlighted verb tense in the article and the effect it produces",
         "análise linguística no texto: Present Perfect versus Past Simple",
         "alternativa que traduz corretamente a frase mas erra o valor aspectual do tempo verbal")),
    ("SIM2", 117, 118): (
        "an English-language infographic on food waste, with figures, a short explanatory paragraph and a small cartoon in the corner",
        ("ask what the data allow one to conclude",
         "leitura integrada de texto verbal e não verbal; inferência a partir de dados",
         "distrator que generaliza para o mundo todo um número apresentado como local"),
        ("ask for the critical stance expressed by the cartoon in relation to the data",
         "humor gráfico e inferência de posicionamento",
         "alternativa que faz leitura literal da imagem e ignora a ironia")),
    ("SIM2", 119, 120): (
        "una nota breve en español sobre movilidad urbana en Bogotá, acompañada de dos señales de tránsito, una de España y otra de Argentina",
        ("pedir a ideia principal do texto",
         "compreensão global e distinção entre informação principal e secundária",
         "distrator que apresenta um dado verdadeiro do texto, mas periférico à ideia central"),
        ("pedir o que a diferença de vocabulário entre as duas placas revela sobre a língua espanhola",
         "variação linguística e a língua como fenômeno (geo)político e cultural",
         "alternativa que hierarquiza as variedades, tratando o espanhol peninsular como o correto")),
    ("SIM2", 121, 122): (
        "una campaña en español sobre consumo responsable de agua, con eslogan, subtexto explicativo y una viñeta final",
        ("pedir o efeito de sentido do slogan em relação ao subtexto",
         "relação entre partes do texto e recursos de persuasão",
         "distrator que atribui ao slogan uma informação que só aparece no subtexto"),
        ("pedir de que depende o efeito de humor da viñeta",
         "leitura multissemiótica e inferência em língua estrangeira",
         "alternativa que explica o humor por um dado cultural que a viñeta não fornece")),

    # ---------------- SSA2V1 ----------------
    ("SSA2V1", 14, 15): (
        "o resumo (abstract) de um artigo científico sobre plantio de corais e a manchete com que um portal de notícias divulgou o mesmo estudo",
        ("pedir como o resumo hierarquiza as informações e sinaliza a confiabilidade dos dados",
         "organização tópica do texto de divulgação científica e índices de confiabilidade",
         "distrator que toma uma projeção do resumo como resultado já verificado"),
        ("pedir onde a manchete extrapola o resumo",
         "checagem, graus de parcialidade e seleção lexical no título",
         "distrator que aponta como extrapolação um dado efetivamente presente no resumo")),
    ("SSA2V1", 36, 37): (
        "um quadro com a participação de países no PIB mundial, no orçamento de uma organização internacional e na etapa de maior valor agregado de uma cadeia global de produção",
        ("pedir o que os dados revelam sobre a hierarquia entre Estados",
         "Nova Ordem Mundial, organismos internacionais e assimetria de poder",
         "alternativa que trata as organizações internacionais como neutras por serem multilaterais"),
        ("pedir qual fase do capitalismo os dados caracterizam",
         "fases do capitalismo e divisão internacional do trabalho",
         "distrator que toma o volume de exportação como sinônimo de posição de comando na cadeia")),
    ("SSA2V1", 53, 54): (
        "o projeto de uma embalagem em forma de prisma hexagonal regular, com a planificação cotada e um esquema das faixas de cor que a gráfica pode aplicar às faces laterais",
        ("pedir a área total de material usado na embalagem",
         "planificação e área total de prismas",
         "distrator que esquece uma das bases"),
        ("pedir de quantos modos distintos as faixas de cor podem ser distribuídas pelas faces laterais",
         "princípio multiplicativo e permutação com restrição",
         "alternativa que ignora a restrição de cores repetidas em faces vizinhas")),
    ("SSA2V1", 77, 78): (
        "a descrição de um fogão solar caseiro que aquece água em um recipiente escuro, com a curva de aquecimento medida, e as equações termoquímicas da combustão equivalente em um fogão a gás",
        ("pedir a quantidade de calor de uma das etapas da curva de aquecimento",
         "calor sensível, calor latente e mudanças de estado",
         "distrator que usa calor específico no patamar de mudança de estado"),
        ("pedir a variação de entalpia da combustão a partir das equações intermediárias",
         "Lei de Hess e manipulação de equações termoquímicas",
         "alternativa que soma as entalpias sem inverter o sinal da equação invertida")),
    ("SSA2V1", 19, 20): (
        "a short article in English about a community library project in a low-income neighbourhood, followed by two messages exchanged by the volunteers who run it",
        ("ask for the author's main purpose in the article",
         "propósito comunicativo e ponto de vista do autor",
         "distrator que confunde o propósito do autor com o tema geral do texto"),
        ("ask for the meaning of one highlighted expression in the messages",
         "recursos lexicais e phrasal verbs nos gêneros digitais",
         "alternativa que dá o sentido literal do verbo, ignorando o phrasal verb")),
    ("SSA2V1", 21, 22): (
        "two short news pieces in English on the same electric-car announcement, from outlets with different stances, plus a chart on screen time published alongside one of them",
        ("ask which stance each text takes and what signals it",
         "pontos de vista, wh-questions e linking words",
         "distrator que identifica a posição pelo tamanho do texto e não pelos marcadores"),
        ("ask what the chart supports",
         "leitura de dados em língua estrangeira e inferência controlada",
         "alternativa que inverte a leitura de duas faixas do gráfico")),
    ("SSA2V1", 23, 24): (
        "an excerpt from a young-adult novel in English with a first-person narrator, printed next to a public campaign poster about ocean plastic that the character is looking at",
        ("ask what the narrator's choice of words reveals about their feelings",
         "inferência de estado emocional a partir de escolhas lexicais",
         "distrator que atribui ao narrador uma emoção afirmada por outro personagem"),
        ("ask how the poster's slogan and fine print work together",
         "relação entre partes do texto publicitário e persuasão",
         "alternativa que atribui ao slogan um dado que só o texto miúdo traz")),
    ("SSA2V1", 25, 26): (
        "una nota en español sobre un programa de huertas urbanas en Montevideo, con foto y pie de foto, y cuatro conectores destacados en el cuerpo del texto",
        ("pedir a ideia principal e a função da legenda",
         "compreensão global e relação texto-imagem",
         "distrator que toma a legenda como tese do texto"),
        ("pedir a relação sintático-semântica estabelecida por um dos conectores destacados",
         "marcadores e conectores discursivos",
         "alternativa que confunde 'aunque' (concessão) com 'porque' (causa)")),
    ("SSA2V1", 27, 28): (
        "dos versiones de la misma noticia sobre consumo doméstico de energía, una de España y otra de México, acompañadas del infográfico usado por ambas",
        ("pedir o que as diferenças de tratamento e vocabulário revelam sobre a língua espanhola",
         "variação linguística e aspectos socioculturais dos povos hispânicos",
         "distrator que classifica uma das variedades como incorreta"),
        ("pedir a conclusão sustentada pelos dados do infográfico",
         "leitura de texto multissemiótico em língua estrangeira",
         "alternativa que troca a unidade de medida ao comparar dois itens")),
    ("SSA2V1", 29, 30): (
        "un fragmento de crónica en español sobre la rutina de un repartidor de aplicación, seguido del cartel de una campaña por los derechos de los migrantes que él ve en la calle",
        ("pedir o efeito de sentido de uma expressão destacada na crônica",
         "efeitos de sentido provocados por escolhas lexicais",
         "distrator que dá o sentido dicionarizado, fora do contexto"),
        ("pedir a função da pergunta retórica do cartaz na construção do apelo",
         "recursos de persuasão e direitos humanos no universo hispanofalante",
         "alternativa que trata a pergunta como pedido literal de informação")),

    # ---------------- SSA2V2 ----------------
    ("SSA2V2", 108, 109): (
        "dois gráficos do mesmo estudo científico — o do artigo original e o simplificado por um site de notícias — e a sequência de stories com que uma estudante divulgou o resultado",
        ("pedir o que a simplificação do gráfico perdeu",
         "divulgação científica, recursos multissemióticos e fidelidade ao dado",
         "distrator que condena a simplificação em si, e não a perda específica de informação"),
        ("pedir o efeito das ferramentas interativas dos stories sobre a construção do relato",
         "gêneros da cultura digital e coautoria do público",
         "alternativa que trata a interação como mera decoração da narrativa")),
    ("SSA2V2", 131, 132): (
        "um quadro com sanções econômicas aplicadas por um bloco a um país, a dependência comercial entre eles e o rendimento médio da população afetada por sexo e cor/raça",
        ("pedir a leitura geopolítica do instrumento das sanções",
         "Nova Ordem Mundial, poder econômico e organismos internacionais",
         "alternativa que trata sanções como medidas exclusivamente jurídicas e neutras"),
        ("pedir o que os dados de rendimento revelam sobre a distribuição interna do impacto",
         "desigualdades socioeconômicas, de gênero e étnico-raciais",
         "distrator que trata os marcadores isoladamente e perde o efeito combinado")),
    ("SSA2V2", 153, 154): (
        "a variação do índice de preços de três itens ao longo de um ano, o peso de cada item na cesta e o histograma dos gastos das famílias por faixa de renda",
        ("pedir a inflação acumulada da cesta",
         "índices ponderados e variação percentual acumulada",
         "alternativa que tira a média simples das variações"),
        ("pedir a leitura correta do histograma, cujas classes têm amplitudes desiguais",
         "histograma, classes e densidade de frequência",
         "distrator que identifica a classe modal pela barra mais alta sem considerar a amplitude")),
    ("SSA2V2", 189, 190): (
        "o registro de uma aula prática em que a mesma fonte de calor aquece, lado a lado, uma panela com água e outra com óleo, com leituras em três escalas termométricas",
        ("pedir qual leitura termométrica está incorreta e a conversão certa",
         "escalas Celsius, Fahrenheit e Kelvin e conversão entre elas",
         "alternativa que aplica a relação de Celsius para Kelvin usando fator multiplicativo"),
        ("pedir qual líquido atinge determinada temperatura primeiro e por quê",
         "calor específico e capacidade térmica",
         "distrator que associa maior calor específico a aquecimento mais rápido")),
    ("SSA2V2", 115, 116): (
        "an opinion column in English about four-day work weeks, with one paragraph presenting the opposite view, followed by a reader's product review written in informal English",
        ("ask what function the contrasting paragraph performs in the column",
         "estrutura argumentativa e contra-argumento em língua estrangeira",
         "alternativa que atribui ao autor a posição do parágrafo de contraponto"),
        ("ask what the language choices of the review reveal about its intended reader",
         "registro, recursos lexicais e adequação ao gênero digital",
         "distrator que interpreta a informalidade como falta de credibilidade")),
    ("SSA2V2", 117, 118): (
        "two headlines in English about the same climate report, one containing a modal verb of possibility, and a short text about a traditional festival affected by the climate change described",
        ("ask how the modal verb changes the claim",
         "modalização e ponto de vista no título",
         "alternativa que trata as duas manchetes como afirmações equivalentes"),
        ("ask for the meaning of an unfamiliar cultural term in the second text",
         "inferência lexical a partir do contexto",
         "distrator que oferece um sentido plausível, mas contrariado por uma pista do texto")),
    ("SSA2V2", 119, 120): (
        "a set of numbered instructions in English for a science experiment and the short biography of the scientist who designed it",
        ("ask what would happen if one step were skipped",
         "leitura de gênero instrucional e inferência de consequência",
         "alternativa que descreve consequência de outro passo do procedimento"),
        ("ask which statement about the scientist is supported by the text",
         "localização de informação explícita e distinção do que o texto não afirma",
         "distrator com informação verdadeira no mundo, mas ausente do texto")),
    ("SSA2V2", 121, 122): (
        "un reportaje breve en español sobre ferias de trueque en Buenos Aires, con la declaración de una participante y una oración condicional y otra concesiva destacadas",
        ("pedir o que a fala da participante acrescenta ao texto informativo",
         "discurso reportado e função do depoimento",
         "alternativa que toma a fala da participante como posição do veículo"),
        ("pedir a relação lógica estabelecida em um dos trechos destacados",
         "relações sintático-semânticas de condição, concessão e consequência",
         "distrator que troca condição por causa")),
    ("SSA2V2", 123, 124): (
        "un mapa de los países hispanohablantes con las lenguas originarias cooficiales, un párrafo sobre política lingüística y un cuadro comparativo de precios de la canasta básica en tres países",
        ("pedir o que o caso revela sobre a língua como fenômeno político",
         "espanhol como fenômeno (geo)político, histórico e cultural",
         "alternativa que trata o espanhol como língua única e homogênea na região"),
        ("pedir a comparação correta dos preços, atentando para a nota sobre conversão de moeda",
         "leitura de dados com atenção a unidades e notas de rodapé",
         "distrator que compara valores sem considerar a nota sobre conversão")),
    ("SSA2V2", 125, 126): (
        "un fragmento de cuento en español con narrador en primera persona y final abierto, publicado al lado de una pieza gráfica de campaña de vacunación con pictogramas",
        ("pedir a leitura do desfecho sustentada pelo texto",
         "inferência narrativa e controle de leitura em língua estrangeira",
         "alternativa que fecha o sentido com informação não autorizada pelo texto"),
        ("pedir o efeito de sentido produzido pela diagramação da peça gráfica",
         "recursos multimodais e diagramação",
         "distrator que atribui o sentido apenas ao texto verbal")),
}

# ---------------------------------------------------------------------------
# 2. Estímulos reescritos (charge/tirinha/cartum e itens que perdem a obra)
# ---------------------------------------------------------------------------
REESCRITAS = {
    # --- SIM2: mais gênero gráfico-humorístico
    ("SIM2", 141): "ESTÍMULO: charge em que um usuário recebe recomendações idênticas de três plataformas diferentes, com crédito do chargista. COMANDO: pedir a crítica que a charge dirige à mediação algorítmica do gosto. FOCO: padronização, cultura de massa e ilusão de escolha. ARMADILHA: alternativa que lê a charge como elogio à personalização.",
    ("SIM2", 133): "ESTÍMULO: charge sobre ocupação de encosta em morro urbano, publicada depois de um período de chuvas fortes, com crédito do veículo. COMANDO: pedir o que a charge revela sobre a produção social do risco. FOCO: vulnerabilidade, desigualdade socioespacial e desastre como fenômeno social. ARMADILHA: distrator que atribui a tragédia unicamente ao volume de chuva.",
    ("SIM2", 126): "ESTÍMULO: cartum em que uma personagem explica um fenômeno por superstição enquanto outra apresenta um gráfico, ambas com a mesma convicção. COMANDO: pedir o critério que distingue os dois discursos. FOCO: filosofia, mito, ciência e senso comum; critérios de validação. ARMADILHA: alternativa que separa os discursos apenas pelo grau de dificuldade da linguagem.",
    # --- SIM2: itens que deixam de usar obra da lista
    ("SIM2", 105): "ESTÍMULO: a rubrica e três falas de uma cena de auto medieval encenada por um grupo escolar pernambucano, com a foto da montagem. COMANDO: pedir qual elemento constitutivo do teatro sustenta a leitura proposta. FOCO: personagem-tipo, rubrica, espaço cênico e a relação entre texto e encenação. ARMADILHA: distrator que confunde rubrica (didascália) com fala de personagem.",
    ("SIM2", 108): "ESTÍMULO: cartilha de um conselho municipal sobre consulta prévia a comunidades indígenas e o trecho de uma carta pública assinada por lideranças da região. COMANDO: pedir o que a aproximação dos dois textos evidencia sobre representação e direitos. FOCO: textos normativos, participação social e discursos de invisibilização. ARMADILHA: alternativa que confunde o direito de consulta com direito de veto absoluto.",
    ("SIM2", 110): "ESTÍMULO: trecho de um romance histórico ambientado na Bahia do século XVII, com três palavras de época em destaque. COMANDO: pedir o efeito de sentido produzido pela escolha lexical. FOCO: campo semântico, ordenação e contraposição de palavras; construção da ambientação pelo léxico. ARMADILHA: alternativa que trata o vocabulário como mera dificuldade de leitura, sem função estética.",

    # --- SSA2V1
    ("SSA2V1", 8): "ESTÍMULO: charge que contrapõe a capa de uma revista dos anos 1970 e a miniatura de um vídeo atual, ambas com o mesmo apelo. COMANDO: pedir a permanência que a charge aponta entre indústria cultural e cultura digital. FOCO: padronização, fetichização e produção de necessidades. ARMADILHA: distrator que conclui que a internet acabou com a indústria cultural.",
    ("SSA2V1", 39): "ESTÍMULO: charge eleitoral em que dois candidatos disputam o mesmo palanque, um invocando 'o povo' e outro 'os técnicos'. COMANDO: pedir a análise sociológica das concepções de poder em disputa. FOCO: poder, Estado, ideologia e representação política. ARMADILHA: distrator que classifica qualquer apelo popular como populismo.",
    ("SSA2V1", 50): "ESTÍMULO: tirinha em três quadros em que dois estudantes recebem o mesmo diploma e encontram portas diferentes. COMANDO: pedir o que a tirinha evidencia sobre o limite da escolaridade como igualador. FOCO: desigualdade educacional e racismo estrutural. ARMADILHA: alternativa que conclui que a escolaridade não tem efeito nenhum sobre a trajetória.",
    ("SSA2V1", 16): "ESTÍMULO: uma cena de romance realista brasileiro em que o narrador interpreta um gesto e a reprodução de uma pintura realista de interior burguês. COMANDO: pedir o procedimento comum de construção do olhar nas duas obras. FOCO: realismo como recorte e enquadramento, não como cópia do real. ARMADILHA: distrator que define realismo como retrato fiel da realidade.",
    ("SSA2V1", 34): "ESTÍMULO: um trecho de romance oitocentista em que a voz da personagem escravizada é dada em primeira pessoa e uma pintura da mesma época que representa pessoas escravizadas sem rosto individualizado. COMANDO: pedir o que a aproximação revela sobre autoria e representação. FOCO: intertextualidade e interdiscursividade entre linguagens e épocas. ARMADILHA: alternativa que iguala as duas representações por tratarem do mesmo tema.",

    # --- SSA2V2
    ("SSA2V2", 128): "ESTÍMULO: charge em que o mesmo discurso sai de duas tesouras de edição e chega a públicos opostos. COMANDO: pedir como a charge representa a produção de sentido pela edição. FOCO: mídia, ideologia e descontextualização. ARMADILHA: distrator que trata os dois cortes como igualmente fiéis por usarem o mesmo material.",
    ("SSA2V2", 141): "ESTÍMULO: cartum com um orador diante de dois públicos, dizendo 'a nação' para um e 'os cidadãos' para outro. COMANDO: pedir o efeito ideológico de cada escolha. FOCO: ideologia, representação política e legitimação. ARMADILHA: alternativa que trata as duas expressões como sinônimas.",
    ("SSA2V2", 144): "ESTÍMULO: tirinha que justapõe um anúncio de eletrodoméstico dos anos 1950 e um atual, com a mesma personagem. COMANDO: pedir o que permanece e o que muda na representação do trabalho doméstico. FOCO: estrutura patriarcal, publicidade e divisão sexual do trabalho. ARMADILHA: distrator que afirma que a publicidade atual eliminou o estereótipo.",
    ("SSA2V2", 104): "ESTÍMULO: um período longo de romance romântico brasileiro, com encadeamento de subordinadas, reescrito em três versões com pontuação diferente. COMANDO: pedir qual versão preserva a relação lógica original e por quê. FOCO: coordenação, subordinação e efeitos da pontuação sobre o sentido. ARMADILHA: distrator que elege a versão mais curta como necessariamente mais clara.",
}

# ---------------------------------------------------------------------------
# 3. Linhas que deixam de carregar obra da lista
#    SIM2 fica com 3 obras; V1 e V2 ficam com 4 — a faixa que o SSA usa de fato.
# ---------------------------------------------------------------------------
SEM_OBRA = {
    ("SIM2", 105), ("SIM2", 108), ("SIM2", 110),
    ("SSA2V1", 16), ("SSA2V1", 34),
    ("SSA2V2", 104), ("SSA2V2", 113), ("SSA2V2", 148),
}

# ---------------------------------------------------------------------------
# 4. Formato das alternativas
# ---------------------------------------------------------------------------
FMT_COMPLETA = ("FORMATO: enunciado incompleto — as cinco alternativas, em minúscula, "
                "completam a frase, no padrão “... é CORRETO afirmar que”.")
FMT_JUSTIFICA = ("FORMATO: alternativas compostas — resposta seguida da justificativa "
                 "no mesmo período (“..., pois ...”), com o erro de justificativa "
                 "sustentando pelo menos dois distratores.")
FMT_DIRETA = ("FORMATO: pergunta direta (“Assinale a alternativa CORRETA...”), "
              "cinco alternativas independentes e paralelas.")

# 2 itens por prova com alternativa composta, em Ciências da Natureza
JUSTIFICATIVA = {("SIM2", 173), ("SIM2", 187),
                 ("SSA2V1", 80), ("SSA2V1", 86),
                 ("SSA2V2", 173), ("SSA2V2", 184)}

# ---------------------------------------------------------------------------
# 5. Habilidades: 3 a 5 por item. O 5º código sai deste conjunto por área,
#    escolhendo o primeiro que ainda não estiver na lista do item.
# ---------------------------------------------------------------------------
# Habilidades que deixaram de fazer sentido depois que o item passou a dividir
# texto-base com outro (o estímulo mudou).
HABILIDADES_SUBSTITUIDAS = {
    ("SIM2", 145): {"EM13CHS301": "EM13MAT307"},
}

QUINTO_CODIGO = {
    "Linguagens": ["EM13LGG101", "EM13LP01", "EM13LGG104"],
    "Humanas": ["EM13CHS101", "EM13CHS106", "EM13CHS103"],
    "Matematica": ["EM13MAT101", "EM13MAT104", "EM13MAT315"],
    "Natureza": ["EM13CNT301", "EM13CNT303", "EM13CNT302"],
}
