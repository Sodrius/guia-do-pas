#!/usr/bin/env python3
"""Monta a tabela final de conteúdo dos 204 itens do SSA3 (V1=2025, V2=2026).

Junta:
  - classificacao_raiox_ssa3.csv (somente Matéria por posição do espelho, Etapa B)
  - plano_editorial_ssa3.py (Conteúdo distribuído editorialmente, sem herdar o
    tema da questão oficial usada como espelho)
  - metadados_itens.csv de cada ano (Print do espelho, Etapa A)
  - recursos_palavras_ssa3.csv (Imagem?/2 ou + textos/palavras, Etapa C)
  - as decisões manuais deste ciclo (Etapa E/F/G, ver docs/PLANO_ESQUELETO_SSA3.md):
    14 slots de Obra (7 por prova), rebalanceamento conservador orientado pelo
    raio-x e pela matriz, diferenciador de Leve sugestão nos itens com risco
    real de colisão e recortes pernambucanos que operam no raciocínio.

Não inventa: Habilidades BNCC (nenhuma fonte local confiável — ver aviso) e
Nível (precisa da calibração qualitativa por item, fora do escopo deste
script) ficam em branco, marcados para uma rodada dedicada.

Saída: simulados/simulado_03_ssa3/planejamento/conteudo_planejado_ssa3.csv
(204 linhas, pronta para o arquivo 04_preencher_conteudo_ssa3.gs) mais um
relatório das metas da Etapa E.
"""
from __future__ import annotations

import csv
import collections
import sys
from pathlib import Path

import angulos_ssa3
import catalogo_manual_ssa3
import plano_editorial_ssa3

ROOT = Path(__file__).resolve().parents[3]
SSA3_DIR = ROOT / "corpus/processed/ssa_upe/ssa3"

# Distribuição já registrada na planilha em 2026-08-01. Os índices seguem a
# ordem das 204 linhas de `conteudo_planejado_ssa3.csv` e permitem reduzir as
# sugestões depois que os elaboradores foram definidos.
CRIADOR_FAIXAS = (
    (0, 52, "Luiz Pedro"),
    (52, 101, "Arthur Dioclecio"),
    (101, 102, "Luiz Pedro"),
    (102, 125, "Caio Macabu"),
    (125, 131, "Luiz Pedro"),
    (131, 153, "Caio Macabu"),
    (153, 163, "Arthur Dioclecio"),
    (163, 173, "Caio Macabu"),
    (173, 183, "Luiz Pedro"),
    (183, 191, "Arthur Dioclecio"),
    (191, 204, "Caio Macabu"),
)


def criador_planejado(indice: int) -> str:
    for inicio, fim, nome in CRIADOR_FAIXAS:
        if inicio <= indice < fim:
            return nome
    return ""

# ano -> matéria por número global. O conteúdo do espelho é deliberadamente
# descartado: ele não participa da distribuição editorial.
def carregar_raiox() -> dict[tuple[str, int], str]:
    path = SSA3_DIR / "classificacao_raiox_ssa3.csv"
    out = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            out[(row["ano"], int(row["numero_global"]))] = row["materia"]
    return out


# Quatro exceções editoriais explícitas no par inteiro: aliviam a assimetria
# Sociologia/História sem descaracterizar a matéria-base dos espelhos. Todas as
# demais 198 posições objetivas continuam com a matéria do espelho.
MATERIA_EDITORIAL_POR_ID = {
    "SSA3V1-Q40": "História",
    "SSA3V1-Q41": "História",
    "SSA3V2-Q36": "História",
    "SSA3V2-Q37": "História",
}


def carregar_prints() -> dict[tuple[str, int], str]:
    out = {}
    for ano in ("2025", "2026"):
        path = SSA3_DIR / f"processo_{ano}/metadados_itens.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                out[(ano, int(row["numero_global"]))] = row["arquivo_imagem"]
    return out


def carregar_recursos() -> dict[tuple[str, str, str], dict]:
    """Chave: (ano, dia, rotulo).

    O `dia` é obrigatório na chave: os rótulos do dia 2 vão de '1' a '50' e
    colidem com os do dia 1 ('1' a '45'). Sem o dia, 78 das 202 linhas se
    sobrescrevem e todo item do dia 1 herda as palavras/imagem do item de
    mesmo rótulo do dia 2. Também não dá para usar `numero_global`: Inglês e
    Espanhol dividem os números 18–23.
    """
    path = SSA3_DIR / "recursos_palavras_ssa3.csv"
    out = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            chave = (row["ano"], row["dia"], row["rotulo"])
            if chave in out:
                raise ValueError(f"recursos_palavras_ssa3.csv: chave duplicada {chave}")
            out[chave] = row
    return out


