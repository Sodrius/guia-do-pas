"""Ângulos de cobrança — o que cada item deve pedir, em uma frase.

O coordenador pediu a "Leve sugestão" mais simples: só a indicação do que
cobrar, sem explicar o motivo por trás. Nada de "conteúdo também usado na V2,
dar um recorte próprio" — o elaborador tem de entender a questão só lendo a
frase.

Como funciona: cada (matéria, conteúdo) tem uma lista de ângulos concretos e
mutuamente distintos. Quando o mesmo conteúdo aparece N vezes no ciclo, cada
ocorrência puxa um ângulo diferente da lista, na ordem — assim dois elaboradores
nunca recebem o mesmo pedido, sem precisar avisar que "repete".

Se um conteúdo não estiver aqui, `angulo_de()` devolve string vazia e a linha
fica sem sugestão: o nome do conteúdo já basta.
"""
from __future__ import annotations

ANGULOS: dict[tuple[str, str], list[str]] = {
    # ---------------------------------------------------------------- Português
    ("Português", "compreensão e interpretação textual"): [
        "Cobrar a tese central do texto.",
        "Cobrar uma inferência que o texto sustenta mas não afirma.",
        "Cobrar o efeito de sentido de uma escolha de palavra no texto.",
    ],
    ("Português", "outros gêneros textuais"): [
        "Cobrar a identificação do gênero pela finalidade e pelo suporte.",
        "Cobrar a adequação da linguagem ao gênero e ao público.",
        "Cobrar o que muda no texto quando ele migra de suporte.",
        "Cobrar a marca formal que distingue esse gênero de um vizinho.",
    ],
    ("Português", "modernismo"): [
        "Cobrar a ruptura formal modernista frente ao verso parnasiano.",
        "Cobrar o projeto de língua brasileira no texto modernista.",
        "Cobrar a crítica social na segunda geração modernista.",
    ],
    ("Português", "produções contemporâneas"): [
        "Cobrar a construção da voz narrativa na literatura contemporânea.",
        "Cobrar o cruzamento entre literatura e mídia digital.",
    ],
    ("Português", "literatura africana e afro-brasileira"): [
        "Cobrar a perspectiva de quem narra na literatura afro-brasileira.",
    ],
    ("Português", "figuras de linguagem e recursos poéticos"): [
        "Cobrar a figura de linguagem que sustenta a imagem central do poema.",
    ],
    ("Português", "oralidade e regionalismo"): [
        "Cobrar a marca de oralidade que constrói o regionalismo no texto.",
    ],
    ("Português", "literatura contemporânea e introspecção narrativa"): [
        "Cobrar como o fluxo de consciência organiza a narrativa.",
    ],
    ("Português", "metapoesia e autorreferência"): [
        "Cobrar o momento em que o poema fala do próprio fazer poético.",
    ],
    ("Português", "concordância nominal e verbal"): [
        "Cobrar a concordância em período com sujeito posposto ou coletivo.",
    ],
    ("Português", "tempos e modos verbais"): [
        "Cobrar o efeito de sentido da troca de tempo verbal no texto.",
    ],

    # ------------------------------------------------------------- Língua estr.
    ("Língua estrangeira", "interpretação de texto em língua inglesa"): [
        "Cobrar a ideia central do texto em inglês.",
        "Cobrar uma inferência a partir de trecho do texto em inglês.",
        "Cobrar o referente de um pronome no texto em inglês.",
        "Cobrar o sentido de uma expressão idiomática em contexto.",
        "Cobrar a intenção do autor no texto em inglês.",
        "Cobrar a relação lógica marcada por um conectivo no texto.",
        "Cobrar o sentido de um phrasal verb em contexto.",
        "Cobrar o que o elemento não verbal acrescenta ao texto.",
        "Cobrar a posição do autor diante de um tema contemporâneo.",
        "Cobrar o uso de determiner (some, any, no) em contexto.",
        "Cobrar o sentido de uma compound word no texto.",
        "Cobrar a informação que o texto NÃO sustenta.",
    ],
    ("Língua estrangeira", "interpretação de texto em língua espanhola"): [
        "Cobrar a ideia central do texto em espanhol.",
        "Cobrar uma inferência a partir de trecho do texto em espanhol.",
        "Cobrar um falso cognato em contexto.",
        "Cobrar o uso de pronome complemento no texto em espanhol.",
        "Cobrar o tempo pretérito adequado ao contexto.",
        "Cobrar a relação de sentido marcada por um conector.",
        "Cobrar variação linguística entre países hispanofalantes.",
        "Cobrar o que a diagramação acrescenta ao sentido do texto.",
        "Cobrar a formação de palavra por prefixo ou sufixo.",
        "Cobrar a posição do autor diante de um tema contemporâneo.",
        "Cobrar a relação sintático-semântica entre duas partes do texto.",
        "Cobrar a informação que o texto NÃO sustenta.",
    ],

    # ------------------------------------------------------------- Matemática
    ("Matemática", "triângulo retângulo e relações trigonométricas"): [
        "Cobrar altura inacessível por tangente.",
        "Cobrar distância horizontal por seno ou cosseno.",
        "Cobrar as relações métricas no triângulo retângulo.",
        "Cobrar o teorema de Pitágoras em situação-problema.",
        "Cobrar ângulo de elevação a partir de medidas dadas.",
        "Cobrar a razão trigonométrica que resolve um trajeto em rampa.",
        "Cobrar área de figura decomposta em triângulos retângulos.",
        "Cobrar o valor de um cateto a partir de dois ângulos notáveis.",
        "Cobrar a projeção de um segmento sobre a hipotenusa.",
        "Cobrar a comparação de dois trajetos por razões trigonométricas.",
    ],
    ("Matemática", "funções trigonométricas"): [
        "Cobrar leitura de amplitude e período em gráfico senoidal.",
        "Cobrar o valor máximo de um fenômeno periódico.",
        "Cobrar o instante em que a função periódica atinge dado valor.",
        "Cobrar a equação da função a partir do gráfico.",
    ],
    ("Matemática", "probabilidade"): [
        "Cobrar probabilidade de evento simples em contexto real.",
        "Cobrar probabilidade da união de dois eventos.",
        "Cobrar probabilidade condicional.",
        "Cobrar probabilidade do evento complementar.",
        "Cobrar probabilidade em sorteios sucessivos sem reposição.",
    ],
    ("Matemática", "razão, proporção e regra de 3"): [
        "Cobrar regra de três composta em situação de consumo.",
        "Cobrar grandezas inversamente proporcionais.",
        "Cobrar divisão em partes proporcionais.",
    ],
    ("Matemática", "porcentagem"): [
        "Cobrar aumento e desconto sucessivos.",
        "Cobrar variação percentual entre dois períodos.",
        "Cobrar o valor original a partir do valor já com desconto.",
    ],
    ("Matemática", "triângulos"): [
        "Cobrar semelhança de triângulos em situação de medida indireta.",
        "Cobrar a condição de existência e a soma dos ângulos internos.",
        "Cobrar área de triângulo em malha ou plano cartesiano.",
    ],
    ("Matemática", "escalas"): [
        "Cobrar conversão de distância real para distância no mapa.",
        "Cobrar a escala a partir de duas medidas conhecidas.",
    ],
    ("Matemática", "estudo da circunferência"): [
        "Cobrar comprimento de arco e área de setor.",
        "Cobrar a equação da circunferência a partir de centro e raio.",
    ],
    ("Matemática", "função afim"): [
        "Cobrar a lei da função a partir de dois pontos de uma tabela.",
        "Cobrar o ponto de equilíbrio entre dois planos de custo.",
    ],
    ("Matemática", "progressão aritmética"): [
        "Cobrar o termo geral em situação de crescimento constante.",
    ],
    ("Matemática", "função exponencial"): [
        "Cobrar crescimento ou decaimento exponencial em contexto.",
    ],
    ("Matemática", "poliedros e planificação de sólidos"): [
        "Cobrar a planificação que corresponde ao sólido dado.",
    ],
    ("Matemática", "medidas de dispersão"): [
        "Cobrar a comparação de dois conjuntos pelo desvio padrão.",
    ],
    ("Matemática", "medidas de tendência central"): [
        "Cobrar média, mediana e moda em conjunto com valor discrepante.",
    ],
    ("Matemática", "estudo da reta"): [
        "Cobrar a equação da reta a partir de dois pontos.",
    ],
    ("Matemática", "estudo do ponto"): [
        "Cobrar distância entre dois pontos no plano cartesiano.",
    ],
    ("Matemática", "polígonos"): [
        "Cobrar a soma dos ângulos internos de um polígono regular.",
    ],
    ("Matemática", "conjuntos e conjuntos numéricos"): [
        "Cobrar operações entre conjuntos em diagrama de Venn.",
    ],
    ("Matemática", "potenciação"): [
        "Cobrar notação científica em grandeza muito grande ou pequena.",
    ],
    ("Matemática", "interpretação de gráficos e tabelas"): [
        "Cobrar a conclusão que o gráfico sustenta e a que ele não sustenta.",
    ],
    ("Matemática", "introdução à geometria plana"): [
        "Cobrar área de figura composta.",
    ],

    # ---------------------------------------------------------------- Química
    ("Química", "eletroquímica"): [
        "Cobrar o cálculo da ddp de uma pilha a partir dos potenciais.",
        "Cobrar a identificação do ânodo e do cátodo e o sentido dos elétrons.",
        "Cobrar massa depositada na eletrólise pelas leis de Faraday.",
        "Cobrar a previsão de espontaneidade de uma reação redox.",
        "Cobrar o produto formado na eletrólise de solução aquosa.",
        "Cobrar a proteção catódica contra corrosão.",
    ],
    ("Química", "propriedades dos compostos orgânicos"): [
        "Cobrar comparação de ponto de ebulição por forças intermoleculares.",
        "Cobrar solubilidade em água a partir da polaridade da cadeia.",
        "Cobrar comparação de acidez entre compostos orgânicos.",
        "Cobrar a relação entre ramificação e ponto de fusão.",
    ],
    ("Química", "reações orgânicas"): [
        "Cobrar o produto de uma reação de substituição.",
        "Cobrar o produto de uma reação de adição a insaturado.",
        "Cobrar a identificação do tipo de reação a partir dos produtos.",
    ],
    ("Química", "isomeria"): [
        "Cobrar isomeria plana de função ou de cadeia.",
        "Cobrar isomeria geométrica cis/trans.",
        "Cobrar isomeria óptica e carbono quiral.",
    ],
    ("Química", "funções orgânicas e nomenclaturas"): [
        "Cobrar a nomenclatura IUPAC de uma cadeia ramificada.",
        "Cobrar a identificação de funções presentes numa molécula real.",
    ],
    ("Química", "química ambiental"): [
        "Cobrar a química por trás de um poluente atmosférico.",
        "Cobrar o tratamento químico de efluente ou de água.",
    ],

    # ---------------------------------------------------------------- Biologia
    ("Biologia", "desequilíbrios ambientais"): [
        "Cobrar o efeito da eutrofização sobre a cadeia alimentar.",
        "Cobrar a consequência ecológica de uma espécie invasora.",
        "Cobrar a bioacumulação de poluente ao longo da cadeia.",
        "Cobrar o impacto do desmatamento sobre o ciclo da água.",
    ],
    ("Biologia", "relações ecológicas"): [
        "Cobrar a distinção entre relações harmônicas e desarmônicas.",
        "Cobrar a identificação da relação a partir de um caso descrito.",
    ],
    ("Biologia", "biotecnologia"): [
        "Cobrar a aplicação de organismo geneticamente modificado.",
        "Cobrar a técnica biotecnológica adequada a um objetivo dado.",
    ],
    ("Biologia", "evidências e processos evolutivos"): [
        "Cobrar seleção natural a partir de um caso de resistência.",
        "Cobrar a distinção entre estruturas homólogas e análogas.",
    ],

    # ------------------------------------------------------------------ Física
    ("Física", "gravitação"): [
        "Cobrar a lei da gravitação universal em órbita de satélite.",
        "Cobrar as leis de Kepler a partir de dados orbitais.",
    ],
    ("Física", "indução eletromagnética"): [
        "Cobrar a lei de Faraday-Lenz no sentido da corrente induzida.",
        "Cobrar a fem induzida por variação de fluxo magnético.",
    ],
    ("Física", "a relatividade"): [
        "Cobrar dilatação do tempo em situação de alta velocidade.",
        "Cobrar contração do comprimento e a equivalência massa-energia.",
    ],

    # -------------------------------------------------------------- Sociologia
    ("Sociologia", "desigualdade, inclusão social e trabalho"): [
        "Cobrar a leitura de indicador de desigualdade de renda.",
        "Cobrar a relação entre escolaridade e acesso ao trabalho formal.",
        "Cobrar o conceito de precarização do trabalho.",
        "Cobrar política pública de inclusão e seu efeito medido.",
        "Cobrar a divisão sexual do trabalho.",
        "Cobrar mobilidade social e reprodução da desigualdade.",
        "Cobrar informalidade e proteção social.",
    ],
    ("Sociologia", "questão indígena e meio ambiente"): [
        "Cobrar o papel dos povos indígenas na conservação territorial.",
        "Cobrar o conflito entre demarcação de terras e avanço econômico.",
        "Cobrar direitos territoriais indígenas na Constituição.",
        "Cobrar saberes tradicionais no manejo ambiental.",
    ],
    ("Sociologia", "antropologia e cultura"): [
        "Cobrar a diferença entre etnocentrismo e relativismo cultural.",
        "Cobrar o conceito de cultura material e imaterial.",
        "Cobrar identidade cultural e processos de hibridismo.",
    ],
    ("Sociologia", "política, poder e estado"): [
        "Cobrar os tipos de dominação legítima em Weber.",
        "Cobrar a distinção entre Estado, governo e nação.",
        "Cobrar formas de participação política e representação.",
    ],
    ("Sociologia", "construção étnico-racial do brasil e o racismo estrutural"): [
        "Cobrar o conceito de racismo estrutural em dado concreto.",
        "Cobrar o mito da democracia racial.",
        "Cobrar ação afirmativa e seu fundamento.",
    ],

    # ---------------------------------------------------------------- História
    ("História", "ditadura militar"): [
        "Cobrar o AI-5 e a supressão de direitos.",
        "Cobrar o milagre econômico e seu custo social.",
        "Cobrar a transição para a redemocratização.",
    ],
    ("História", "era vargas"): [
        "Cobrar a legislação trabalhista e o controle sobre os sindicatos.",
    ],

    # ---------------------------------------------------------------- Geografia
    ("Geografia", "questão ambiental e saneamento básico"): [
        "Cobrar a relação entre saneamento e indicador de saúde.",
        "Cobrar a desigualdade no acesso à água tratada.",
        "Cobrar o destino dos resíduos sólidos urbanos.",
        "Cobrar o impacto do esgoto não tratado sobre a bacia.",
        "Cobrar a leitura de mapa de cobertura de saneamento.",
        "Cobrar a política nacional de resíduos sólidos.",
        "Cobrar enchente urbana e impermeabilização do solo.",
    ],
    ("Geografia", "atualidades"): [
        "Cobrar a leitura geopolítica de um conflito recente.",
        "Cobrar o efeito de uma decisão econômica global no Brasil.",
    ],
    ("Geografia", "agricultura e agropecuária - contexto brasileiro"): [
        "Cobrar a diferença entre agricultura familiar e agronegócio.",
        "Cobrar o avanço da fronteira agrícola e seu impacto.",
    ],
    ("Geografia", "nova ordem mundial e globalização"): [
        "Cobrar a formação de blocos econômicos.",
        "Cobrar a divisão internacional do trabalho.",
    ],
    ("Geografia", "migração"): [
        "Cobrar os fatores de expulsão e atração em fluxo migratório.",
    ],

    # ---------------------------------------------- Conteúdos de ocorrência única
    ("Português", "literaturas afro-brasileira e africana"): [
        "Cobrar a afirmação da identidade negra pela voz narrativa.",
    ],
    ("Português", "análise de obras e textos significativos da literatura brasileira"): [
        "Cobrar a denúncia da desigualdade em Quarto de despejo.",
    ],
    ("Português", "formação sociolinguística do português brasileiro"): [
        "Cobrar uma marca lexical da formação do português brasileiro.",
    ],
    ("Português", "literatura brasileira indígena e contemporânea"): [
        "Cobrar a relação entre ancestralidade e futuro em Ailton Krenak.",
    ],
    ("Português", "análise de obras da literatura brasileira contemporânea"): [
        "Cobrar o vínculo entre terra e identidade em Torto arado.",
    ],
    ("Português", "análise de obras significativas da literatura brasileira"): [
        "Cobrar a linguagem modernista em Vestida de preto.",
    ],
    ("Português", "visões de mundo e contexto de produção nas obras literárias"): [
        "Cobrar oralidade e visão de mundo sertaneja em Guimarães Rosa.",
    ],
    ("Português", "efeitos de sentido dos recursos linguísticos e multissemióticos"): [
        "Cobrar a relação entre linguagem verbal e elemento visual.",
    ],
    ("Português", "marcas do discurso reportado, paráfrases e citações"): [
        "Cobrar a transformação do discurso direto em indireto.",
    ],
    ("Artes Visuais", "arte e cultura nos séculos xx e xxi"): [
        "Cobrar a ruptura com convenções acadêmicas na arte moderna.",
    ],
    ("Geografia", "economia global e suas articulações com o local e o regional"): [
        "Cobrar o impacto local de uma cadeia produtiva global.",
    ],
    ("Geografia", "geologia, relevo e solos"): [
        "Cobrar a ação conjunta de tectonismo e erosão no relevo.",
    ],
    ("Geografia", "dinâmica dos territórios urbanos e rurais"): [
        "Cobrar a expansão urbana sobre áreas rurais periféricas.",
    ],
    ("Geografia", "bipolarização do mundo, guerra fria e os socialismos"): [
        "Cobrar a formação dos blocos e um conflito indireto da Guerra Fria.",
    ],
    ("História", "imperialismo e neocolonialismo no século xix"): [
        "Cobrar a partilha da África e o discurso civilizatório.",
    ],
    ("História", "crise do império e advento da república"): [
        "Cobrar o papel do Exército na crise final do Império.",
    ],
    ("História", "conservadorismo e fascismos nos séculos xx e xxi"): [
        "Cobrar ultranacionalismo e autoritarismo nos fascismos.",
    ],
    ("Sociologia", "a liberdade, direitos humanos e o pensamento filosófico"): [
        "Cobrar a tensão entre liberdade individual e direitos coletivos.",
    ],
    ("Filosofia", "ética no mundo contemporâneo"): [
        "Cobrar um dilema entre ética deontológica e consequencialista.",
    ],
    ("Biologia", "padrões não mendelianos: interação gênica e alelos múltiplos"): [
        "Cobrar alelos múltiplos no sistema sanguíneo ABO.",
    ],
    ("Biologia", "mutações gênicas e alterações cromossômicas"): [
        "Cobrar a distinção entre mutação gênica e alteração cromossômica.",
    ],
    ("Biologia", "poríferos e cnidários"): [
        "Cobrar a diferença de organização corporal entre poríferos e cnidários.",
    ],
    ("Biologia", "vírus e viroses"): [
        "Cobrar a relação entre ciclo viral e prevenção por vacina.",
    ],
    ("Biologia", "material genético"): [
        "Cobrar a relação entre replicação, transcrição e síntese proteica.",
    ],
    ("Biologia", "ciclos biogeoquímicos"): [
        "Cobrar a relação entre ciclo do carbono e mudanças climáticas.",
    ],
    ("Física", "força e indução magnética"): [
        "Cobrar a força magnética sobre um fio percorrido por corrente.",
    ],
    ("Física", "movimento harmônico simples"): [
        "Cobrar a relação entre período, massa e constante da mola.",
    ],
    ("Física", "lei de coulomb e campo elétrico"): [
        "Cobrar o campo elétrico resultante de duas cargas puntiformes.",
    ],
    ("Física", "máquinas térmicas"): [
        "Cobrar o rendimento de uma máquina térmica entre duas fontes.",
    ],
    ("Física", "natureza ondulatória da matéria e dualidade onda-partícula"): [
        "Cobrar a dualidade pela relação de de Broglie.",
    ],
    ("Física", "fenômenos oscilatórios e ondulatórios"): [
        "Cobrar a relação entre frequência, comprimento de onda e velocidade.",
    ],
    ("Física", "energia potencial elétrica e potencial elétrico"): [
        "Cobrar a variação da energia potencial entre dois pontos.",
    ],
    ("Física", "grandezas elétricas: tensão, corrente, potência e energia"): [
        "Cobrar consumo de energia elétrica em quilowatt-hora.",
    ],
    ("Física", "leis de newton e suas aplicações"): [
        "Cobrar o diagrama de forças com atrito em superfície horizontal.",
    ],
    ("Física", "capacitores: associação de capacitores"): [
        "Cobrar a capacitância equivalente em associação mista.",
    ],
}

