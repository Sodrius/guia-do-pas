# -*- coding: utf-8 -*-
"""Catálogo dos TÓPICOS do programa oficial do SSA 3 (ANEXO V do manual do
candidato 2027) — a lista fechada de onde todo "Conteúdo planejado" tem de sair.

Fonte: corpus/provas_oficiais/SSA3/2027/SSA3_2027_Manual.pdf
       ANEXO V — PROGRAMAS PARA O SSA 3 (triênio 2024-2025-2026), páginas
       impressas 44 a 51 (índice 0: páginas 43 a 50).

Diferença para catalogo_manual_ssa3.py: aquele traduz o rótulo INTERNO do raio-x
para o tópico oficial (chave = rótulo do raio-x). Este aqui é o caminho inverso e
é o que manda na recalibração: a lista oficial completa, com código do manual,
para que o planejamento seja escrito A PARTIR do manual e não a partir da
taxonomia interna. O código (ex.: "10.4") é o número real do item no Anexo V.

Convenção das chaves: <SIGLA><item do manual><letra opcional>, em que a letra
só existe quando um item do manual junta vários tópicos distintos numa frase só
(ex.: 1.1 de Matemática traz porcentagem, regra de três e escala).

Siglas: P=Português, LI=Língua Inglesa, LE=Língua Espanhola, M=Matemática,
BIO/FIS/QUI=Ciências da Natureza, HUM=Ciências Humanas (lista única partilhada
por História, Geografia, Filosofia e Sociologia).
"""

# --------------------------------------------------------------------------
# LINGUAGENS — Língua Portuguesa (itens 1 a 6)
# --------------------------------------------------------------------------
PORTUGUES = {
    "P1.1": "Características dos textos jornalísticos em meio digital: multimodalidade, interatividade e hipertextualidade",
    "P1.2": "Impactos das novas tecnologias digitais da informação e comunicação para o jornalismo",
    "P1.3": "Interesses sociopolíticos que movem o campo jornalístico",
    "P1.4": "Tratamento da informação: a informação como mercadoria e a checagem de informação",
    "P1.5": "Relação entre textos que se referem ao mesmo fato em diferentes fontes, suportes e mídias",
    "P1.6": "Efeitos de sentido dos recursos linguísticos e multissemióticos",
    "P1.7": "Graus de (im)parcialidade: comparação de relatos e recorte de fatos e dados",
    "P2.1": "Gêneros de apresentação pessoal: perfis, gifs biográficos, biodata e currículo web",
    "P2.2": "Uso de ferramentas digitais de leitura e escrita",
    "P3.1": "Análise crítica de diferentes discursos e visões de mundo nas mídias sociais",
    "P3.2": "Textualidade: organização tópica das ideias, tópico frasal e ideias secundárias",
    "P3.3": "Textos da esfera política: implícitos, modalizadores e estratégias argumentativas",
    "P3.4": "Textos reivindicatórios e normativos: consumo consciente e consciência socioambiental",
    "P4.1": "Marcas do discurso reportado, paráfrases e citações em resumos e resenhas",
    "P4.2": "Leitura e análise das especificidades dos gêneros de divulgação científica",
    "P5.1": "Ciberliteratura: literatura produzida na web, remidiação, multimídia e transmídia",
    "P5.2": "Sequência expandida: literatura contemporânea impressa e digital",
    "P5.3": "Literatura de autoria feminina local e regional",
    "P5.4": "Estéticas pré-modernistas, modernistas e pós-modernistas: assimilações, rupturas e permanências",
    "P5.5": "Análise de obras significativas das literaturas brasileira, portuguesa, africana e latino-americana",
    "P6.1": "Estudo de elementos lexicais: ambiguidade, expressividade, coesão lexical e progressão",
    "P6.2": "Especificidades do texto argumentativo: estratégias de convencimento e sustentação da opinião",
    "P6.3": "Relações de intertextualidade e interdiscursividade: paráfrase, citação, epígrafe, alusão e paródia",
    "P6.4": "Relações lógico-semânticas: operadores argumentativos e relações lógico-discursivas",
    "P6.5": "Aspectos linguísticos do português brasileiro: modalizadores e estratégias de impessoalização",
    "P6.6": "Formação sociolinguística do português brasileiro: valores sociais, variação e preconceito linguístico",
}