# ---------------------------------------------------------------------------
# Etapa G — Obra: 10 obras do manual 2027, 14 slots (7 por prova), 4 repetidas
# (Andrade, Rosa, Lispector, Pedrosa), cada repetição com tema/recorte
# diferente. Posições V2 reaproveitam as mesmas 7 do espelho real 2026 (Q3,
# 7, 8, 9, 10, 15, 17 — já confirmadas usando as 10 obras em
# ESTUDO_GERAL_SSA3_2017_2026.md, seção 9). Posições V1 são 7 posições
# Português (não Sociologia) do bloco 1-17 de 2025, distintas das de V2.
# ---------------------------------------------------------------------------
OBRA_SLOTS = {
    ("2025", 2): ("Djaimilia Pereira de Almeida — A visão das plantas",
                  "Compreensão e interpretação textual", None),
    ("2025", 4): ("Conceição Evaristo — Ponciá Vicêncio",
                  "Literatura africana e afro-brasileira", None),
    ("2025", 6): ("Fernando Pessoa — Mensagem",
                  "Figuras de linguagem e recursos poéticos", None),
    ("2025", 9): ("Mário de Andrade — Vestida de preto e outros contos",
                  "Modernismo", "1ª de 2: aqui pelo viés do Modernismo (linguagem coloquial "
                  "brasileira); a repetição em V2/Q9 cobra o conto urbano — não repetir o ângulo."),
    ("2025", 11): ("Guimarães Rosa — Recado do morro",
                   "Oralidade e regionalismo", "1ª de 2: aqui pela oralidade/regionalismo; a "
                   "repetição em V2/Q10 cobra narrador e ponto de vista — não repetir o ângulo."),
    ("2025", 14): ("Clarice Lispector — A paixão segundo G.H.",
                   "Literatura contemporânea e introspecção narrativa", "1ª de 2: aqui pela "
                   "introspecção/consciência; a repetição em V2/Q15 cobra estrutura fragmentária "
                   "da narrativa — não repetir o ângulo."),
    ("2025", 16): ("Cida Pedrosa — Solo para vilarejo",
                   "Metapoesia e autorreferência", "1ª de 2: aqui pela metapoesia; a repetição em "
                   "V2/Q17 cobra oralidade, ritmo e matrizes populares — não repetir o ângulo. "
                   "Atenção: a autora é Cida Pedrosa (o manual da UPE grafa errado como 'Predrosa')."),
    ("2026", 3): ("Carolina Maria de Jesus — Quarto de despejo",
                  "Literatura de testemunho e denúncia social", None),
    ("2026", 7): ("Ailton Krenak — Futuro ancestral",
                  "Ensaio contemporâneo e pensamento indígena", None),
    ("2026", 8): ("Itamar Vieira Júnior — Torto arado",
                  "Literatura contemporânea e regionalismo nordestino", None),
    ("2026", 9): ("Mário de Andrade — Vestida de preto e outros contos",
                  "Conto urbano e registro coloquial", "2ª de 2: aqui pelo conto urbano; a "
                  "1ª ocorrência é V1/Q9 (Modernismo/linguagem coloquial) — recorte diferente."),
    ("2026", 10): ("Guimarães Rosa — Recado do morro",
                   "Narrador e ponto de vista", "2ª de 2: aqui por narrador/ponto de vista; a 1ª "
                   "ocorrência é V1/Q11 (oralidade/regionalismo) — recorte diferente."),
    ("2026", 15): ("Clarice Lispector — A paixão segundo G.H.",
                   "Estrutura fragmentária da narrativa", "2ª de 2: aqui pela estrutura "
                   "fragmentária; a 1ª ocorrência é V1/Q14 (introspecção/consciência) — recorte "
                   "diferente."),
    ("2026", 17): ("Cida Pedrosa — Solo para vilarejo",
                   "Oralidade, ritmo e matrizes populares", "2ª de 2: aqui pela oralidade e pelo "
                   "ritmo; a 1ª ocorrência é V1/Q16 (metapoesia) — recorte diferente. Atenção: a "
                   "autora é Cida Pedrosa (o manual da UPE grafa errado como 'Predrosa')."),
}