# Os ângulos são aplicados antes da tradução do rótulo interno para o tópico do
# manual. Estes aliases mantêm o mesmo recorte curto para os rótulos do raio-x.
ANGULOS.update({
    ("Português", "literatura africana e afrobrasileira"): [
        "Cobrar a afirmação da identidade negra pela voz narrativa."
    ],
    ("Artes Visuais", "arte modernista"): [
        "Cobrar a ruptura com convenções acadêmicas na arte moderna."
    ],
    ("Geografia", "economia brasileira"): [
        "Cobrar o impacto local de uma cadeia produtiva global."
    ],
    ("Biologia", "extensões à análise mendeliana"): [
        "Cobrar alelos múltiplos no sistema sanguíneo ABO."
    ],
    ("Física", "força magnética"): [
        "Cobrar a força magnética sobre um fio percorrido por corrente."
    ],
    ("Física", "força elétrica e campo elétrico"): [
        "Cobrar o campo elétrico resultante de duas cargas puntiformes."
    ],
    ("Biologia", "mutações gênicas e cromossômicas"): [
        "Cobrar a distinção entre mutação gênica e alteração cromossômica."
    ],
    ("Física", "comprimento de onda de louis de broglie"): [
        "Cobrar a dualidade pela relação de de Broglie."
    ],
    ("Português", "literatura de testemunho e denúncia social"): [
        "Cobrar a denúncia da desigualdade em Quarto de despejo."
    ],
    ("Português", "variação linguística"): [
        "Cobrar uma marca lexical da formação do português brasileiro."
    ],
    ("Português", "ensaio contemporâneo e pensamento indígena"): [
        "Cobrar a relação entre ancestralidade e futuro em Ailton Krenak."
    ],
    ("Português", "literatura contemporânea e regionalismo nordestino"): [
        "Cobrar o vínculo entre terra e identidade em Torto arado."
    ],
    ("Português", "crônica urbana e registro coloquial"): [
        "Cobrar a linguagem modernista em Vestida de preto."
    ],
    ("Português", "narrador e ponto de vista"): [
        "Cobrar oralidade e visão de mundo sertaneja em Guimarães Rosa."
    ],
    ("Português", "interpretação de imagens, charges e tirinhas"): [
        "Cobrar a relação entre linguagem verbal e elemento visual."
    ],
    ("Português", "vozes do discurso"): [
        "Cobrar a transformação do discurso direto em indireto."
    ],
    ("Sociologia", "direitos humanos"): [
        "Cobrar a tensão entre liberdade individual e direitos coletivos."
    ],
    ("Geografia", "urbanização"): [
        "Cobrar a expansão urbana sobre áreas rurais periféricas."
    ],
    ("Geografia", "guerra fria"): [
        "Cobrar a formação dos blocos e um conflito indireto da Guerra Fria."
    ],
    ("História", "primeira república"): [
        "Cobrar o papel do Exército na crise final do Império."
    ],
    ("História", "surgimento dos nazi-fascismos"): [
        "Cobrar ultranacionalismo e autoritarismo nos fascismos."
    ],
    ("Filosofia", "ética e moral"): [
        "Cobrar um dilema entre ética deontológica e consequencialista."
    ],
    ("Física", "fenômenos ondulatórios"): [
        "Cobrar a relação entre frequência, comprimento de onda e velocidade."
    ],
    ("Física", "trabalho e potencial"): [
        "Cobrar a variação da energia potencial entre dois pontos."
    ],
    ("Física", "corrente, resistência e potência"): [
        "Cobrar consumo de energia elétrica em quilowatt-hora."
    ],
    ("Física", "capacitores e associação de capacitores"): [
        "Cobrar a capacitância equivalente em associação mista."
    ],
})

