#!/usr/bin/env python3
"""Constrói a calibração editorial do espelho SSA 1, processo 2025.

O arquivo preserva os julgamentos humanos que originam a calibração e gera
entradas/saídas reproduzíveis para as duas opções de língua estrangeira.
Percentuais são proxies editoriais, não taxas de acerto observadas.
"""

from __future__ import annotations

import csv
import json
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

try:
    from .calibrar import calibrar_prova
    from .comum import ler_json
except ImportError:
    from calibrar import calibrar_prova
    from comum import ler_json


RAIZ = Path(__file__).resolve().parents[1]
TEXTOS = RAIZ / "dados" / "processados" / "ssa" / "itens_espelho" / "ssa1_2025_textos.json"
MODELO = RAIZ / "modelos" / "proxy_ssa_v0.1.0.json"
BASE_PROCESSADA = RAIZ / "dados" / "processados" / "ssa" / "calibracoes" / "ssa1_2025"
RELATORIOS = RAIZ / "relatorios" / "ssa1_2025"

NOMES_DIMENSOES = (
    "dominio_conteudo",
    "operacao_cognitiva",
    "etapas_dependentes",
    "informacao_representacao",
    "discriminacao_distratores",
)

GABARITO_D1_BASE = {
    1: "E", 2: "B", 3: "A", 4: "C", 5: "D", 6: "D", 7: "E", 8: "B", 9: "A",
    10: "C", 11: "E", 12: "B", 13: "D", 14: "B", 15: "C", 16: "D", 17: "D",
    18: "C", 19: "A", 24: "E", 25: "C", 26: "D", 27: "C", 28: "B", 29: "B",
    30: "D", 31: "C", 32: "A", 33: "B", 34: "E", 35: "E", 36: "C", 37: "A",
    38: "A", 39: "A", 40: "B", 41: "B", 42: "D", 43: "A", 44: "B", 45: "E",
}
GABARITO_D1_IDIOMAS = {
    "ingles": {20: "C", 21: "B", 22: "A", 23: "D"},
    "espanhol": {20: "B", 21: "A", 22: "E", 23: "D"},
}
GABARITO_D2 = {
    1: "C", 2: "A", 3: "NULA", 4: "E", 5: "B", 6: "C", 7: "D", 8: "C", 9: "A",
    10: "B", 11: "E", 12: "D", 13: "E", 14: "NULA", 15: "D", 16: "C", 17: "A",
    18: "NULA", 19: "NULA", 20: "D", 21: "C", 22: "C", 23: "B", 24: "C",
    25: "E", 26: "B", 27: "B", 28: "B", 29: "D", 30: "D", 31: "E", 32: "A",
    33: "A", 34: "E", 35: "D", 36: "C", 37: "D", 38: "C", 39: "E", 40: "B",
    41: "C", 42: "D", 43: "A", 44: "D", 45: "E",
}


def julgamento(
    dimensoes: tuple[int, int, int, int, int],
    justificativa: str,
    *,
    valido: bool = True,
    ruidos: list[str] | None = None,
    motivos: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "dimensoes": dict(zip(NOMES_DIMENSOES, dimensoes)),
        "justificativa": justificativa,
        "valido": valido,
        "ruidos": ruidos or [],
        "motivos_invalidade": motivos or [],
    }


J: dict[str, dict[str, Any]] = {}


def add(item_id: str, *args: Any, **kwargs: Any) -> None:
    if item_id in J:
        raise ValueError(f"Julgamento duplicado: {item_id}")
    J[item_id] = julgamento(*args, **kwargs)


# Dia 1 — Linguagens
add("SSA1-2025-D1-Q01", (0, 1, 1, 1, 1), "Localiza informações e sintetiza a tese do texto de divulgação sobre amor e saúde.")
add("SSA1-2025-D1-Q02", (1, 2, 1, 1, 2), "Infere o posicionamento ideológico global, distinguindo alternativas plausíveis por nuances do texto.")
add("SSA1-2025-D1-Q03", (0, 1, 0, 1, 1), "Reconhece a articulação argumentativa de trecho explícito com apoio do contexto imediato.")
add("SSA1-2025-D1-Q04", (0, 1, 0, 0, 1), "Identifica o propósito comunicativo dominante do texto, sem cadeia inferencial longa.")
add("SSA1-2025-D1-Q05", (0, 1, 0, 1, 1), "Relaciona informação sobre a Lei Maria da Penha ao argumento central do texto.")
add("SSA1-2025-D1-Q06", (2, 2, 1, 2, 2), "Compara dois poemas, mobiliza leitura literária e separa distratores interpretativos muito próximos.")
add("SSA1-2025-D1-Q07", (0, 1, 0, 1, 1), "Localiza, em dois poemas, versos que comprovam a condição enunciada.")
add("SSA1-2025-D1-Q08", (0, 1, 1, 1, 1), "Integra poema e postagem multimodal para inferir o efeito de sentido.")
add("SSA1-2025-D1-Q09", (1, 1, 1, 1, 2), "Reconhece marcas de diálogo entre estilos literários e discrimina relações históricas próximas.")
add("SSA1-2025-D1-Q10", (2, 2, 1, 2, 2), "Integra dois textos literários extensos, compara desfechos e exige inferência global.")
add("SSA1-2025-D1-Q11", (0, 1, 1, 2, 1), "Compara o tratamento do amor em dois textos e coordena evidências de ambos.")
add("SSA1-2025-D1-Q12", (1, 0, 1, 1, 2), "Reconhece linguagem de instalação artística em duas imagens com distratores conceituais.")
add("SSA1-2025-D1-Q13", (1, 0, 0, 0, 1), "Exige conhecimento factual direto sobre frevo e sua caracterização.")
add("SSA1-2025-D1-Q14", (1, 1, 0, 1, 1), "Interpreta obra contemporânea de Adriana Varejão e reconhece sua linguagem visual.")
add("SSA1-2025-D1-Q15", (0, 1, 0, 0, 0), "Recupera uma característica social explícita do futebol como esporte de invasão.")
add("SSA1-2025-D1-Q16", (1, 2, 1, 2, 2), "Cruza definição, meme e uso linguístico; os distratores exploram forma, origem e função.")
add("SSA1-2025-D1-Q17", (0, 1, 0, 0, 0), "Aplica recomendação básica de condicionamento físico em situação cotidiana.")
add("SSA1-2025-D1-Q18", (0, 1, 0, 1, 1), "Compara registros visuais de pichação e identifica sua função comunicativa.")
add("SSA1-2025-D1-Q19", (1, 2, 1, 2, 2), "Integra duas imagens e texto sobre carnaval, exigindo classificação e comparação cultural.")