# Ajustes longitudinais deliberados para o par de provas. A chave por ID evita
# que uma nova extração do raio-x apague a especificidade das línguas, a pequena
# ampliação temática. A matéria segue o espelho, salvo as quatro exceções
# explícitas de História registradas em MATERIA_EDITORIAL_POR_ID.
CONTEUDO_LONGITUDINAL_POR_ID = {
    # Língua Portuguesa: explicitar o objeto linguístico/discursivo dentro da
    # distribuição editorial definida para o par de provas.
    "SSA3V1-Q01": "Estratégias argumentativas e posicionamento autoral em entrevista",
    "SSA3V1-Q02": "Análise de obra significativa da literatura portuguesa contemporânea",
    "SSA3V1-Q03": "Gêneros jornalísticos digitais: hipertextualidade e circulação",
    "SSA3V1-Q12": "Modalização de obrigação em textos normativos: verbos e advérbios",
    "SSA3V2-Q02": "Campo da vida pessoal: perfil profissional digital e seleção lexical",
    "SSA3V2-Q04": "Campo da vida pública: argumentação em carta aberta",
    "SSA3V2-Q06": "Campo jornalístico-midiático: reconfiguração de gêneros entre impresso e rede social",
    "SSA3V2-Q12": "Modo imperativo e estratégias de impessoalização em textos da vida pública",
    "SSA3V2-Q14": "Checagem de fatos no jornalismo: transparência, objetividade e metodologia",
    "SSA3V2-Q16": "Discurso reportado e verbos de elocução em resenha",

    # Onze intervenções conservadoras: preservam 191 dos 202 itens objetivos,
    # aliviam concentrações e corrigem o desequilíbrio História/Sociologia.
    "SSA3V1-Q13": "A liberdade, direitos humanos e o pensamento filosófico",
    "SSA3V1-Q31": "Avanços tecnológicos e sua influência na organização espacial dos grupos sociais",
    "SSA3V1-Q40": "Ditaduras e processos sociais nos séculos XX e XXI",
    "SSA3V1-Q41": "Populismos, Estado e reformas políticas na América Latina",
    "SSA3V1-Q52": "Triângulos: congruência e semelhança de triângulos",
    "SSA3V1-Q53": "Lei dos senos e lei dos cossenos em problemas de triangulação",
    "SSA3V2-Q36": "Conservadorismo e fascismos nos séculos XX e XXI",
    "SSA3V2-Q37": "As duas guerras mundiais e os conflitos do século XX",
    "SSA3V2-Q54": "Razão e proporção: Escala",
    "SSA3V2-Q88": "Efeito fotoelétrico e quantização da energia",

    # Uma questão gramatical contextualizada por idioma e por prova; as demais
    # posições mantêm operações de leitura, inferência, léxico e multimodalidade.
    "SSA3V1-Q18I": "Compreensão de informações explícitas em texto argumentativo",
    "SSA3V1-Q19I": "Síntese e paráfrase de ideias em texto argumentativo",
    "SSA3V1-Q20I": "Gramática em contexto: estruturas interrogativas e efeitos pragmático-argumentativos",
    "SSA3V1-Q21I": "Expressões idiomáticas e equivalência de sentido em contexto",
    "SSA3V1-Q22I": "Inferência e construção do humor em tiras",
    "SSA3V1-Q23I": "Inferência pragmática em tira",
    "SSA3V1-Q18E": "Compreensão global de notícia e variação lexical contemporânea",
    "SSA3V1-Q19E": "Síntese e identificação da ideia central em notícia",
    "SSA3V1-Q20E": "Inferência crítica sobre língua, colonização e povos originários",
    "SSA3V1-Q21E": "Gramática em contexto: pronome complemento e regência verbal",
    "SSA3V1-Q22E": "Localização de informação explícita em texto de divulgação",
    "SSA3V1-Q23E": "Leitura de infográfico e integração verbo-visual",
    "SSA3V2-Q18I": "Modalização e posicionamento autoral em texto argumentativo",
    "SSA3V2-Q19I": "Marcadores discursivos de certeza e identificação de posicionamento",
    "SSA3V2-Q20I": "Gramática em contexto: advérbios, conectores e relações lógico-semânticas",
    "SSA3V2-Q21I": "Integração de textos multimodais e propósito comunicativo",
    "SSA3V2-Q22I": "Inferência e humor em tiras sobre inteligência artificial",
    "SSA3V2-Q23I": "Falsos cognatos e sentido lexical em contexto",
    "SSA3V2-Q18E": "Identificação do objetivo comunicativo em notícia",
    "SSA3V2-Q19E": "Sentido contextual de locuções indefinidas",
    "SSA3V2-Q20E": "Ironia e jogo interlinguístico em tira",
    "SSA3V2-Q21E": "Gramática em contexto: pronomes complemento, classes de palavras e pontuação",
    "SSA3V2-Q22E": "Leitura e interpretação de dados em gráfico",
    "SSA3V2-Q23E": "Paráfrase de título e marcas de previsão",

    # Cauda temática do programa, preservando a predominância dos campeões do
    # raio-x e ampliando a cobertura conjunta das duas provas.
    "SSA3V1-Q32": "Lutas operárias, sindicalismo e conquista de direitos sociais",
    "SSA3V1-Q39": "Industrialização, revoluções tecnológicas e reestruturação do trabalho",
    "SSA3V1-Q63": "Transformações geométricas: reflexão e propriedades preservadas em dobraduras",
    "SSA3V1-Q76": "Combustíveis e biocombustíveis: questões energéticas e impactos ambientais",
    "SSA3V1-Q90": "Dinâmica de populações, conservação e recuperação de ecossistemas",
    "SSA3V2-Q40": "Descolonização, movimentos de libertação nacional e conflitos globais",
    "SSA3V2-Q65": "Lei dos senos e lei dos cossenos em problemas de triangulação",
    "SSA3V2-Q76": "Circuitos elétricos: Lei de Ohm, potência e consumo de energia",
    "SSA3V2-Q80": "Astronomia: teoria do Big Bang e expansão do Universo",
    "SSA3V2-Q83": "Tecnologia do DNA recombinante, células-tronco e aspectos éticos",
    "SSA3V2-Q89": "Herança e determinação do sexo e cromossomos sexuais",
    "SSA3V2-Q94": "Macromoléculas naturais e sintéticas: composição e função biológica",
}