# --------------------------------------------------------------------------
# LINGUAGENS — Língua Inglesa (item 7) e Língua Espanhola (item 8)
# --------------------------------------------------------------------------
INGLES = {
    "LI7.1a": "Leitura de textos multissemióticos em língua inglesa: diversidade, identidade e respeito",
    "LI7.1b": "Análise linguística: processos de formação de palavras, cognates, false cognates e idioms",
    "LI7.1c": "Análise linguística: tempos verbais compostos (Present Perfect, Past Perfect) e linking words",
    "LI7.2a": "Significados literais e implícitos em gêneros literários (poems, lyrics, novels e plays)",
    "LI7.2b": "Análise linguística: modal verbs, phrasal verbs e collocations",
    "LI7.2c": "Análise linguística: relative clauses, passive voice e reflexive pronouns",
    "LI7.3a": "Discursos em meios digitais: propósitos, intencionalidades e identificação de fake news",
    "LI7.3b": "Análise linguística: reference words, direct and reported speech e indirect questions",
    "LI7.4a": "Letramento crítico e temas contemporâneos transversais em língua inglesa",
    "LI7.4b": "Análise linguística: variação linguística, compound words, determiners, infinitive e -ing forms",
}

ESPANHOL = {
    "LE8.1": "Estrutura e funcionamento de textos dissertativos e expositivos em língua espanhola",
    "LE8.2": "Organização linguística e funcionamento social de gêneros digitais em língua espanhola",
    "LE8.3": "Falsos cognatos e relações de sentido construídas pelo processo de formação de palavras",
    "LE8.4": "Relações de temporalidade em ações passadas: estrutura e funcionamento dos tempos pretéritos",
    "LE8.5": "Pronomes complemento e a interdependência entre as partes de um enunciado",
    "LE8.6": "Efeitos de sentido provocados pelo uso de determinadas palavras ou expressões",
    "LE8.7": "Função de marcadores e conectores linguísticos para a coesão e a coerência textual",
    "LE8.8": "Relações sintático-semânticas entre partes de um texto: oposição, causa, consequência e condição",
    "LE8.9": "Efeitos de sentido originados pela diagramação do texto e por recursos multimodais",
    "LE8.10": "A variação linguística como aspecto constitutivo da língua espanhola",
    "LE8.11": "A relação entre o universo cultural hispanofalante e a língua espanhola",
    "LE8.12": "A língua espanhola como fenômeno (geo)político, histórico, social e cultural",
    "LE8.13": "Meio ambiente e consumo, Direitos Humanos e temas científicos no universo hispanofalante",
}

# --------------------------------------------------------------------------
# MATEMÁTICA E SUAS TECNOLOGIAS (itens 1 a 3)
# --------------------------------------------------------------------------
MATEMATICA = {
    "M1.1a": "Razão e proporção: porcentagem, aumentos e descontos percentuais sucessivos",
    "M1.1b": "Razão e proporção: grandezas proporcionais",
    "M1.1c": "Razão e proporção: escala",
    "M1.2a": "Funções seno, cosseno e tangente: domínio, imagem, período, valores máximos e mínimos e raízes",
    "M1.2b": "Funções periódicas: relações entre as representações algébrica, tabular e no plano cartesiano",
    "M2.1a": "Triângulos: congruência e semelhança de triângulos",
    "M2.1b": "Relações métricas e trigonométricas no triângulo retângulo",
    "M2.1c": "Lei dos senos e lei dos cossenos",
    "M2.2": "Transformações geométricas: transformações isométricas e homotéticas",
    "M2.3": "Espaço e forma: projeção ortogonal, localização e movimentação",
    "M2.4a": "Geometria analítica: representações algébrica e gráfica da equação da reta",
    "M2.4b": "Geometria analítica: representações algébrica e gráfica da equação da circunferência",
    "M3.1a": "Análise de gráficos e diagramas: leitura e interpretação de histograma e box plot",
    "M3.1b": "Análise de gráficos e diagramas: leitura, análise e execução de fluxogramas",
    "M3.2a": "Probabilidade: espaços amostrais equiprováveis e não-equiprováveis",
    "M3.2b": "Probabilidade da união e da intersecção de eventos",
    "M3.2c": "Probabilidade condicional",
    "M3.2d": "Cálculo de probabilidades a partir das frequências relativas da ocorrência de um evento",
}

