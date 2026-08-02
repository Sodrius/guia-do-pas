# -*- coding: utf-8 -*-
"""Tradução do rótulo interno do raio-x para o tópico oficial do programa do
manual SSA3 2027 (corpus/provas_oficiais/SSA3/2027/SSA3_2027_Manual.pdf).
Gerado/conferido manualmente em 2026-07-31; a chave é (materia, conteudo_raiox).

Onde fica o programa no PDF (páginas em índice 0 / página impressa):
    41 / 42  ANEXO V — PROGRAMAS PARA O SSA 3 + Competências gerais da BNCC
    42 / 43  Competências específicas de Linguagens e suas Tecnologias
    43 / 44  Competências da Produção Escrita (redação) + situações de nota zero
    44 / 45  LINGUAGENS — programa de Língua Portuguesa, itens 1 a 5
    45 / 46  Língua Portuguesa item 6 + Leituras indicadas + Língua Inglesa item 7
    46 / 47  Língua Inglesa item 7.4-7.5 + Língua Espanhola item 8
    47 / 48  MATEMÁTICA E SUAS TECNOLOGIAS — competências + programa, itens 1 a 3
    48 / 49  CIÊNCIAS DA NATUREZA — competências + programa, itens 1 a 7
             (1-4 Biologia, 5-8 Física, 9-11 Química)
    49 / 50  Ciências da Natureza, itens 8 a 11 + competências de Ciências Humanas
    50 / 51  CIÊNCIAS HUMANAS E SOCIAIS APLICADAS — programa, itens 1 a 23
             (História, Geografia, Filosofia e Sociologia em lista única)

Observações importantes para quem for auditar:
  * O programa do SSA 3 é MUITO mais curto que a taxonomia interna do raio-x.
    Matemática, por exemplo, tem só 8 subitens (1.1-1.2, 2.1-2.4, 3.1-3.2).
    Por isso vários rótulos internos ficaram em NAO_ENCONTRADOS: o assunto
    pertence ao programa do SSA 1 ou do SSA 2, não ao do SSA 3.
  * Biologia, Física e Química dividem UMA lista numerada única em Ciências da
    Natureza; História, Geografia, Filosofia e Sociologia dividem UMA lista
    única em Ciências Humanas. A referência indica a área e o item.
  * Não existe programa próprio de Artes Visuais no manual; o único tópico que
    trata de arte é Ciências Humanas, item 9.1.
"""

MANUAL_PDF = "corpus/provas_oficiais/SSA3/2027/SSA3_2027_Manual.pdf"
MANUAL_ANEXO = "ANEXO V — Programas para o SSA 3 (triênio 2024-2025-2026)"