# Etapa F, gatilho 1 — âncora que repete de propósito nas duas provas (12
# ocorrências em 5 anos, campeão de Química): só precisa do diferenciador.
ANCORA_REPETIDA_SUGESTAO = {
    ("2025", 92): "Cobrar pilhas e diferença de potencial.",
    ("2026", 92): "Cobrar eletrólise aquosa ou ígnea.",
}

SUGESTAO_OBRA = {
    ("2025", 9): "Cobrar o Modernismo pela linguagem coloquial brasileira.",
    ("2026", 9): "Cobrar o conto urbano pelo registro coloquial.",
    ("2025", 11): "Cobrar oralidade e regionalismo.",
    ("2026", 10): "Cobrar narrador e ponto de vista.",
    ("2025", 14): "Cobrar introspecção e fluxo de consciência.",
    ("2026", 15): "Cobrar a estrutura fragmentária da narrativa.",
    ("2025", 16): "Cobrar metapoesia em Solo para vilarejo.",
    ("2026", 17): "Cobrar oralidade, ritmo e matrizes populares na poesia contemporânea pernambucana.",
}

# Recortes vinculados às onze trocas conservadoras acima e a uma correção
# pontual de Física. Eles tornam a pauta executável sem virar justificativa.
SUGESTAO_EDITORIAL_POR_ID = {
    "SSA3V1-Q02": "Cobrar perspectiva narrativa e construção da personagem em A visão das plantas.",
    "SSA3V1-Q13": "Cobrar a tensão entre liberdade individual, cidadania e direitos coletivos.",
    "SSA3V1-Q31": "Analisar como redes de comunicação e transporte reorganizam o território.",
    "SSA3V1-Q40": "Cobrar repressão, resistência e disputa pela memória durante a ditadura brasileira.",
    "SSA3V1-Q41": "Cobrar populismo e reformas políticas na Era Vargas em perspectiva latino-americana.",
    "SSA3V1-Q52": "Cobrar semelhança de triângulos em uma medida indireta.",
    "SSA3V1-Q53": "Exigir a escolha entre a lei dos senos e a lei dos cossenos.",
    "SSA3V2-Q36": "Cobrar autoritarismo, ultranacionalismo e construção do inimigo nos fascismos.",
    "SSA3V2-Q37": "Cobrar causas e consequências da Segunda Guerra Mundial a partir de documento histórico.",
    "SSA3V2-Q54": "Cobrar cálculo de escala em mapa ou modelo.",
    "SSA3V2-Q75": "Cobrar trabalho elétrico entre pontos de potenciais diferentes.",
    "SSA3V2-Q88": "Cobrar frequência de corte e energia do fóton no efeito fotoelétrico.",
}

# Recortes regionais usados apenas quando também separam encomendas semelhantes
# atribuídas a elaboradores diferentes. O contexto precisa operar no raciocínio
# do item; não basta trocar o nome de uma cidade em um problema genérico.
SUGESTAO_REGIONAL_POR_ID = {
    "SSA3V1-Q27": "Cobrar o Movimento Armorial e a relação entre cultura popular e erudita.",
    "SSA3V1-Q43": "Cobrar a Zona da Mata canavieira e seus impactos sociais.",
    "SSA3V2-Q18I": "Usar texto sobre inovação no Semiárido e cobrar a tese central.",
    "SSA3V2-Q25": "Cobrar plataformização do trabalho no polo tecnológico do Recife.",
    "SSA3V2-Q28": "Cobrar desertificação no Semiárido nordestino.",
    "SSA3V2-Q29": "Cobrar metropolização do Recife e desigualdade socioespacial.",
    "SSA3V2-Q30": "Cobrar maracatu, frevo ou coco como identidade e resistência.",
    "SSA3V2-Q64": "Cobrar trigonometria em topografia do Sertão.",
    "SSA3V2-Q70": "Cobrar corrosão eletroquímica em ambiente litorâneo.",
}