# --------------------------------------------------------------------------
# CIÊNCIAS DA NATUREZA — Biologia (itens 1 a 4)
# --------------------------------------------------------------------------
BIOLOGIA = {
    "BIO1.1": "Hereditariedade e diversidade da vida: padrões mendelianos e não mendelianos, interação gênica e alelos múltiplos",
    "BIO1.2": "Ligações gênicas, recombinação e mapas genéticos",
    "BIO1.3": "Herança e determinação do sexo e cromossomos sexuais",
    "BIO1.4": "Mutações gênicas e alterações cromossômicas",
    "BIO2.1": "Noções de célula tronco",
    "BIO2.2": "Clonagem",
    "BIO2.3": "Tecnologia do DNA recombinante",
    "BIO2.4": "Nanotecnologia",
    "BIO2.5": "Variabilidade genética e genomas",
    "BIO2.6": "Genoma humano",
    "BIO2.7": "Racismo, eugenia, vacinas e diversidades",
    "BIO2.8": "Biotecnologia e sistemática",
    "BIO3.1": "Teorias evolutivas",
    "BIO3.2": "Evidências da evolução",
    "BIO3.3": "Tempo geológico e paleontológico",
    "BIO3.4": "Formação e evolução das espécies",
    "BIO3.5": "Processo evolutivo da espécie humana",
    "BIO3.6": "Fatores evolutivos",
    "BIO3.7": "Diversidade étnico-sócio-cultural-sexual humana",
    "BIO3.8": "Seleção artificial e seu impacto ambiental e populacional",
    "BIO3.9": "Noções de probabilidade e genética de populações",
    "BIO4.1": "Ecossistemas e seus fatores bióticos e abióticos",
    "BIO4.2": "A comunidade biológica: teia alimentar, sucessão ecológica e comunidade clímax",
    "BIO4.3": "Dinâmica de populações",
    "BIO4.4": "Ciclos biogeoquímicos",
    "BIO4.5": "Biociclos: terrestre, de água doce e marinho",
    "BIO4.6": "Relações entre os seres vivos",
    "BIO4.8": "Conservação da biodiversidade",
    "BIO4.9": "Recuperação de ecossistemas",
    "BIO4.10": "Tecnologias ambientais",
    "BIO4.11": "Problemas ambientais: mudanças climáticas, desmatamento, uso do solo, saneamento básico e poluição",
}

# --------------------------------------------------------------------------
# CIÊNCIAS DA NATUREZA — Física (itens 5 a 8)
# --------------------------------------------------------------------------
FISICA = {
    "FIS5.1": "Fenômenos oscilatórios e ondulatórios: oscilações",
    "FIS5.2": "Movimento harmônico simples",
    "FIS5.3": "Considerações sobre força e energia no movimento harmônico simples",
    "FIS5.4": "Cinemática e dinâmica do movimento oscilatório: pêndulos",
    "FIS6.1": "Carga e corrente elétrica: Lei de Coulomb",
    "FIS6.2": "Condutores e isolantes",
    "FIS6.3": "Campo elétrico",
    "FIS6.4": "Energia potencial elétrica e potencial elétrico",
    "FIS6.5": "Capacitores: associação de capacitores",
    "FIS6.6": "Resistores: associação de resistores",
    "FIS6.7": "Efeito Joule",
    "FIS6.8": "Lei de Ohm",
    "FIS6.9": "Resistência e resistividade",
    "FIS6.10": "Relações entre grandezas elétricas: tensão, corrente, potência e energia",
    "FIS6.11": "Circuitos elétricos simples: tensão elétrica contínua e alternada",
    "FIS6.12": "Geradores e associação de geradores",
    "FIS6.14": "Potência e consumo de energia em dispositivos elétricos",
    "FIS6.15": "Transformadores e indutores",
    "FIS6.17": "Campos magnéticos e campo magnético terrestre",
    "FIS6.18": "Força e indução magnética",
    "FIS6.19": "Indução eletromagnética: Leis de Faraday e Lenz",
    "FIS6.20": "Conversão de outras modalidades de energia em energia elétrica",
    "FIS7.3": "Postulados da Relatividade Restrita",
    "FIS7.4": "Dilatação temporal",
    "FIS7.5": "Quantidade de movimento, energia e massa relativística",
    "FIS7.9": "Quantização da energia: hipótese de Planck",
    "FIS7.10": "Efeito fotoelétrico",
    "FIS7.13": "Modelo atômico de Bohr",
    "FIS7.15": "Natureza ondulatória da matéria e dualidade onda-partícula",
    "FIS7.16": "Princípio da incerteza",
    "FIS8.1": "Teoria do Big Bang: origem e expansão do Universo",
    "FIS8.2": "Planetas e formação planetária",
    "FIS8.3": "Evolução estelar: formação, supernovas e origem dos elementos químicos",
    "FIS8.4": "Objetos compactos: anãs brancas, estrelas de nêutrons e buracos negros",
    "FIS8.5": "Sistema Solar",
}