# Dia 1 — Língua estrangeira
add("SSA1-2025-D1-Q20-INGLES", (0, 1, 1, 1, 1), "Compreende a ideia central do texto em inglês e coordena informações de mais de um período.")
add("SSA1-2025-D1-Q21-INGLES", (0, 1, 0, 1, 1), "Verifica qual afirmação encontra respaldo textual direto no texto em inglês.")
add("SSA1-2025-D1-Q22-INGLES", (1, 1, 1, 1, 1), "Combina compreensão do parágrafo e reconhecimento contextual de tempos verbais.")
add("SSA1-2025-D1-Q23-INGLES", (0, 1, 0, 1, 1), "Infere a mudança de tom em tira em inglês pela relação entre fala e situação.")
add("SSA1-2025-D1-Q20-ESPANHOL", (0, 1, 0, 1, 1), "Compreende a sinopse em espanhol e identifica a informação compatível.")
add("SSA1-2025-D1-Q21-ESPANHOL", (1, 0, 0, 0, 1), "Reconhece o significado contextual da locução espanhola “a sueldo”.")
add("SSA1-2025-D1-Q22-ESPANHOL", (0, 1, 0, 1, 2), "Localiza a explicação do sabor das medialunas e evita inferências não sustentadas.")
add("SSA1-2025-D1-Q23-ESPANHOL", (1, 1, 0, 0, 2), "Interpreta a função do pronome “lo” no contexto, com distratores gramaticais próximos.")