# Um trio e, em seguida, um par por prova. A nota aparece apenas na primeira
# linha de cada bloco; os itens seguintes permanecem livres para o elaborador.
SUGESTAO_BLOCO_POR_ID = {
    "SSA3V1-Q18I": "Bloco de 3: um texto-base para Q18I–Q20I.",
    "SSA3V1-Q21I": "Bloco de 2: novo texto-base para Q21I–Q22I.",
    "SSA3V2-Q18I": "Bloco de 3: um texto-base para Q18I–Q20I.",
    "SSA3V2-Q21I": "Bloco de 2: novo texto-base para Q21I–Q22I.",
}

# Médias recuperadas nos recortes escaneados que a extração automática não
# conseguiu separar. Revisão visual/OCR feita sobre as cinco alternativas e,
# nos dois recortes truncados, diretamente sobre o PDF oficial (2026-08-01).
MEDIA_ALT_REVISADA = {
    "SSA3V1-Q03": 11.6,
    "SSA3V1-Q04": 4.8,
    "SSA3V1-Q05": 7.0,
    "SSA3V1-Q09": 9.0,
    "SSA3V1-Q12": 6.2,
    "SSA3V1-Q17": 2.0,
    "SSA3V1-Q18I": 31.6,
    "SSA3V1-Q19I": 30.2,
    "SSA3V1-Q20I": 6.6,
    "SSA3V1-Q21I": 5.4,
    "SSA3V1-Q22I": 29.0,
    "SSA3V1-Q21E": 2.0,
    "SSA3V1-Q22E": 9.4,
    "SSA3V1-Q24": 2.6,
    "SSA3V1-Q25": 7.8,
    "SSA3V1-Q30": 19.0,
    "SSA3V1-Q31": 2.8,
    "SSA3V1-Q32": 3.0,
    "SSA3V1-Q34": 1.8,
    "SSA3V1-Q35": 4.4,
    "SSA3V1-Q36": 8.4,
    "SSA3V1-Q39": 3.0,
    "SSA3V1-Q40": 6.4,
    "SSA3V1-Q41": 4.6,
    "SSA3V1-Q45": 9.6,
    "SSA3V1-Q72": 4.0,
    "SSA3V2-Q17": 3.2,
}

# Etapa F, gatilho 3 — cota de Pernambuco: mesmas posições em que o espelho
# real já traz referência regional (ESTUDO_GERAL_SSA3_2017_2026.md, seção 6).
# 2025 Dia 1 não foi medido no estudo (era a lacuna que este ciclo destravou);
# a lista abaixo cobre o que já está confirmado — o restante de 2025 Dia 1
# fica para quem retomar aquele estudo com o corpus agora completo.
PERNAMBUCO_POSICOES = {
    ("2025", 55): "Cobrar cálculo de distância real em mapa de Pernambuco.",
    ("2025", 66): "Comparar a distribuição de dados do Semiárido pernambucano em histograma ou box plot.",
    ("2025", 79): "Cobrar usos tradicionais do território e sustentabilidade no campo pernambucano.",
    ("2026", 1): "Usar texto de autoria recifense e cobrar voz narrativa ou efeito de sentido.",
    ("2026", 43): "Cobrar resistência à ditadura em Pernambuco.",
    ("2026", 44): "Cobrar fruticultura irrigada no Vale do São Francisco.",
    ("2026", 46): "Comparar dados do Agreste e do Sertão pernambucano em histograma ou box plot.",
    ("2026", 82): "Calcular frequências alélicas em populações do bioma Caatinga.",
    ("2026", 87): "Relacionar dados de poluição do rio Capibaribe a causas e medidas de mitigação.",
}

CONTAMINADOS = {("2025", 17), ("2026", 17)}  # ver Etapa C / estudo, seção 5

# Correções defensivas de grafia aplicadas ao plano editorial.
CORRECOES_GRAFIA = {
    "relaçoes": "relações",
}