# --------------------------------------------------------------------------
# CIÊNCIAS DA NATUREZA — Química (itens 9 a 11)
# --------------------------------------------------------------------------
QUIMICA = {
    "QUI9.1": "A Química no cotidiano, na indústria, na saúde, na agricultura e nos alimentos",
    "QUI9.2": "Combustíveis e biocombustíveis: questões energéticas e impactos ambientais",
    "QUI9.3": "Química e meio ambiente: relações de sustentabilidade",
    "QUI9.4": "Fontes alternativas de energia",
    "QUI10.1": "Características da Química Orgânica",
    "QUI10.2": "Estrutura, classificação, propriedades e métodos de obtenção de hidrocarbonetos",
    "QUI10.3": "Estrutura, classificação e propriedades de compostos halogenados, oxigenados, nitrogenados e sulfurados",
    "QUI10.4": "Isomeria",
    "QUI10.5": "Reações orgânicas: substituição, adição, eliminação e oxirredução",
    "QUI10.6": "Macromoléculas naturais e sintéticas: composição e função biológica",
    "QUI10.7": "Impactos sociais e ambientais das substâncias orgânicas",
    "QUI10.8": "Química e vida: a Química na manutenção da vida e os ciclos naturais do carbono, enxofre e nitrogênio",
    "QUI10.9": "Química do petróleo: matéria-prima, aplicações industriais e econômicas e meio ambiente",
    "QUI11.1": "Reações de oxirredução",
    "QUI11.2": "Potenciais padrão de redução",
    "QUI11.3": "Pilhas",
    "QUI11.4": "Eletrólise: definição, Leis de Faraday e equação de Nernst",
    "QUI11.5": "Cálculos envolvendo pilhas e eletroquímica",
    "QUI11.6": "Indústria química: galvanoplastia, metalurgia e mineração",
}