# Dia 1 — Humanas
add("SSA1-2025-D1-Q24", (2, 2, 1, 2, 2), "Interpreta representação de Josué de Castro e mobiliza conceito geográfico de fome em escala mundial.")
add("SSA1-2025-D1-Q25", (1, 1, 1, 2, 1), "Compara imagens sobre aquecimento e relaciona fenômeno, causa e escala.")
add("SSA1-2025-D1-Q26", (1, 1, 0, 1, 2), "Interpreta cartum e reconhece a crítica como elemento da construção do conhecimento histórico.")
add("SSA1-2025-D1-Q27", (1, 1, 0, 1, 1), "Relaciona o poema “Eu, Etiqueta” ao consumo e à formação social da identidade.")
add("SSA1-2025-D1-Q28", (2, 1, 1, 1, 2), "Lê perfil de brejo de altitude e articula relevo, umidade e vegetação.")
add("SSA1-2025-D1-Q29", (1, 2, 1, 1, 1), "Interpreta chamada jornalística e distingue crítica historiográfica de teoria conspiratória.")
add("SSA1-2025-D1-Q30", (1, 1, 0, 1, 1), "Usa o naufrágio de Uluburun como evidência de circulação e trocas no Mediterrâneo antigo.")
add("SSA1-2025-D1-Q31", (1, 1, 1, 2, 1), "Integra letra de música e notícia para analisar poluição e uso de bacia hidrográfica.")
add("SSA1-2025-D1-Q32", (1, 1, 0, 1, 1), "Reconhece características da atividade filosófica a partir de passagem sobre Heidegger.")
add("SSA1-2025-D1-Q33", (0, 1, 0, 1, 1), "Lê convenções do mapa-múndi do G20 e identifica a afirmação correspondente.")
add("SSA1-2025-D1-Q34", (1, 1, 0, 1, 1), "Interpreta ironia de meme sobre povoamento americano e cronologia histórica.")
add("SSA1-2025-D1-Q35", (1, 1, 0, 1, 2), "Reconhece feição geográfica em imagem de satélite com alternativas visualmente plausíveis.")
add("SSA1-2025-D1-Q36", (1, 1, 1, 1, 1), "Interpreta fonte iconográfica medieval e relaciona ferimentos, medicina e contexto histórico.")
add("SSA1-2025-D1-Q37", (1, 1, 1, 2, 1), "Aplica conceito sociológico de pós-verdade a argumento teórico denso.")
add("SSA1-2025-D1-Q38", (1, 2, 1, 2, 2), "Lê mapa de Ibn Battuta, articula rotas e mundo islâmico e elimina generalizações históricas.")
add("SSA1-2025-D1-Q39", (1, 1, 0, 1, 1), "Interpreta crítica visual à cadeia produtiva do smartphone e seus impactos socioambientais.")
add("SSA1-2025-D1-Q40", (1, 1, 0, 1, 1), "Relaciona paródia épica grega ao contexto cultural antigo.")
add("SSA1-2025-D1-Q41", (1, 0, 0, 0, 1), "Reconhece referência filosófica direta ao antropocentrismo moderno.")
add("SSA1-2025-D1-Q42", (1, 1, 1, 1, 2), "Identifica grande obra hídrica e pondera efeitos territoriais e controvérsias regionais.")
add(
    "SSA1-2025-D1-Q43",
    (1, 1, 0, 1, 2),
    "O gabarito atribui as enchentes de Dubai à semeadura de nuvens, nexo causal não sustentado pelas evidências do evento.",
    valido=False,
    ruidos=["erro factual", "ambiguidade entre alternativas"],
    motivos=[
        "A alternativa oficial A afirma causalidade por semeadura de nuvens.",
        "O órgão meteorológico dos EAU informou que não houve operação de semeadura durante o evento de abril de 2024.",
        "As alternativas sobre chuva excepcional e impermeabilização urbana também contêm explicações defensáveis.",
    ],
)
add("SSA1-2025-D1-Q44", (1, 1, 1, 1, 1), "Interpreta metáfora pré-socrática da lareira e relaciona-a ao devir de Heráclito.")
add("SSA1-2025-D1-Q45", (1, 1, 0, 1, 1), "Relaciona gênero profético a tensões sociopolíticas da passagem do primeiro milênio.")

# Dia 2 — Matemática
add("SSA1-2025-D2-Q01", (1, 1, 2, 1, 1), "Lê gráfico com onze valores e calcula, em sequência, média, mediana e moda.")
add("SSA1-2025-D2-Q02", (0, 0, 1, 0, 1), "Faz substituição direta na expressão dos honorários e uma operação aritmética.")
add(
    "SSA1-2025-D2-Q03",
    (1, 1, 0, 0, 1),
    "Questão anulada no gabarito definitivo.",
    valido=False,
    ruidos=["imprecisão linguística", "referência de área inconsistente"],
    motivos=["A resposta oficial aos recursos reconhece imprecisões linguísticas e nos dados quanto à referência da área."],
)
add("SSA1-2025-D2-Q04", (1, 1, 1, 0, 1), "Modela a soma de progressão aritmética e resolve a equação resultante.")
add("SSA1-2025-D2-Q05", (1, 1, 2, 1, 1), "Traduz o enunciado para um sistema e resolve duas relações dependentes.")
add("SSA1-2025-D2-Q06", (1, 2, 2, 1, 1), "Modela repartição de perímetro, obtém uma quadrática e seleciona a raiz admissível.")
add("SSA1-2025-D2-Q07", (1, 1, 1, 1, 1), "Aplica semelhança espacial e razão cúbica de volumes.")
add("SSA1-2025-D2-Q08", (1, 1, 1, 1, 1), "Classifica números e aplica o princípio da casa dos pombos a √2 e π.")
add("SSA1-2025-D2-Q09", (1, 1, 1, 0, 1), "Determina o vértice de função quadrática no contexto apresentado.")
add("SSA1-2025-D2-Q10", (1, 1, 2, 2, 1), "Reconhece padrão recursivo em figura e acumula áreas em etapas.")
add("SSA1-2025-D2-Q11", (1, 1, 1, 0, 1), "Obtém base e altura pelas coordenadas e calcula a área do triângulo.")
add(
    "SSA1-2025-D2-Q12",
    (1, 1, 1, 1, 1),
    "Calcula a taxa constante de vazamento e retrocede no calendário conforme a indexação adotada pela banca.",
    ruidos=["convenção temporal implícita: a banca trata 1º de janeiro como índice inicial zero"],
)
add("SSA1-2025-D2-Q13", (1, 1, 1, 2, 0), "Conta subdivisões na reta e converte a distância AB=2n para a abscissa de Q.")
add(
    "SSA1-2025-D2-Q14",
    (1, 2, 2, 2, 1),
    "Questão anulada no gabarito definitivo.",
    valido=False,
    ruidos=["ausência da resposta correta nas alternativas"],
    motivos=["A contagem correta dos triângulos da figura 5 não aparece entre as alternativas, conforme a resposta oficial aos recursos."],
)
add("SSA1-2025-D2-Q15", (1, 1, 1, 0, 1), "Aplica proporcionalidade inversa entre pessoas e duração dos alimentos.")
add("SSA1-2025-D2-Q16", (1, 1, 1, 0, 1), "Enumera pares de primos cuja soma é 24 sem cálculos extensos.")
add("SSA1-2025-D2-Q17", (1, 1, 2, 1, 1), "Converte microssegundos por dia, estima o período e converte o resultado para segundos.")
add(
    "SSA1-2025-D2-Q18",
    (1, 1, 1, 1, 1),
    "Questão anulada no gabarito definitivo.",
    valido=False,
    ruidos=["conteúdo fora do programa oficial"],
    motivos=["A banca reconheceu que coeficiente de variação não constava no conteúdo programático do SSA 1."],
)
add(
    "SSA1-2025-D2-Q19",
    (1, 1, 2, 1, 1),
    "Questão anulada no gabarito definitivo.",
    valido=False,
    ruidos=["ausência da resposta correta nas alternativas"],
    motivos=["A divisão do desperdício anual pelo volume de uma piscina produz valor ausente das alternativas."],
)
add("SSA1-2025-D2-Q20", (1, 1, 1, 0, 1), "Fatora a função horária da altura e identifica a raiz positiva.")
add("SSA1-2025-D2-Q21", (0, 1, 1, 1, 1), "Multiplica as dimensões da imagem e converte pixels para megapixels.")
add("SSA1-2025-D2-Q22", (1, 1, 1, 1, 1), "Interpreta a redução do diâmetro e calcula a área de uma coroa circular.")