def formatar_contagem(bruto) -> object:
    """FALSE (0 ou 1) / o NÚMERO (2 ou mais).

    Vale para "2 ou + textos": a coluna só faz sentido a partir de dois, e o
    coordenador quer ver a quantidade dentro da própria caixa quando há mais.
    """
    if bruto is None or str(bruto).strip() == "":
        return ""
    try:
        n = int(float(bruto))
    except (TypeError, ValueError):
        return str(bruto).strip() == "True"
    return n if n >= 2 else False


def formatar_imagem(bruto) -> object:
    """FALSE (nenhuma) / TRUE (uma) / o número (duas ou mais)."""
    if bruto is None or str(bruto).strip() == "":
        return ""
    try:
        n = int(float(bruto))
    except (TypeError, ValueError):
        return str(bruto).strip() == "True"
    if n <= 0:
        return False
    if n == 1:
        return True
    return n


def corrigir_grafia(texto: str) -> str:
    for errado, certo in CORRECOES_GRAFIA.items():
        texto = texto.replace(errado, certo)
    return texto


def sequencia_posicoes() -> list[dict]:
    """Cada posição carrega o `dia` porque a chave de recursos depende dele
    (os rótulos do dia 2 recomeçam em '1' e colidem com os do dia 1)."""
    seq = []
    for i in range(1, 18):
        seq.append({"rotulo_id": f"Q{i:02d}", "numero_global": i, "dia": "1",
                    "rotulo_recursos": str(i)})
    for i in range(18, 24):
        seq.append({"rotulo_id": f"Q{i:02d}I", "numero_global": i, "dia": "1",
                    "rotulo_recursos": f"{i}i", "lingua": "Inglesa"})
    for i in range(18, 24):
        seq.append({"rotulo_id": f"Q{i:02d}E", "numero_global": i, "dia": "1",
                    "rotulo_recursos": f"{i}e", "lingua": "Espanhola"})
    for i in range(24, 46):
        seq.append({"rotulo_id": f"Q{i:02d}", "numero_global": i, "dia": "1",
                    "rotulo_recursos": str(i)})
    for i in range(46, 96):
        seq.append({"rotulo_id": f"Q{i:02d}", "numero_global": i, "dia": "2",
                    "rotulo_recursos": str(i - 45)})
    seq.append({"rotulo_id": "RED", "numero_global": None, "dia": None,
                "rotulo_recursos": None})
    return seq


def montar(ano: str, prefixo: str, raiox, prints, recursos) -> list[dict]:
    linhas = []
    for pos in sequencia_posicoes():
        num = pos["numero_global"]
        if num is None:  # linha de redação
            linhas.append({
                "id": f"{prefixo}-RED", "prova_espelho": f"SSA 3 — Processo {ano}",
                "item_espelho": "",
                "print_espelho": "", "materia": "Redação", "palavras_total": "",
                "palavras_sem_alt": "", "media_alt": "", "conteudo": "", "sugestao": "",
                "obra": "", "imagem": "", "textos_multiplos": "",
            })
            continue

        id_item = f"{prefixo}-{pos['rotulo_id']}"
        materia_raiox = raiox.get((ano, num), "")
        lingua = pos.get("lingua")
        if lingua:
            materia = "Língua estrangeira"
        else:
            materia = materia_raiox
        materia = MATERIA_EDITORIAL_POR_ID.get(id_item, materia)
        try:
            conteudo = plano_editorial_ssa3.PLANO_CONTEUDO_POR_ID[id_item]
        except KeyError as exc:
            raise ValueError(f"plano editorial sem conteúdo para {id_item}") from exc

        chave_rot = (ano, num)
        if id_item in CONTEUDO_LONGITUDINAL_POR_ID:
            esperado = CONTEUDO_LONGITUDINAL_POR_ID[id_item]
            if conteudo != esperado:
                raise ValueError(
                    f"plano editorial divergente da decisão longitudinal em {id_item}: "
                    f"{conteudo!r} != {esperado!r}"
                )

        # A sugestão é uma INSTRUÇÃO, não uma explicação. Diz o que cobrar e para.
        # Nada de justificar repetição, meta de cobertura ou histórico da prova: o
        # elaborador precisa montar a questão lendo só esta frase. A carga de
        # imagem/texto também saiu daqui — agora aparece como número nas próprias
        # colunas "Imagem?" e "2 ou + textos".
        sugestao_partes = []
        conteudo = corrigir_grafia(conteudo)
        obra_nome = ""
        if chave_rot in OBRA_SLOTS:
            obra_nome, _, _ = OBRA_SLOTS[chave_rot]
        if chave_rot in SUGESTAO_OBRA:
            sugestao_partes.append(SUGESTAO_OBRA[chave_rot])
        if chave_rot in ANCORA_REPETIDA_SUGESTAO:
            sugestao_partes.append(ANCORA_REPETIDA_SUGESTAO[chave_rot])
        if id_item in SUGESTAO_EDITORIAL_POR_ID:
            sugestao_partes.append(SUGESTAO_EDITORIAL_POR_ID[id_item])
        if id_item in SUGESTAO_BLOCO_POR_ID:
            sugestao_partes.append(SUGESTAO_BLOCO_POR_ID[id_item])
        if id_item in SUGESTAO_REGIONAL_POR_ID:
            sugestao_partes.append(SUGESTAO_REGIONAL_POR_ID[id_item])
        if chave_rot in PERNAMBUCO_POSICOES:
            sugestao_partes.append(PERNAMBUCO_POSICOES[chave_rot])

        recurso = recursos.get((ano, pos["dia"] or "", pos["rotulo_recursos"] or ""), {})
        contaminado = chave_rot in CONTAMINADOS

        linhas.append({
            "id": id_item,
            "prova_espelho": f"SSA 3 — Processo {ano}",
            "item_espelho": num,
            "print_espelho": prints.get((ano, num), ""),
            "materia": materia,
            "palavras_total": "" if contaminado else recurso.get("palavras_total", ""),
            "palavras_sem_alt": "" if contaminado else (recurso.get("palavras_sem_alternativas") or ""),
            "media_alt": MEDIA_ALT_REVISADA.get(
                id_item,
                "" if contaminado else (recurso.get("media_palavras_alternativa") or ""),
            ),
            "conteudo": conteudo,
            "sugestao": " ".join(sugestao_partes),
            "obra": obra_nome,
            # Padrão da planilha (docs/DECISOES.md, 2026-07-27): FALSE quando não
            # há figura, TRUE quando há uma, e o NÚMERO quando há mais de uma —
            # o elaborador precisa saber que o item pede 5 imagens, não só "tem".
            "imagem": formatar_imagem(recurso.get("imagem")),
            "textos_multiplos": formatar_contagem(recurso.get("n_textos")),
        })
    return linhas