# Rótulos finais do Manual do Candidato. Estas listas cobrem todos os conteúdos
# que se repetem no planejamento atual; cada ocorrência recebe um recorte
# diferente, curto e diretamente utilizável pelo elaborador.
ANGULOS.update({
    ("Biologia", "problemas ambientais: mudanças climáticas, desmatamento e poluição"): [
        "Cobrar eutrofização e redução do oxigênio dissolvido.",
        "Cobrar bioacumulação ao longo de uma cadeia alimentar.",
        "Cobrar desmatamento e alteração do ciclo da água.",
        "Cobrar mudanças climáticas e deslocamento de espécies.",
    ],
    ("Biologia", "biotecnologia e sistemática"): [
        "Cobrar cladograma pela ancestralidade compartilhada.",
        "Cobrar marcador molecular na classificação de organismos.",
        "Cobrar DNA recombinante em diagnóstico ou terapia.",
    ],
    ("Biologia", "ciclos biogeoquímicos"): [
        "Cobrar ciclo do carbono e intensificação do efeito estufa.",
        "Cobrar ciclo do nitrogênio e ação bacteriana.",
    ],
    ("Biologia", "evidências da evolução e fatores evolutivos"): [
        "Cobrar seleção natural em um caso de resistência.",
        "Cobrar homologia como evidência de ancestralidade comum.",
    ],
    ("Biologia", "noções de probabilidade e genética de populações"): [
        "Cobrar frequências alélicas pelo equilíbrio de Hardy-Weinberg.",
        "Cobrar efeito fundador em uma população isolada.",
    ],
    ("Biologia", "relações entre os seres vivos"): [
        "Cobrar relação ecológica a partir de uma situação concreta.",
        "Cobrar competição interespecífica e sobreposição de nichos.",
    ],
    ("Física", "capacitores: associação de capacitores"): [
        "Cobrar capacitância equivalente em associação em série.",
        "Cobrar energia armazenada em associação paralela.",
    ],
    ("Física", "energia potencial elétrica e potencial elétrico"): [
        "Cobrar trabalho elétrico entre pontos de potenciais diferentes.",
        "Cobrar potencial resultante produzido por cargas puntiformes.",
    ],
    ("Física", "força e indução magnética"): [
        "Cobrar força magnética sobre carga em movimento.",
        "Cobrar força sobre fio percorrido por corrente.",
    ],
    ("Física", "indução magnética: leis de faraday e lenz"): [
        "Cobrar sentido da corrente induzida pela Lei de Lenz.",
        "Cobrar fem induzida pela variação do fluxo magnético.",
    ],
    ("Física", "movimento harmônico simples"): [
        "Cobrar período de um sistema massa-mola.",
        "Cobrar transformação entre energia cinética e potencial no MHS.",
    ],
    ("Física", "relatividade restrita: postulados e dilatação temporal"): [
        "Cobrar dilatação temporal em viagem relativística.",
        "Cobrar simultaneidade a partir dos postulados de Einstein.",
    ],
    ("Geografia", "aspectos socioambientais e relações de sustentabilidade"): [
        "Cobrar saneamento e indicadores de saúde pública.",
        "Cobrar impermeabilização do solo e enchentes urbanas.",
        "Cobrar desertificação e uso inadequado do solo.",
        "Cobrar gestão de resíduos e responsabilidade compartilhada.",
        "Cobrar segurança hídrica diante de eventos extremos.",
        "Cobrar justiça ambiental na distribuição de riscos.",
        "Cobrar transição energética e impactos territoriais.",
    ],
    ("Geografia", "a relação entre migrações e processos culturais"): [
        "Cobrar fatores de expulsão e atração migratória.",
        "Cobrar redes migratórias e transformação cultural do destino.",
    ],
    ("Geografia", "atividades econômicas no campo e suas relações com a cidade"): [
        "Cobrar agricultura familiar e abastecimento urbano.",
        "Cobrar agronegócio e integração às cadeias globais.",
    ],
    ("Geografia", "dinâmica dos territórios urbanos e rurais"): [
        "Cobrar expansão urbana sobre áreas rurais periféricas.",
        "Cobrar cidades médias e reorganização da rede urbana.",
    ],
    ("Geografia", "economia global e suas articulações com o local e o regional"): [
        "Cobrar impacto local de uma cadeia produtiva global.",
        "Cobrar especialização regional e vulnerabilidade externa.",
    ],
    ("Geografia", "nova ordem mundial e processo de globalização"): [
        "Cobrar multipolaridade e disputa por influência.",
        "Cobrar redes técnicas e circulação desigual de fluxos.",
    ],
    ("História", "ditaduras e processos sociais nos séculos xx e xxi"): [
        "Cobrar repressão política e suspensão de direitos.",
        "Cobrar resistência cultural durante uma ditadura.",
        "Cobrar memória, verdade e justiça na redemocratização.",
    ],
    ("História", "conservadorismo e fascismos nos séculos xx e xxi"): [
        "Cobrar ultranacionalismo e construção do inimigo interno.",
        "Cobrar propaganda de massas em regimes fascistas.",
    ],
    ("Língua estrangeira", "leitura, compreensão e interpretação de textos em língua inglesa"): [
        "Cobrar a tese central do texto em inglês.",
        "Cobrar uma inferência apoiada pelo texto em inglês.",
        "Cobrar o referente de um pronome no texto.",
        "Cobrar uma expressão idiomática em contexto.",
        "Cobrar a intenção comunicativa do autor.",
        "Cobrar a relação lógica marcada por um conectivo.",
        "Cobrar um phrasal verb em contexto.",
        "Cobrar a contribuição do elemento não verbal.",
        "Cobrar a posição do autor diante do tema.",
        "Cobrar um determiner em contexto.",
        "Cobrar a formação de uma compound word.",
        "Cobrar a informação que o texto não sustenta.",
    ],
    ("Língua estrangeira", "produção e circulação de discursos em língua espanhola"): [
        "Cobrar a tese central do texto em espanhol.",
        "Cobrar uma inferência apoiada pelo texto em espanhol.",
        "Cobrar um falso cognato em contexto.",
        "Cobrar pronome complemento em contexto.",
        "Cobrar o emprego de um tempo pretérito.",
        "Cobrar a relação marcada por um conector.",
        "Cobrar variação entre comunidades hispanofalantes.",
        "Cobrar a contribuição da diagramação ao sentido.",
        "Cobrar formação de palavra por afixação.",
        "Cobrar a posição do autor diante do tema.",
        "Cobrar a relação sintático-semântica entre trechos.",
        "Cobrar a informação que o texto não sustenta.",
    ],
    ("Matemática", "relações métricas e trigonométricas no triângulo retângulo"): [
        "Cobrar altura inacessível por tangente.",
        "Cobrar distância horizontal por seno ou cosseno.",
        "Cobrar projeções sobre a hipotenusa.",
        "Cobrar Pitágoras em uma situação-problema.",
        "Cobrar ângulo de elevação a partir de medidas.",
        "Cobrar razão trigonométrica em uma rampa.",
        "Cobrar área por decomposição em triângulos retângulos.",
        "Cobrar cateto usando ângulos notáveis.",
        "Cobrar altura relativa à hipotenusa.",
        "Cobrar dois trajetos por razões trigonométricas.",
    ],
    ("Matemática", "probabilidade da união, da intersecção e condicional"): [
        "Cobrar união de eventos não mutuamente exclusivos.",
        "Cobrar intersecção em duas etapas sucessivas.",
        "Cobrar probabilidade condicional em tabela.",
        "Cobrar evento complementar.",
        "Cobrar independência entre eventos.",
        "Cobrar sorteio sem reposição.",
    ],
    ("Matemática", "funções seno, cosseno e tangente"): [
        "Cobrar amplitude e período em gráfico senoidal.",
        "Cobrar valor máximo de um fenômeno periódico.",
        "Cobrar o instante em que a função atinge dado valor.",
        "Cobrar a lei da função a partir do gráfico.",
        "Cobrar deslocamento de fase em uma função trigonométrica.",
    ],
    ("Matemática", "análise de gráficos e diagramas: histograma e box plot"): [
        "Cobrar mediana e quartis em box plot.",
        "Cobrar amplitude interquartil e dispersão.",
        "Cobrar frequência de classe em histograma.",
        "Cobrar comparação de distribuições por dois diagramas.",
    ],
    ("Matemática", "porcentagem: aumentos e descontos percentuais sucessivos"): [
        "Cobrar aumento e desconto sucessivos.",
        "Cobrar variação percentual entre dois períodos.",
        "Cobrar valor original após desconto.",
        "Cobrar taxa acumulada sem somar percentuais.",
    ],
    ("Matemática", "triângulos: congruência e semelhança de triângulos"): [
        "Cobrar semelhança em medida indireta.",
        "Cobrar um caso de congruência.",
        "Cobrar razão entre áreas de triângulos semelhantes.",
        "Cobrar proporcionalidade produzida por paralelas.",
    ],
    ("Matemática", "geometria analítica: equação da reta"): [
        "Cobrar equação da reta por dois pontos.",
        "Cobrar condição de paralelismo entre retas.",
        "Cobrar interseção de duas retas no plano.",
    ],
    ("Matemática", "geometria analítica: representações algébricas e gráficas"): [
        "Cobrar distância entre dois pontos.",
        "Cobrar ponto médio de um segmento.",
        "Cobrar correspondência entre expressão e gráfico.",
    ],
    ("Matemática", "razão e proporção"): [
        "Cobrar regra de três composta.",
        "Cobrar grandezas inversamente proporcionais.",
        "Cobrar divisão em partes proporcionais.",
    ],
    ("Matemática", "geometria analítica: equação da circunferência"): [
        "Cobrar centro e raio pela equação reduzida.",
        "Cobrar posição relativa entre ponto e circunferência.",
    ],
    ("Matemática", "razão e proporção: escala"): [
        "Cobrar distância real a partir da escala.",
        "Cobrar mudança de área quando a escala varia.",
        "Cobrar a escala numérica de um mapa ou modelo.",
    ],
    ("Matemática", "lei dos senos e lei dos cossenos em problemas de triangulação"): [
        "Exigir a escolha entre a lei dos senos e a lei dos cossenos.",
        "Cobrar uma medida indireta em problema de triangulação.",
    ],
    ("Português", "textos que transitam em mais de um campo de atuação"): [
        "Cobrar mudança de finalidade entre dois suportes.",
        "Cobrar adequação da linguagem ao público.",
        "Cobrar hibridização entre gêneros textuais.",
        "Cobrar circulação do discurso entre campos sociais.",
    ],
    ("Português", "estéticas pré-modernistas, modernistas e pós-modernistas"): [
        "Cobrar ruptura modernista com convenções anteriores.",
        "Cobrar tensão social em uma estética pré-modernista.",
        "Cobrar fragmentação e intertextualidade pós-modernas.",
    ],
    ("Português", "leitura e análise linguística/semiótica de textos"): [
        "Cobrar a tese construída por recursos verbais.",
        "Cobrar inferência produzida pela relação texto-imagem.",
        "Cobrar efeito de sentido de uma escolha lexical.",
    ],
    ("Português", "literatura contemporânea impressa e digital"): [
        "Cobrar voz narrativa na literatura contemporânea.",
        "Cobrar hipertextualidade em produção literária digital.",
        "Cobrar fragmentação como procedimento estético.",
    ],
    ("Português", "literaturas afro-brasileira e africana"): [
        "Cobrar identidade negra pela voz narrativa.",
        "Cobrar memória e ancestralidade na construção do texto.",
    ],
    ("Química", "eletroquímica: pilhas e eletrólise"): [
        "Cobrar cálculo da diferença de potencial de uma pilha.",
        "Cobrar ânodo, cátodo e sentido dos elétrons.",
        "Cobrar massa depositada pelas leis de Faraday.",
        "Cobrar espontaneidade de uma reação redox.",
        "Cobrar produto de uma eletrólise aquosa.",
        "Cobrar proteção catódica contra corrosão.",
    ],
    ("Química", "propriedades dos compostos orgânicos"): [
        "Cobrar ponto de ebulição por forças intermoleculares.",
        "Cobrar solubilidade pela polaridade da molécula.",
        "Cobrar acidez comparativa entre compostos orgânicos.",
        "Cobrar ramificação e alteração do ponto de ebulição.",
    ],
    ("Química", "isomeria"): [
        "Cobrar isomeria plana de função.",
        "Cobrar isomeria geométrica cis-trans.",
        "Cobrar atividade óptica e carbono quiral.",
    ],
    ("Química", "reações orgânicas: substituição, adição, eliminação e oxirredução"): [
        "Cobrar produto de uma reação de substituição.",
        "Cobrar produto de uma adição a alceno.",
        "Cobrar identificação da reação pelos produtos.",
    ],
    ("Química", "estrutura e classificação dos compostos orgânicos"): [
        "Cobrar classificação de cadeia carbônica.",
        "Cobrar função orgânica presente em molécula de uso cotidiano.",
    ],
    ("Química", "química e meio ambiente: relações de sustentabilidade"): [
        "Cobrar transformação química associada a poluente atmosférico.",
        "Cobrar etapa química do tratamento de água ou efluente.",
    ],
    ("Sociologia", "relações sociais e mundo do trabalho no sistema neoliberal"): [
        "Cobrar precarização e flexibilização do trabalho.",
        "Cobrar trabalho por plataformas digitais.",
        "Cobrar informalidade e proteção social.",
        "Cobrar terceirização e fragmentação dos vínculos.",
        "Cobrar empreendedorismo como discurso social.",
        "Cobrar divisão sexual do trabalho.",
        "Cobrar automação e transformação das ocupações.",
    ],
    ("Sociologia", "identidade e reconhecimento dos grupos populacionais"): [
        "Cobrar identidade como construção social.",
        "Cobrar reconhecimento e luta por direitos.",
        "Cobrar pertencimento e fronteiras simbólicas.",
        "Cobrar estigma e representação de grupos sociais.",
    ],
    ("Sociologia", "movimentos sociais negros e questões femininas nas américas"): [
        "Cobrar racismo estrutural e ação coletiva.",
        "Cobrar feminismo negro e interseccionalidade.",
        "Cobrar ação afirmativa como conquista de movimento social.",
    ],
    ("Sociologia", "o pensamento político do mundo ocidental"): [
        "Cobrar liberalismo e neoliberalismo em uma política contemporânea.",
        "Cobrar a nova direita radical e a crise do sistema democrático.",
        "Cobrar a ressurgência de práticas fascistas no debate público.",
    ],
    ("Sociologia", "política, cultura e manifestações culturais no brasil"): [
        "Cobrar cultura popular como campo de disputa política.",
        "Cobrar patrimônio imaterial e identidade coletiva.",
        "Cobrar indústria cultural e ressignificação de tradições.",
    ],
})


def _chave(materia: str, conteudo: str) -> tuple[str, str]:
    return (materia.strip(), conteudo.strip().lower())


def angulo_de(materia: str, conteudo: str, ocorrencia: int) -> str:
    """Ângulo da `ocorrencia`-ésima aparição (base 0) daquele conteúdo.

    Sem ângulo cadastrado devolve "" — a linha fica sem sugestão, porque o nome
    do conteúdo já diz o suficiente e o coordenador quer a coluna enxuta.
    """
    lista = ANGULOS.get(_chave(materia, conteudo))
    if not lista:
        return ""
    return lista[ocorrencia % len(lista)]


def cobertura(pares_contados: dict[tuple[str, str], int]) -> list[str]:
    """Avisa onde há menos ângulos cadastrados que ocorrências — nesses casos a
    lista dá a volta e dois itens recebem o mesmo pedido."""
    faltas = []
    for (materia, conteudo), n in pares_contados.items():
        lista = ANGULOS.get(_chave(materia, conteudo))
        if lista and n > len(lista):
            faltas.append(f"{materia} / {conteudo}: {n} itens para {len(lista)} ângulos")
    return sorted(faltas)