# (materia, conteudo_do_raiox) -> (topico_oficial, referencia_no_manual)
CATALOGO_MANUAL = {

    # ------------------------------------------------------------------
    # ARTES VISUAIS
    # ------------------------------------------------------------------
    ("Artes Visuais", "Arte modernista"): (
        "Arte e cultura nos séculos XX e XXI",
        "Ciências Humanas, item 9.1",
    ),

    # ------------------------------------------------------------------
    # BIOLOGIA  (Ciências da Natureza, itens 1 a 4)
    # ------------------------------------------------------------------
    ("Biologia", "Biotecnologia"): (
        "Biotecnologia e sistemática",
        "Ciências da Natureza (Biologia), item 2.8",
    ),
    ("Biologia", "Ciclos Biogeoquímicos"): (
        "Ciclos biogeoquímicos",
        "Ciências da Natureza (Biologia), item 4.4",
    ),
    ("Biologia", "Desequilíbrios Ambientais"): (
        "Problemas ambientais: mudanças climáticas, desmatamento e poluição",
        "Ciências da Natureza (Biologia), item 4.11",
    ),
    ("Biologia", "Evidências e processos evolutivos"): (
        "Evidências da evolução e fatores evolutivos",
        "Ciências da Natureza (Biologia), itens 3.2 e 3.6",
    ),
    ("Biologia", "Extensões à análise mendeliana"): (
        "Padrões não mendelianos: interação gênica e alelos múltiplos",
        "Ciências da Natureza (Biologia), item 1.1",
    ),
    ("Biologia", "Genética de populações"): (
        "Noções de probabilidade e genética de populações",
        "Ciências da Natureza (Biologia), item 3.9",
    ),
    ("Biologia", "Mutações gênicas e cromossômicas"): (
        "Mutações gênicas e alterações cromossômicas",
        "Ciências da Natureza (Biologia), item 1.4",
    ),
    ("Biologia", "Relações Ecológicas"): (
        "Relações entre os seres vivos",
        "Ciências da Natureza (Biologia), item 4.6",
    ),

    # ------------------------------------------------------------------
    # FILOSOFIA  (Ciências Humanas)
    # ------------------------------------------------------------------
    ("Filosofia", "Ética e moral"): (
        "Ética no mundo contemporâneo",
        "Ciências Humanas, item 20",
    ),

    # ------------------------------------------------------------------
    # FÍSICA  (Ciências da Natureza, itens 5 a 8)
    # ------------------------------------------------------------------
    ("Física", "A Relatividade"): (
        "Relatividade Restrita: postulados e dilatação temporal",
        "Ciências da Natureza (Física), itens 7.1 a 7.5",
    ),
    ("Física", "Capacitores e associação de capacitores"): (
        "Capacitores: associação de capacitores",
        "Ciências da Natureza (Física), item 6.5",
    ),
    ("Física", "Comprimento de onda de Louis de Broglie"): (
        "Natureza ondulatória da matéria e dualidade onda-partícula",
        "Ciências da Natureza (Física), itens 7.14 e 7.15",
    ),
    ("Física", "Corrente, Resistência e Potência"): (
        "Grandezas elétricas: tensão, corrente, potência e energia",
        "Ciências da Natureza (Física), itens 6.8 a 6.10",
    ),
    ("Física", "Fenômenos ondulatórios"): (
        "Fenômenos oscilatórios e ondulatórios",
        "Ciências da Natureza (Física), item 5",
    ),
    ("Física", "Força elétrica e campo elétrico"): (
        "Lei de Coulomb e campo elétrico",
        "Ciências da Natureza (Física), itens 6.1 e 6.3",
    ),
    ("Física", "Força magnética"): (
        "Força e indução magnética",
        "Ciências da Natureza (Física), item 6.18",
    ),
    ("Física", "Indução eletromagnética"): (
        "Indução magnética: Leis de Faraday e Lenz",
        "Ciências da Natureza (Física), itens 6.18 e 6.19",
    ),
    ("Física", "Movimento Harmônico Simples"): (
        "Movimento harmônico simples",
        "Ciências da Natureza (Física), itens 5.2 e 5.3",
    ),
    ("Física", "Trabalho e potencial"): (
        "Energia potencial elétrica e potencial elétrico",
        "Ciências da Natureza (Física), item 6.4",
    ),

    # ------------------------------------------------------------------
    # GEOGRAFIA  (Ciências Humanas)
    # ------------------------------------------------------------------
    ("Geografia", "Agricultura e agropecuária - contexto brasileiro"): (
        "Atividades econômicas no campo e suas relações com a cidade",
        "Ciências Humanas, itens 12.1 e 12.2",
    ),
    ("Geografia", "Economia Brasileira"): (
        "Economia global e suas articulações com o local e o regional",
        "Ciências Humanas, item 13.2",
    ),
    ("Geografia", "Guerra Fria"): (
        "Bipolarização do mundo, Guerra Fria e os socialismos",
        "Ciências Humanas, item 5.1",
    ),
    ("Geografia", "Migração"): (
        "A relação entre migrações e processos culturais",
        "Ciências Humanas, item 21.2",
    ),
    ("Geografia", "Nova ordem mundial e Globalização"): (
        "Nova ordem mundial e processo de globalização",
        "Ciências Humanas, itens 7.1 e 11.2",
    ),
    ("Geografia", "Questão ambiental e Saneamento básico"): (
        "Aspectos socioambientais e relações de sustentabilidade",
        "Ciências Humanas, item 14 (saneamento: C. da Natureza, item 4.11)",
    ),
    ("Geografia", "Urbanização"): (
        "Dinâmica dos territórios urbanos e rurais",
        "Ciências Humanas, item 12.3",
    ),

    # ------------------------------------------------------------------
    # HISTÓRIA  (Ciências Humanas)
    # ------------------------------------------------------------------
    ("História", "Ditadura Militar"): (
        "Ditaduras e processos sociais nos séculos XX e XXI",
        "Ciências Humanas, itens 10.1 e 8.1",
    ),
    ("História", "Era Vargas"): (
        "Populismos, Estado e reformas políticas na América Latina",
        "Ciências Humanas, item 8.1",
    ),
    ("História", "Primeira República"): (
        "Crise do Império e advento da República",
        "Ciências Humanas, item 1.1",
    ),
    ("História", "Surgimento dos nazi-fascismos"): (
        "Conservadorismo e fascismos nos séculos XX e XXI",
        "Ciências Humanas, itens 10.1 e 18.1",
    ),

    # ------------------------------------------------------------------
    # LÍNGUA ESTRANGEIRA  (Linguagens, itens 7 e 8)
    # ------------------------------------------------------------------
    ("Língua estrangeira", "Interpretação de texto em Língua Espanhola"): (
        "Produção e circulação de discursos em Língua Espanhola",
        "Língua Espanhola, item 8",
    ),
    ("Língua estrangeira", "Interpretação de texto em Língua Inglesa"): (
        "Leitura, compreensão e interpretação de textos em Língua Inglesa",
        "Língua Inglesa, item 7",
    ),

    # ------------------------------------------------------------------
    # MATEMÁTICA  (programa próprio, itens 1 a 3)
    # ------------------------------------------------------------------
    ("Matemática", "Escalas"): (
        "Razão e proporção: Escala",
        "Matemática, item 1.1",
    ),
    ("Matemática", "Estudo da circunferência"): (
        "Geometria analítica: equação da circunferência",
        "Matemática, item 2.4",
    ),
    ("Matemática", "Estudo da reta"): (
        "Geometria analítica: equação da reta",
        "Matemática, item 2.4",
    ),
    ("Matemática", "Estudo do ponto"): (
        "Geometria analítica: representações algébricas e gráficas",
        "Matemática, item 2.4",
    ),
    ("Matemática", "Funções trigonométricas"): (
        "Funções seno, cosseno e tangente",
        "Matemática, item 1.2",
    ),
    ("Matemática", "Interpretação de gráficos e tabelas"): (
        "Análise de gráficos e diagramas: histograma e box plot",
        "Matemática, item 3.1",
    ),
    ("Matemática", "Porcentagem"): (
        "Porcentagem: aumentos e descontos percentuais sucessivos",
        "Matemática, item 1.1",
    ),
    ("Matemática", "Probabilidade"): (
        "Probabilidade da união, da intersecção e condicional",
        "Matemática, item 3.2",
    ),
    ("Matemática", "Razão, proporção e regra de 3"): (
        "Razão e proporção",
        "Matemática, item 1.1",
    ),
    ("Matemática", "Triângulo retângulo e relações trigonométricas"): (
        "Relações métricas e trigonométricas no triângulo retângulo",
        "Matemática, item 2.1",
    ),
    ("Matemática", "Triângulos"): (
        "Triângulos: congruência e semelhança de triângulos",
        "Matemática, item 2.1",
    ),

    # ------------------------------------------------------------------
    # PORTUGUÊS  (Linguagens, itens 1 a 6)
    # ------------------------------------------------------------------
    ("Português", "Compreensão e Interpretação textual"): (
        "Leitura e análise linguística/semiótica de textos",
        "Língua Portuguesa, item 6",
    ),
    ("Português", "Compreensão e interpretação textual"): (
        "Leitura e análise linguística/semiótica de textos",
        "Língua Portuguesa, item 6",
    ),
    ("Português", "Concordância nominal e verbal"): (
        "Aspectos linguísticos relativos ao português brasileiro",
        "Língua Portuguesa, item 6.5",
    ),
    ("Português", "Cordel e tradição oral pernambucana"): (
        "Obras significativas e suas diferentes matrizes culturais",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Crônica urbana e registro coloquial"): (
        "Análise de obras significativas da literatura brasileira",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Ensaio contemporâneo e pensamento indígena"): (
        "Literatura brasileira indígena e contemporânea",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Estrutura fragmentária da narrativa"): (
        "Aspectos estéticos, estilísticos e discursivos das obras",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Figuras de linguagem e recursos poéticos"): (
        "Recursos estilísticos e estéticos em múltiplos textos",
        "Língua Portuguesa, item 5.4",
    ),
    ("Português", "Interpretação de imagens, charges e tirinhas"): (
        "Efeitos de sentido dos recursos linguísticos e multissemióticos",
        "Língua Portuguesa, item 1.6",
    ),
    ("Português", "Literatura africana e afro-brasileira"): (
        "Literaturas afro-brasileira e africana",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Literatura africana e afrobrasileira"): (
        "Literaturas afro-brasileira e africana",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Literatura contemporânea e introspecção narrativa"): (
        "Literatura contemporânea impressa e digital",
        "Língua Portuguesa, item 5.2",
    ),
    ("Português", "Literatura contemporânea e regionalismo nordestino"): (
        "Análise de obras da literatura brasileira contemporânea",
        "Língua Portuguesa, itens 5.2 e 5.5",
    ),
    ("Português", "Literatura de testemunho e denúncia social"): (
        "Análise de obras e textos significativos da literatura brasileira",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Metapoesia e autorreferência"): (
        "Assimilações, rupturas e permanências nas estéticas literárias",
        "Língua Portuguesa, item 5.4",
    ),
    ("Português", "Modernismo"): (
        "Estéticas pré-modernistas, modernistas e pós-modernistas",
        "Língua Portuguesa, item 5.4",
    ),
    ("Português", "Narrador e ponto de vista"): (
        "Visões de mundo e contexto de produção nas obras literárias",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Oralidade e regionalismo"): (
        "Valores sociais do português popular falado e escrito",
        "Língua Portuguesa, item 6.6",
    ),
    ("Português", "Outros gêneros textuais"): (
        "Textos que transitam em mais de um campo de atuação",
        "Língua Portuguesa, item 6",
    ),
    ("Português", "Produções Contemporâneas"): (
        "Literatura contemporânea impressa e digital",
        "Língua Portuguesa, item 5.2",
    ),
    ("Português", "Tempos e modos verbais"): (
        "Recursos gramaticais que operam como modalizadores",
        "Língua Portuguesa, item 6.5",
    ),
    ("Português", "Variação linguística"): (
        "Formação sociolinguística do português brasileiro",
        "Língua Portuguesa, item 6.6",
    ),
    ("Português", "Versificação, linguagem poética e panorama de autores"): (
        "Análise de obras e textos significativos das literaturas",
        "Língua Portuguesa, item 5.5",
    ),
    ("Português", "Vozes do Discurso"): (
        "Marcas do discurso reportado, paráfrases e citações",
        "Língua Portuguesa, item 4.1",
    ),

    # ------------------------------------------------------------------
    # QUÍMICA  (Ciências da Natureza, itens 9 a 11)
    # ------------------------------------------------------------------
    ("Química", "Eletroquímica"): (
        "Eletroquímica: pilhas e eletrólise",
        "Ciências da Natureza (Química), itens 11.3 e 11.4",
    ),
    ("Química", "Funções orgânicas e nomenclaturas"): (
        "Estrutura e classificação dos compostos orgânicos",
        "Ciências da Natureza (Química), itens 10.2 e 10.3",
    ),
    ("Química", "Isomeria"): (
        "Isomeria",
        "Ciências da Natureza (Química), item 10.4",
    ),
    ("Química", "Propriedades dos compostos orgânicos"): (
        "Propriedades dos compostos orgânicos",
        "Ciências da Natureza (Química), item 10.3",
    ),
    ("Química", "Química ambiental"): (
        "Química e meio ambiente: relações de sustentabilidade",
        "Ciências da Natureza (Química), item 9.3",
    ),
    ("Química", "Reações orgânicas"): (
        "Reações Orgânicas: Substituição, Adição, Eliminação e Oxirredução",
        "Ciências da Natureza (Química), item 10.5",
    ),

    # ------------------------------------------------------------------
    # REDAÇÃO
    # ------------------------------------------------------------------
    ("Redação", ""): (
        "Redação dissertativo-argumentativa",
        "Competências da Produção Escrita, 2ª competência",
    ),

    # ------------------------------------------------------------------
    # SOCIOLOGIA  (Ciências Humanas)
    # ------------------------------------------------------------------
    ("Sociologia", "Antropologia e cultura"): (
        "Política, cultura e manifestações culturais no Brasil",
        "Ciências Humanas, item 2.1",
    ),
    ("Sociologia", "Construção étnico-racial do Brasil e o Racismo estrutural"): (
        "Movimentos sociais negros e questões femininas nas Américas",
        "Ciências Humanas, item 3.1",
    ),
    ("Sociologia", "Desigualdade, inclusão social e trabalho"): (
        "Relações sociais e mundo do trabalho no sistema neoliberal",
        "Ciências Humanas, itens 16.2, 22.1 e 23",
    ),
    ("Sociologia", "Direitos humanos"): (
        "A liberdade, direitos humanos e o pensamento filosófico",
        "Ciências Humanas, item 19",
    ),
    ("Sociologia", "Política, poder e Estado"): (
        "O pensamento político do mundo ocidental",
        "Ciências Humanas, item 18",
    ),
    ("Sociologia", "Questão indígena e Meio ambiente"): (
        "Identidade e reconhecimento dos grupos populacionais",
        "Ciências Humanas, item 21.1 (meio ambiente: item 20.2)",
    ),
}