def relatorio_metas(linhas_v1: list[dict], linhas_v2: list[dict]) -> None:
    conteudos_v1 = {l["conteudo"] for l in linhas_v1 if l["conteudo"] and l["materia"] != "Redação"}
    conteudos_v2 = {l["conteudo"] for l in linhas_v2 if l["conteudo"] and l["materia"] != "Redação"}
    uniao = conteudos_v1 | conteudos_v2
    intersecao = conteudos_v1 & conteudos_v2
    por_posicao_v1 = {l["id"].replace("SSA3V1-", ""): l for l in linhas_v1}
    por_posicao_v2 = {l["id"].replace("SSA3V2-", ""): l for l in linhas_v2}
    colisoes = []
    for posicao in por_posicao_v1.keys() & por_posicao_v2.keys():
        a, b = por_posicao_v1[posicao], por_posicao_v2[posicao]
        if not a["conteudo"] or a["materia"] == "Redação":
            continue
        mesmo_conteudo = (a["materia"], a["conteudo"]) == (b["materia"], b["conteudo"])
        lingua = a["materia"] == "Língua estrangeira"
        diferenciadas = bool(a["sugestao"] or b["sugestao"])
        if mesmo_conteudo and not lingua and not diferenciadas:
            colisoes.append(posicao)
    print("--- Etapa E: metas de cobertura ---")
    print(f"conteúdos distintos (V1 ∪ V2): {len(uniao)}  (meta calibrada no manual: ≥70)")
    print(f"sobreposição V1 ∩ V2: {len(intersecao)} de {len(uniao)} "
          f"= {100*len(intersecao)/len(uniao):.1f}%  (faixa calibrada: ≤50%)")
    print(f"colisões não diferenciadas na mesma posição, fora de Língua Estrangeira: "
          f"{len(colisoes)}  (meta: 0)")