# --------------------------------------------------------------------------
# CIÊNCIAS HUMANAS E SOCIAIS APLICADAS (itens 1 a 23 — lista única)
# História, Geografia, Filosofia e Sociologia partilham esta lista; o campo
# "materias" registra em quais componentes o tópico cabe no espelho do SSA 3.
# --------------------------------------------------------------------------
HUMANAS = {
    "HUM1.1": "Crise do Império, advento da República e novas formas de organização política e social",
    "HUM2.1": "Política, cultura e manifestações culturais no Brasil durante os séculos XX e XXI",
    "HUM3.1": "Questões femininas, movimentos sociais negros e manifestações culturais nas Américas nos séculos XX e XXI",
    "HUM4.1": "Modernização, urbanização, industrialização e revoluções na América Latina no século XX",
    "HUM5.1": "Crises econômicas, bipolarização do mundo, Guerra Fria e os socialismos ao longo do século XX",
    "HUM6.1": "Descolonização, movimentos de libertação nacional na Ásia e África e conflitos no Oriente Médio",
    "HUM7.1": "Nova ordem mundial, reconfiguração pós-URSS, expansão do mundo urbano e impacto das novas tecnologias",
    "HUM8.1": "Populismos, Estado, reformas políticas e regimes políticos na América Latina nos séculos XX e XXI",
    "HUM9.1": "Arte e cultura nos séculos XX e XXI: do eurocentrismo ao multiculturalismo",
    "HUM10.1": "As duas guerras mundiais, conservadorismo, fascismos, ditaduras e processos sociais nos séculos XX e XXI",
    "HUM11.1": "Aspectos econômicos, políticos e sociais dos blocos econômicos e suas especificidades",
    "HUM11.2": "Processo de globalização: aspectos econômicos, populacionais, ambientais, políticos e culturais em múltiplas escalas",
    "HUM11.3": "Avanços tecnológicos e sua influência no modo de vida e na organização espacial dos grupos sociais",
    "HUM12.1": "Diversos usos da terra e do território: processos produtivos, capital, relações de trabalho e impactos no meio",
    "HUM12.2": "Processo de acesso à terra, relações de poder e disputas no contexto da questão agrária brasileira",
    "HUM12.3": "Constituição e dinâmica dos territórios urbanos e rurais: campo, cidade e natureza em diferentes escalas",
    "HUM13.1": "Características e processo histórico da economia global e as particularidades produtivas entre os países",
    "HUM13.2": "A economia global e suas articulações com o local e o regional: aspectos energéticos, ambientais e do trabalho",
    "HUM14.1": "Aspectos socioambientais decorrentes das transformações da natureza pelo trabalho humano no campo",
    "HUM14.2": "Relações de sustentabilidade e os usos tradicionais do território",
    "HUM15.1": "Processo histórico da industrialização e suas revoluções tecnológicas",
    "HUM15.2": "Produção e consumo, desindustrialização e reestruturação das condições de trabalho",
    "HUM16.1": "O papel das inovações tecnológicas e das redes de comunicação e transporte na dinâmica do território",
    "HUM16.2": "Relações sociais e mundo do trabalho: novas tecnologias, impactos populacionais e garantia de direitos",
    "HUM17.1": "O Renascimento e a compreensão sobre o mundo",
    "HUM17.2": "Revolução científica e industrial nos séculos XVIII e XIX",
    "HUM18.1": "O pensamento político do mundo ocidental: liberalismo e neoliberalismo",
    "HUM18.2": "A ressurgência do regime fascista, da nova direita radical e a crise do sistema democrático",
    "HUM19.1": "O conceito de liberdade nas civilizações clássicas",
    "HUM19.2": "Revolução Francesa e a Declaração dos Direitos do Homem e do Cidadão",
    "HUM20.1": "A relação entre biotecnologia e a ética",
    "HUM20.2": "O Antropoceno: o impacto do homem sobre o planeta e o futuro da humanidade",
    "HUM21.1": "Identidade e reconhecimento dos diferentes grupos populacionais",
    "HUM21.2": "A relação entre migrações e processos culturais",
    "HUM22.1": "Relações sociais no mundo capitalista contemporâneo: o sistema neoliberal",
    "HUM22.2": "Transformações sociotecnológicas e os efeitos socioecológicos",
    "HUM23": "As lutas operárias ao longo do tempo: a relação entre história e sociedade",
}

REDACAO = {
    "RED": "Redação dissertativo-argumentativa (competências da produção escrita do SSA 3)",
}

# Catálogo achatado: código -> texto do tópico.
TOPICOS = {}
for _bloco in (PORTUGUES, INGLES, ESPANHOL, MATEMATICA, BIOLOGIA, FISICA,
               QUIMICA, HUMANAS, REDACAO):
    TOPICOS.update(_bloco)

# Quantos tópicos o manual oferece por bloco (denominador das metas de cobertura).
TOTAIS_POR_BLOCO = {
    "Português": len(PORTUGUES),
    "Inglês": len(INGLES),
    "Espanhol": len(ESPANHOL),
    "Matemática": len(MATEMATICA),
    "Biologia": len(BIOLOGIA),
    "Física": len(FISICA),
    "Química": len(QUIMICA),
    "Humanas": len(HUMANAS),
}


def texto(codigo: str) -> str:
    """Texto oficial do tópico. Levanta KeyError se o código não existir —
    de propósito: nenhum Conteúdo planejado pode ficar fora do manual."""
    return TOPICOS[codigo]


def referencia(codigo: str) -> str:
    """Referência legível no manual, ex.: 'Química, item 10.4'."""
    prefixos = [
        ("P", "Língua Portuguesa, item "),
        ("LI", "Língua Inglesa, item "),
        ("LE", "Língua Espanhola, item "),
        ("M", "Matemática, item "),
        ("BIO", "Ciências da Natureza (Biologia), item "),
        ("FIS", "Ciências da Natureza (Física), item "),
        ("QUI", "Ciências da Natureza (Química), item "),
        ("HUM", "Ciências Humanas, item "),
    ]
    for sigla, rotulo in sorted(prefixos, key=lambda x: -len(x[0])):
        if codigo.startswith(sigla) and codigo[len(sigla):len(sigla) + 1].isdigit():
            numero = codigo[len(sigla):].rstrip("abcd")
            return rotulo + numero
    if codigo == "RED":
        return "Competências da Produção Escrita"
    return ""