# (materia, conteudo, motivo) — sem correspondente claro no programa do SSA 3.
# Para estes, topico_oficial() devolve o próprio conteúdo, inalterado.
NAO_ENCONTRADOS = [
    (
        "Biologia",
        "Material genético",
        "O programa do SSA 3 entra em Genética já pela hereditariedade (item 1) "
        "e pela genética moderna (item 2); estrutura/duplicação do DNA e RNA "
        "não aparecem como tópico. O mais próximo é 'Variabilidade genética e "
        "genomas' (item 2.5), que não é a mesma coisa.",
    ),
    (
        "Biologia",
        "Poríferos e Cnidários",
        "Zoologia/diversidade dos animais não consta do programa do SSA 3 "
        "(itens 1 a 4 cobrem genética, evolução e ecologia). Assunto de etapa "
        "anterior.",
    ),
    (
        "Biologia",
        "Vírus e Viroses",
        "Não há tópico de vírus/viroses no programa do SSA 3. A única menção "
        "correlata é 'Racismo, eugenia, vacinas e diversidades' (item 2.7), que "
        "trata do debate ético sobre vacinas, não da biologia viral.",
    ),
    (
        "Física",
        "Gravitação",
        "Não há bloco de Mecânica no programa do SSA 3. Astronomia (item 8) "
        "cobre Big Bang, formação planetária, evolução estelar e Sistema Solar, "
        "mas não a Lei da Gravitação Universal nem as Leis de Kepler.",
    ),
    (
        "Física",
        "Leis de Newton e suas aplicações",
        "Dinâmica não consta do programa do SSA 3 (itens 5 a 8: oscilações, "
        "eletromagnetismo, relatividade/quântica e astronomia). Conteúdo de "
        "etapa anterior.",
    ),
    (
        "Física",
        "Máquinas Térmicas",
        "Termodinâmica não consta do programa do SSA 3. Conteúdo de etapa "
        "anterior.",
    ),
    (
        "Geografia",
        "Atualidades",
        "'Atualidades' é rótulo interno, não um tópico do programa. O manual só "
        "traz recortes nomeados (item 7 'Transformações Globais Contemporâneas', "
        "item 11 globalização etc.); é preciso escolher o recorte antes de "
        "encomendar o item.",
    ),
    (
        "Geografia",
        "Geologia, relevo e solos",
        "O programa de Ciências Humanas do SSA 3 é de geografia humana e "
        "econômica; não há tópico de geologia, relevo ou pedologia. A única "
        "menção a solo é 'usos da terra' (item 12.1) e 'uso do solo e seus "
        "impactos' em Biologia (item 4.11), ambos na chave socioambiental.",
    ),
    (
        "História",
        "Imperialismo e neocolonialismo no século XIX",
        "O recorte do programa começa na crise do Império brasileiro (item 1.1) "
        "e no século XX; o item 6.1 trata da DESCOLONIZAÇÃO e dos movimentos de "
        "libertação, não da partilha imperialista oitocentista.",
    ),
    (
        "Matemática",
        "Conjuntos e Conjuntos Numéricos",
        "Não consta do programa do SSA 3, que em Números e Álgebra traz apenas "
        "razão/proporção (1.1) e funções seno, cosseno e tangente (1.2).",
    ),
    (
        "Matemática",
        "Função afim",
        "O único tópico de funções do SSA 3 é 'Funções seno, cosseno e tangente' "
        "(item 1.2). Função afim é de etapa anterior.",
    ),
    (
        "Matemática",
        "Função exponencial",
        "O único tópico de funções do SSA 3 é 'Funções seno, cosseno e tangente' "
        "(item 1.2). Função exponencial é de etapa anterior.",
    ),
    (
        "Matemática",
        "Introdução à geometria plana",
        "O bloco de Geometria do SSA 3 parte direto de triângulos (2.1), "
        "transformações geométricas (2.2), espaço e forma (2.3) e geometria "
        "analítica (2.4); não há tópico introdutório de geometria plana.",
    ),
    (
        "Matemática",
        "Medidas de dispersão",
        "Estatística descritiva não consta do SSA 3: o item 3 traz só análise de "
        "gráficos/diagramas (3.1) e probabilidade (3.2).",
    ),
    (
        "Matemática",
        "Medidas de tendência central",
        "Estatística descritiva não consta do SSA 3: o item 3 traz só análise de "
        "gráficos/diagramas (3.1) e probabilidade (3.2).",
    ),
    (
        "Matemática",
        "Poliedros e planificação de sólidos",
        "Geometria espacial não consta do programa do SSA 3. O tópico mais "
        "próximo é 'Espaço e forma: projeção ortogonal, localização e "
        "movimentação' (item 2.3), que é vista ortogonal, não poliedros nem "
        "planificação.",
    ),
    (
        "Matemática",
        "Polígonos",
        "O programa de geometria do SSA 3 nomeia apenas triângulos (item 2.1); "
        "polígonos em geral não aparecem.",
    ),
    (
        "Matemática",
        "Potenciação",
        "Não consta do programa do SSA 3 (Números e Álgebra cobre só razão e "
        "proporção e funções trigonométricas).",
    ),
    (
        "Matemática",
        "Progressão aritmética",
        "Sequências e progressões não constam do programa do SSA 3.",
    ),
]

# Índice auxiliar para consulta rápida dos não-encontrados.
NAO_ENCONTRADOS_CHAVES = frozenset((m, c) for m, c, _ in NAO_ENCONTRADOS)


def topico_oficial(materia: str, conteudo: str) -> str:
    """Devolve o tópico do manual; se não houver correspondência, devolve o
    conteúdo original inalterado (nunca inventa)."""
    entrada = CATALOGO_MANUAL.get((materia, conteudo))
    if entrada is None:
        return conteudo
    return entrada[0]


def referencia_manual(materia: str, conteudo: str) -> str:
    """Devolve a referência do tópico no manual (ex.: 'Química, item 10.4').
    Devolve string vazia quando o par não tem correspondência."""
    entrada = CATALOGO_MANUAL.get((materia, conteudo))
    if entrada is None:
        return ""
    return entrada[1]


def motivo_nao_encontrado(materia: str, conteudo: str) -> str:
    """Devolve o motivo pelo qual o par não foi mapeado, ou string vazia."""
    for m, c, motivo in NAO_ENCONTRADOS:
        if m == materia and c == conteudo:
            return motivo
    return ""