def main() -> None:
    # o console do Windows abre em cp1252 e o relatório usa ∪/∩/≥
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    raiox = carregar_raiox()
    prints = carregar_prints()
    recursos = carregar_recursos()

    v1 = montar("2025", "SSA3V1", raiox, prints, recursos)
    v2 = montar("2026", "SSA3V2", raiox, prints, recursos)
    sugestoes = sum(bool(linha["sugestao"]) for linha in v1 + v2)
    print(f"sugestões-base escritas em {sugestoes} itens")

    fora_manual = [
        (linha["id"], linha["materia"], linha["conteudo"])
        for linha in v1 + v2
        if (linha["materia"], linha["conteudo"]) in catalogo_manual_ssa3.NAO_ENCONTRADOS_CHAVES
    ]
    if fora_manual:
        raise ValueError(f"conteúdos fora do programa vigente: {fora_manual}")

    # O conteúdo entregue ao elaborador tem de ser um tópico do programa oficial
    # do manual do candidato, não o rótulo interno do raio-x.
    traduzidos = 0
    for linha in v1 + v2:
        if not linha["conteudo"].strip():
            continue
        oficial = catalogo_manual_ssa3.topico_oficial(linha["materia"], linha["conteudo"])
        if oficial and oficial != linha["conteudo"]:
            linha["conteudo"] = oficial
            traduzidos += 1
    print(f"conteúdos traduzidos para o tópico do manual 2027: {traduzidos}")

    # Todo conteúdo repetido recebe um ângulo próprio. A aplicação ocorre após
    # a tradução para o Manual, para que a regra seja estável mesmo quando o
    # raio-x usa um rótulo interno diferente do título oficial.
    todas = v1 + v2
    sugestoes_base = {linha["id"]: linha["sugestao"].strip() for linha in todas}
    frequencias = collections.Counter(
        (linha["materia"], linha["conteudo"])
        for linha in todas
        if linha["conteudo"] and linha["materia"] != "Redação"
    )
    ocorrencias = collections.defaultdict(int)
    sem_angulo = []
    for linha in todas:
        chave = (linha["materia"], linha["conteudo"])
        if frequencias[chave] <= 1:
            continue
        indice = ocorrencias[chave]
        ocorrencias[chave] += 1
        angulo = angulos_ssa3.angulo_de(*chave, indice)
        if not angulo:
            sem_angulo.append(f"{chave[0]} / {chave[1]}")
            continue
        # Nos repetidos, o novo ângulo substitui orientações antigas de
        # conteúdo/obra para não entregar duas cobranças ao mesmo item. Só
        # sobrevivem instruções ortogonais: bloco compartilhado e contexto
        # regional já deliberado.
        ano = "2025" if linha["id"].startswith("SSA3V1-") else "2026"
        chave_rot = (ano, int(linha["item_espelho"]))
        protegida = (
            SUGESTAO_EDITORIAL_POR_ID.get(linha["id"], "")
            or SUGESTAO_REGIONAL_POR_ID.get(linha["id"], "")
            or PERNAMBUCO_POSICOES.get(chave_rot, "")
        )
        # O recorte regional já diferencia o item; não se soma um segundo
        # ângulo de conteúdo a ele. A nota de bloco é apenas estrutural.
        partes = [
            SUGESTAO_BLOCO_POR_ID.get(linha["id"], ""),
            protegida or angulo,
        ]
        linha["sugestao"] = " ".join(parte for parte in partes if parte)
    if sem_angulo:
        raise ValueError("conteúdos repetidos sem ângulo: " + "; ".join(sorted(set(sem_angulo))))

    # Redução conservadora após a distribuição: em cada conteúdo, um elaborador
    # fica como referência livre e só os demais precisam de diferenciação. Uma
    # orientação protegida já conta como diferenciação daquele elaborador.
    sugestoes_candidatas = {linha["id"]: linha["sugestao"] for linha in todas}
    grupos_criador = collections.defaultdict(list)
    for indice, linha in enumerate(todas):
        chave = (linha["materia"], linha["conteudo"])
        if frequencias[chave] > 1:
            grupos_criador[(chave, criador_planejado(indice))].append(linha)
        else:
            linha["sugestao"] = sugestoes_base[linha["id"]]
    por_conteudo = collections.defaultdict(dict)
    for (chave, criador), grupo in grupos_criador.items():
        por_conteudo[chave][criador] = grupo
    for criadores in por_conteudo.values():
        for grupo in criadores.values():
            for linha in grupo:
                linha["sugestao"] = sugestoes_base[linha["id"]]
        marcados = {
            criador for criador, grupo in criadores.items()
            if any(sugestoes_base[linha["id"]] for linha in grupo)
        }
        faltam = max(0, len(criadores) - 1 - len(marcados))
        for criador, grupo in criadores.items():
            if not faltam:
                break
            if criador in marcados:
                continue
            grupo[0]["sugestao"] = sugestoes_candidatas[grupo[0]["id"]]
            faltam -= 1

    relatorio_metas(v1, v2)

    out_path = Path(__file__).resolve().parent / "conteudo_planejado_ssa3.csv"
    campos = ["id", "prova_espelho", "item_espelho", "print_espelho", "materia",
              "palavras_total", "palavras_sem_alt", "media_alt", "conteudo",
              "sugestao", "obra", "imagem", "textos_multiplos"]
    with out_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=campos)
        writer.writeheader()
        writer.writerows(v1)
        writer.writerows(v2)
    print("salvo em", out_path, "-", len(v1) + len(v2), "linhas")


if __name__ == "__main__":
    main()