# Dia 2 — Ciências da Natureza
add("SSA1-2025-D2-Q23", (1, 1, 0, 1, 1), "Relaciona prato colorido à diversidade de vitaminas e minerais.")
add("SSA1-2025-D2-Q24", (2, 1, 0, 2, 1), "Associa distribuição do vitelo ao grupo animal usando uma tabela com fotografias.")
add("SSA1-2025-D2-Q25", (1, 1, 0, 0, 2), "Distingue o princípio da equivalência de outros enunciados de gravitação e relatividade.")
add(
    "SSA1-2025-D2-Q26",
    (2, 1, 0, 0, 2),
    "O gabarito B omite o fator 2π na quantização do momento angular e usa unidade incorreta para h; a alternativa A também descreve parte do modelo.",
    valido=False,
    ruidos=["erro conceitual", "erro dimensional", "mais de uma alternativa defensável"],
    motivos=[
        "No modelo de Bohr, L = n·h/(2π), e a constante de Planck tem unidade J·s.",
        "A alternativa B impressa afirma L=n·h e registra h em J·s⁻¹.",
        "A resposta da banca aos recursos apenas exclui a alternativa sobre radiação beta e não corrige esses erros.",
    ],
)
add("SSA1-2025-D2-Q27", (1, 1, 0, 1, 1), "Associa tecido conjuntivo, mastócito e histamina no processo alérgico.")
add("SSA1-2025-D2-Q28", (1, 1, 0, 1, 1), "Reconhece o custo energético da eletrólise e sua dependência da matriz elétrica.")
add("SSA1-2025-D2-Q29", (1, 1, 2, 1, 1), "Aplica conservação do centro de massa ao movimento relativo jovem–tábua.")
add("SSA1-2025-D2-Q30", (1, 2, 2, 1, 1), "Constrói o diagrama do sistema homem–plataforma com dois ramos de tensão e aceleração.")
add("SSA1-2025-D2-Q31", (1, 1, 0, 2, 1), "Reconhece nas imagens as formas alotrópicas branca, vermelha e negra do fósforo.")
add("SSA1-2025-D2-Q32", (1, 1, 1, 1, 2), "Analisa controles e variável no experimento de fototropismo de Darwin.")
add(
    "SSA1-2025-D2-Q33",
    (0, 1, 0, 0, 1),
    "Identifica transcrição como primeira etapa da expressão gênica.",
    ruidos=["alternativa “Tradução” aparece duplicada em B e E, sem afetar a resposta A"],
)
add("SSA1-2025-D2-Q34", (2, 1, 0, 1, 2), "Classifica dois sais e prevê hidrólise básica do bicarbonato e ácida do dihidrogenofosfato.")
add(
    "SSA1-2025-D2-Q35",
    (1, 2, 2, 1, 2),
    "Converte Wh em joules, calcula 18 m de autonomia e toma o resto após voltas de 2,4 m.",
    ruidos=["o enunciado deixa implícito que o robô repete o circuito"],
)
add("SSA1-2025-D2-Q36", (1, 1, 0, 1, 2), "Avalia efeitos fisiológicos da baixa gordura corporal na adolescência.")
add("SSA1-2025-D2-Q37", (1, 2, 2, 1, 2), "Simula ciclos sucessivos de subida de 5 m e descida de 3 m até atingir 15 m.")
add("SSA1-2025-D2-Q38", (1, 1, 1, 0, 1), "Classifica o aço como mistura e calcula 98,5% e 1,5% de 58 g.")
add("SSA1-2025-D2-Q39", (1, 1, 0, 1, 1), "Reconhece efeitos de esteroides anabolizantes no corpo feminino.")
add("SSA1-2025-D2-Q40", (1, 1, 0, 0, 1), "Identifica o bronze como liga e a interação metálica predominante.")
add("SSA1-2025-D2-Q41", (1, 2, 2, 1, 1), "Decompõe a sustentação em curva inclinada e obtém a gravidade efetiva S/m.")
add("SSA1-2025-D2-Q42", (0, 1, 0, 0, 1), "Classifica CaO/MgO como óxidos e Ca(OH)₂/Mg(OH)₂ como bases.")
add("SSA1-2025-D2-Q43", (1, 1, 0, 2, 2), "Classifica exemplos visuais em órgão, organismo, população, comunidade e ecossistema.")
add("SSA1-2025-D2-Q44", (1, 1, 2, 1, 1), "Calcula pressão hidrostática a 10 km e converte 1 cm² para obter a força.")
add("SSA1-2025-D2-Q45", (1, 1, 0, 1, 1), "Avalia afirmações sobre biodiversidade e seleciona a política de conservação correta.")


def gabarito(item: dict[str, Any]) -> str:
    dia = item["dia"]
    questao = item["numero_no_dia"]
    variante = item["variante"]
    if dia == 2:
        return GABARITO_D2[questao]
    if variante in GABARITO_D1_IDIOMAS:
        return GABARITO_D1_IDIOMAS[variante][questao]
    return GABARITO_D1_BASE[questao]


def area(item: dict[str, Any]) -> str:
    if item["disciplina_automatica"] == "lingua_estrangeira":
        return f"lingua_{item['variante']}"
    return item["disciplina_automatica"]


def total(j: dict[str, Any]) -> int:
    return sum(j["dimensoes"].values())


def montar_catalogo(textos: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if set(J) != {item["id"] for item in textos}:
        faltantes = sorted({item["id"] for item in textos} - set(J))
        extras = sorted(set(J) - {item["id"] for item in textos})
        raise ValueError(f"Julgamentos não reconciliados. Faltantes={faltantes}; extras={extras}")

    catalogo = []
    for origem in textos:
        julgado = J[origem["id"]]
        catalogo.append(
            {
                **origem,
                **julgado,
                "area_revisada": area(origem),
                "gabarito_definitivo": gabarito(origem),
                "nota_editorial_bruta": total(julgado) if julgado["valido"] else None,
            }
        )

    validos = [item for item in catalogo if item["valido"]]
    for item in catalogo:
        candidatos = [
            outro
            for outro in validos
            if outro["id"] != item["id"] and outro["area_revisada"] == item["area_revisada"]
        ]
        # Áreas pequenas (Arte tem apenas três itens) recebem o terceiro
        # comparador do mesmo dia/bloco oficial, sem fingir equivalência disciplinar.
        if len(candidatos) < 3:
            ids_atuais = {outro["id"] for outro in candidatos}
            candidatos.extend(
                outro
                for outro in validos
                if outro["id"] != item["id"]
                and outro["id"] not in ids_atuais
                and outro["dia"] == item["dia"]
            )
        candidatos.sort(
            key=lambda outro: (
                abs((outro["nota_editorial_bruta"] or 0) - total(item)),
                outro["id"],
            )
        )
        item["comparadores"] = [
            {
                "item_id": outro["id"],
                "origem": "SSA 1 2025 oficial",
                "nota_editorial": outro["nota_editorial_bruta"],
            }
            for outro in candidatos[:3]
        ]
    return catalogo


def para_motor(item: dict[str, Any]) -> dict[str, Any]:
    nota = total(item)
    espelho = (
        {
            "item_id": item["id"],
            "nota_editorial": nota,
            "observacao": "O item analisado é o próprio espelho oficial SSA 1 2025.",
        }
        if item["valido"]
        else None
    )
    return {
        "item_id": item["id"],
        "localizacao": item["arquivo_imagem"],
        "fase": "SSA1",
        "area": item["area_revisada"],
        "valido": item["valido"],
        "dimensoes": item["dimensoes"],
        "justificativa": item["justificativa"],
        "ruidos": item["ruidos"],
        "motivos_invalidade": item["motivos_invalidade"],
        "comparadores": item["comparadores"],
        "espelho": espelho,
    }


def rota(catalogo: list[dict[str, Any]], dia: int, idioma: str | None = None) -> list[dict[str, Any]]:
    saida = []
    for item in catalogo:
        if item["dia"] != dia:
            continue
        if dia == 1 and item["variante"] in ("ingles", "espanhol") and item["variante"] != idioma:
            continue
        saida.append(item)
    if len(saida) != 45:
        raise ValueError(f"Rota dia={dia}, idioma={idioma} tem {len(saida)} itens; esperado: 45")
    if [item["numero_no_dia"] for item in saida] != list(range(1, 46)):
        raise ValueError(f"Numeração inconsistente na rota dia={dia}, idioma={idioma}")
    return saida


def injetar_metadados(resultado: dict[str, Any], itens: list[dict[str, Any]]) -> dict[str, Any]:
    por_id = {item["id"]: item for item in itens}
    for saida in resultado["itens"]:
        origem = por_id[saida["item_id"]]
        saida["dia"] = origem["dia"]
        saida["questao"] = origem["numero_no_dia"]
        saida["variante"] = origem["variante"]
        saida["gabarito_definitivo"] = origem["gabarito_definitivo"]
        saida["fonte_pdf"] = origem["pdf"]
        saida["diferenca_para_espelho"] = (
            "0 — é o próprio espelho oficial" if saida["validade"] == "valido" else None
        )
    return resultado


def gravar_json(caminho: Path, valor: Any) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(valor, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def percentual(valor: float | None) -> str:
    return "—" if valor is None else f"{valor * 100:.0f}%"


def intervalo(item: dict[str, Any]) -> str:
    valores = item["intervalo_acerto"]
    return "—" if valores is None else f"{valores[0] * 100:.0f}–{valores[1] * 100:.0f}%"


def faixa_pt(valor: str | None) -> str:
    return "não classificável" if valor is None else valor


def resumo_rota(nome: str, resultado: dict[str, Any]) -> dict[str, Any]:
    perfil = resultado["perfil_geral"]
    invalidos = sum(item["validade"] != "valido" for item in resultado["itens"])
    return {
        "rota": nome,
        "itens_logicos": len(resultado["itens"]),
        "validos": perfil["n_validos"],
        "nao_classificaveis": invalidos,
        "nota_media": perfil["media_nota_editorial"],
        "nota_mediana": perfil["mediana_nota_editorial"],
        "acerto_medio_previsto": perfil["media_acerto_previsto"],
        "distribuicao": perfil["distribuicao_faixas"],
    }


def tabela_itens(titulo: str, itens: list[dict[str, Any]]) -> str:
    linhas = [
        f"# {titulo}",
        "",
        "> `estimativa provisória` · selo `proxy SSA` · modelo `0.1.0-proxy-ssa`.",
        "",
        "| Questão | Variante | Área | Gab. | Validade | Dims. | Nota | Acerto (intervalo) | Faixa | Justificativa / ruído |",
        "|---:|---|---|---:|---|---:|---:|---:|---|---|",
    ]
    for item in itens:
        dims = "/".join(str(item["dimensoes"][nome]) for nome in NOMES_DIMENSOES)
        justificativa = item["dificuldade_legitima"]["evidencia"]
        detalhes = item.get("motivos_invalidade") or item.get("ruidos") or []
        if detalhes:
            justificativa += " Ruído: " + "; ".join(detalhes)
        justificativa = justificativa.replace("|", "\\|").replace("\n", " ")
        linhas.append(
            "| {q} | {variante} | {area} | {gab} | {validade} | {dims} | {nota} | "
            "{acerto} ({intervalo}) | {faixa} | {justificativa} |".format(
                q=item["questao"],
                variante=item["variante"],
                area=item["area"],
                gab=item["gabarito_definitivo"],
                validade=item["validade"],
                dims=dims,
                nota="—" if item["nota_editorial"] is None else item["nota_editorial"],
                acerto=percentual(item["acerto_previsto"]),
                intervalo=intervalo(item),
                faixa=faixa_pt(item["faixa"]),
                justificativa=justificativa,
            )
        )
    linhas += [
        "",
        "Ordem das dimensões: domínio de conteúdo / operação cognitiva / etapas dependentes / informação e representação / discriminação dos distratores.",
        "",
    ]
    return "\n".join(linhas)


def gerar_relatorio_geral(resumos: list[dict[str, Any]], resultados: dict[str, dict[str, Any]]) -> str:
    linhas = [
        "# Calibração do espelho SSA 1 — processo 2025",
        "",
        "## Resultado",
        "",
        "Foram reconciliadas as 90 posições lógicas dos dois dias e as duas versões das questões 20–23 do dia 1: 94 variantes analisadas. O dia 1 tem um perfil para a rota Inglês e outro para a rota Espanhol; cada rota continua com 45 questões.",
        "",
        "| Rota | Válidas | Não classificáveis | Nota média (0–10) | Acerto médio previsto |",
        "|---|---:|---:|---:|---:|",
    ]
    for resumo in resumos:
        linhas.append(
            f"| {resumo['rota']} | {resumo['validos']} | {resumo['nao_classificaveis']} | "
            f"{resumo['nota_media']:.2f} | {percentual(resumo['acerto_medio_previsto'])} |"
        )
    linhas += [
        "",
        "Os percentuais são **estimativas provisórias**, não taxas observadas de candidatos. Como a curva ENEM ainda não passou pelo conjunto retido e não há respostas anônimas do Guia do PAS, todos os itens válidos permanecem com confiança baixa e intervalo conservador.",
        "",
        "## Itens não classificáveis",
        "",
        "- Dia 1, Q43: erro factual. A banca manteve a hipótese de semeadura de nuvens para as enchentes de Dubai, mas o órgão meteorológico dos EAU informou que não houve operação durante o evento; análises meteorológicas também rejeitam esse nexo causal.",
        "- Dia 2, Q3, Q14, Q18 e Q19: anuladas no gabarito definitivo; as respostas oficiais aos recursos confirmam, respectivamente, imprecisão dos dados, resposta ausente, conteúdo fora do programa e resposta ausente.",
        "- Dia 2, Q26: erro conceitual/dimensional não corrigido no gabarito. A alternativa B imprime L=n·h, omite 2π e dá unidade J·s⁻¹ para h; a justificativa da banca não enfrenta esses pontos.",
        "",
        "## Leitura do perfil",
        "",
    ]
    for resumo in resumos:
        distribuicao = ", ".join(f"{faixa}: {n}" for faixa, n in resumo["distribuicao"].items())
        linhas.append(f"- **{resumo['rota']}** — {distribuicao}.")

    linhas += [
        "",
        "## Perfil por área",
        "",
    ]
    for nome, resultado in resultados.items():
        linhas += [
            f"### {nome}",
            "",
            "| Área | Itens | Válidos | Nota média | Acerto médio previsto |",
            "|---|---:|---:|---:|---:|",
        ]
        for nome_area, perfil in resultado["perfil_por_area"].items():
            linhas.append(
                f"| {nome_area} | {perfil['n_itens']} | {perfil['n_validos']} | "
                f"{perfil['media_nota_editorial']:.2f} | {percentual(perfil['media_acerto_previsto'])} |"
            )
        linhas.append("")

    linhas += [
        "## Picos editoriais",
        "",
    ]
    for nome, resultado in resultados.items():
        validos = [item for item in resultado["itens"] if item["nota_editorial"] is not None]
        maior = max(item["nota_editorial"] for item in validos)
        ids = ", ".join(item["item_id"] for item in validos if item["nota_editorial"] == maior)
        linhas.append(f"- **{nome}**: maior nota {maior}/10 em {ids}.")

    linhas += [
        "",
        "## Sequências de três ou mais itens na mesma faixa",
        "",
    ]
    for nome, resultado in resultados.items():
        sequencias = resultado["sequencias_de_tres_ou_mais"]
        if not sequencias:
            linhas.append(f"- **{nome}**: nenhuma.")
            continue
        texto = "; ".join(
            f"{item['inicio']}–{item['fim']} ({item['faixa']}, {item['comprimento']} itens)"
            for item in sequencias
        )
        linhas.append(f"- **{nome}**: {texto}.")

    linhas += [
        "",
        "## Fontes e versão",
        "",
        "- [Manual oficial do SSA 1 2025](https://processodeingresso.upe.pe.gov.br/processo2025/arquivos/ssa1_2025/MANUAL_SSA_1_2025_20240614.pdf).",
        "- [Gabarito definitivo do dia 1](https://processodeingresso.upe.pe.gov.br/processo2025/arquivos/ssa1_2025/GABARITO_DEFINITIVO-SSA1-1_DIA_20250103.pdf) e [gabarito definitivo do dia 2](https://processodeingresso.upe.pe.gov.br/processo2025/arquivos/ssa1_2025/GABARITO_DEFINITIVO-SSA1-2_DIA_20250103.pdf).",
        "- [Respostas aos recursos do dia 1](https://processodeingresso.upe.pe.gov.br/processo2025/arquivos/ssa1_2025/20250103_-_SSA_1_-_1_DIA_-_RESPOSTAS_RECURSOS.pdf) e [do dia 2](https://processodeingresso.upe.pe.gov.br/processo2025/arquivos/ssa1_2025/SSA1-2_-_DIA_-_RESPOSTAS-AOS-RECURSOS_20250103.pdf), consultadas em 23/07/2026.",
        "- Verificação da Q43: [National Centre of Meteorology dos EAU](https://www.thenationalnews.com/news/uae/2024/04/17/cloud-seeding-uae-rain-weather/) e [Royal Meteorological Society](https://www.rmets.org/metmatters/dubai-floods-and-cloud-seeding).",
        "- Verificação da Q26: [relação de Bohr L=n·h/(2π)](https://openstax.org/books/college-physics-ap-courses-2e/pages/30-3-bohrs-theory-of-the-hydrogen-atom) e [unidade J·s para h no NIST/CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf).",
        "- Modelo `0.1.0-proxy-ssa`; fontes `fontes-2026-07-23`; selo `proxy SSA`.",
        "- A prova é o próprio espelho. Por isso, a diferença para o espelho é zero por definição; os comparadores de cada registro são três itens oficiais da mesma área com nota editorial próxima.",
        "",
        "## Arquivos",
        "",
        "- `itens_dia1.md`: 49 variantes do primeiro dia, incluindo Inglês e Espanhol.",
        "- `itens_dia2.md`: 45 itens do segundo dia.",
        "- `itens.csv`: tabela completa para planilha.",
        "- `resultado_dia1_ingles.json`, `resultado_dia1_espanhol.json` e `resultado_dia2.json`: saídas integrais do motor.",
        "",
    ]
    return "\n".join(linhas)


def gravar_csv(caminho: Path, itens: list[dict[str, Any]]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    campos = [
        "item_id", "dia", "questao", "variante", "area", "gabarito_definitivo", "validade",
        *NOMES_DIMENSOES, "nota_editorial", "acerto_previsto", "intervalo_min",
        "intervalo_max", "faixa", "confianca", "comparadores", "ruidos", "justificativa",
        "versao_modelo", "versao_fontes",
    ]
    with caminho.open("w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for item in itens:
            intervalo_item = item["intervalo_acerto"] or [None, None]
            escritor.writerow(
                {
                    "item_id": item["item_id"],
                    "dia": item["dia"],
                    "questao": item["questao"],
                    "variante": item["variante"],
                    "area": item["area"],
                    "gabarito_definitivo": item["gabarito_definitivo"],
                    "validade": item["validade"],
                    **item["dimensoes"],
                    "nota_editorial": item["nota_editorial"],
                    "acerto_previsto": item["acerto_previsto"],
                    "intervalo_min": intervalo_item[0],
                    "intervalo_max": intervalo_item[1],
                    "faixa": item["faixa"],
                    "confianca": item["confianca"],
                    "comparadores": "; ".join(comp["item_id"] for comp in item["comparadores"]),
                    "ruidos": "; ".join(item["ruidos"]),
                    "justificativa": item["dificuldade_legitima"]["evidencia"],
                    "versao_modelo": item["versao_modelo"],
                    "versao_fontes": item["versao_fontes"],
                }
            )


def validar_saidas(
    catalogo: list[dict[str, Any]],
    rotas: dict[str, list[dict[str, Any]]],
    resultados: dict[str, dict[str, Any]],
) -> None:
    assert len(catalogo) == 94
    assert Counter(item["dia"] for item in catalogo) == {1: 49, 2: 45}
    assert all(len(itens) == 45 for itens in rotas.values())
    assert all(len(resultado["itens"]) == 45 for resultado in resultados.values())
    assert sum(not item["valido"] for item in catalogo) == 6
    assert all(
        item["gabarito_definitivo"] == "NULA"
        for item in catalogo
        if item["id"] in {"SSA1-2025-D2-Q03", "SSA1-2025-D2-Q14", "SSA1-2025-D2-Q18", "SSA1-2025-D2-Q19"}
    )
    for resultado in resultados.values():
        for item in resultado["itens"]:
            if item["validade"] == "valido":
                assert item["rotulo_acerto"] == "estimativa provisória"
                assert item["confianca"] == "baixa"
                assert 0 <= item["acerto_previsto"] <= 1
                assert len(item["comparadores"]) == 3
            else:
                assert item["acerto_previsto"] is None
                assert item["nota_editorial"] is None


def main() -> int:
    textos = ler_json(TEXTOS)
    modelo = ler_json(MODELO)
    catalogo = montar_catalogo(textos)
    rotas = {
        "Dia 1 — Inglês": rota(catalogo, 1, "ingles"),
        "Dia 1 — Espanhol": rota(catalogo, 1, "espanhol"),
        "Dia 2": rota(catalogo, 2),
    }
    nomes_arquivo = {
        "Dia 1 — Inglês": "dia1_ingles",
        "Dia 1 — Espanhol": "dia1_espanhol",
        "Dia 2": "dia2",
    }

    resultados: dict[str, dict[str, Any]] = {}
    for nome, itens in rotas.items():
        prova = {
            "prova_id": f"SSA1_2025_{nomes_arquivo[nome].upper()}",
            "itens": [para_motor(item) for item in itens],
        }
        gravar_json(BASE_PROCESSADA / f"entrada_{nomes_arquivo[nome]}.json", prova)
        resultado = injetar_metadados(calibrar_prova(prova, modelo), itens)
        resultados[nome] = resultado
        gravar_json(RELATORIOS / f"resultado_{nomes_arquivo[nome]}.json", resultado)

    validar_saidas(catalogo, rotas, resultados)

    por_id_saida: dict[str, dict[str, Any]] = {}
    for resultado in resultados.values():
        for item in resultado["itens"]:
            por_id_saida.setdefault(item["item_id"], item)
    itens_dia1 = [por_id_saida[item["id"]] for item in catalogo if item["dia"] == 1]
    itens_dia2 = [por_id_saida[item["id"]] for item in catalogo if item["dia"] == 2]

    gravar_json(BASE_PROCESSADA / "catalogo_julgamentos.json", catalogo)
    (RELATORIOS / "itens_dia1.md").parent.mkdir(parents=True, exist_ok=True)
    (RELATORIOS / "itens_dia1.md").write_text(
        tabela_itens("SSA 1 2025 — Dia 1", itens_dia1), encoding="utf-8"
    )
    (RELATORIOS / "itens_dia2.md").write_text(
        tabela_itens("SSA 1 2025 — Dia 2", itens_dia2), encoding="utf-8"
    )
    resumos = [resumo_rota(nome, resultado) for nome, resultado in resultados.items()]
    gravar_json(RELATORIOS / "resumo_rotas.json", resumos)
    (RELATORIOS / "relatorio_geral.md").write_text(
        gerar_relatorio_geral(resumos, resultados), encoding="utf-8"
    )
    gravar_csv(RELATORIOS / "itens.csv", itens_dia1 + itens_dia2)
    print(
        f"Calibração construída: {len(catalogo)} variantes; "
        f"{sum(item['valido'] for item in catalogo)} válidas; "
        f"{sum(not item['valido'] for item in catalogo)} não classificáveis."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
