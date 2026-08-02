# -*- coding: utf-8 -*-
"""
Gera o ESQUELETO do Simulado 2 (SSA 1), espelho do Processo 2026.

Fontes usadas para montar cada campo (ver ESQUELETO_SIM2_NOTAS.md):
- Matéria: fixa do espelho do Processo 2026
  (corpus/processed/ssa_upe/ssa1/processo_2026/metadados_itens.csv).
- Conteúdo planejado: campeões de frequência do raio-x SSA 1 (repetir o que mais cai)
  + cobertura da matriz oficial (triênio 2025/2027) para fechar as lacunas apontadas
  na AUDITORIA_ESQUELETO_SIM1 (o "gostinho diferente", baseado em dados).
- Obra: obras sugeridas do manual (triênio 2025/2027, p.31), na mesma proporção do SIM1
  (~4 obras em ~5 posições), rotacionadas para dar sabor diferente.
- Habilidade (alvo): habilidade BNCC que o item DEVE cobrar — alvo de planejamento,
  a validar na leitura do item real (mapeamento_habilidades_planilha.md).
- Ideia do item: DELIBERADAMENTE em branco (é a leva do coordenador).

Uso: python gerar_esqueleto_sim2.py
Saída: esqueleto_sim2_ssa1.csv (uma linha por item, Q01->Q90) e blocos prontos p/ colar.
"""
import csv, os

# num, dia, materia, conteudo_planejado, obra, habilidade_alvo, tempero
LINHAS = [
    # ---------------- DIA 1 ----------------
    (1,1,"Arte","Função social da arte — patrimônio material e imaterial de Pernambuco","","EM13LGG301 — analisar a arte como fenômeno cultural e patrimônio","gap: função social/patrimônio (ausente no SIM1)"),
    (2,1,"Português","Compreensão e interpretação textual (campo artístico-literário)","","EM13LP01 — inferir efeitos de sentido e recuperar informação","campeão"),
    (3,1,"Português","Leitura crítica de mídia — checagem de fatos e desinformação (fake news)","","EM13LP27 — avaliar confiabilidade e curadoria de informação","gap: campo jornalístico-midiático / leitura crítica"),
    (4,1,"Português","Interpretação de imagens, charges e tirinhas (multimodalidade)","","EM13LGG104 — relacionar linguagem verbal e visual","campeão"),
    (5,1,"Educação Física","Ginástica — condicionamento físico, benefícios e saúde","","EM13LGG202 — analisar práticas corporais e seus sentidos","campeão"),
    (6,1,"Português","Coesão textual — conectivos e sequenciação","","EM13LP03 — analisar mecanismos de coesão e coerência","campeão"),
    (7,1,"Português","Variação linguística — português brasileiro regional e social","","EM13LP08 — reconhecer variação e adequação ao contexto","campeão"),
    (8,1,"Educação Física","Lutas do Brasil — capoeira (Angola/Regional); luta x briga","","EM13LGG201 — compreender práticas corporais afro-brasileiras","gap: luta (SIM1 só tocou de leve)"),
    (9,1,"Português","Semântica — campo semântico e efeitos de sentido lexicais","","EM13LP08 — analisar efeitos lexicais e semânticos","gap: semântica"),
    (10,1,"Arte","Elementos formais das linguagens visuais — análise de obra","","EM13LGG302 — analisar elementos formais de uma obra","campeão"),
    (11,1,"Arte","Formas expressivas — danças e gêneros musicais pernambucanos (frevo/maracatu)","","EM13LGG303 — fruir e analisar formas expressivas regionais","tempero PE: dança/música (gap)"),
    (12,1,"Português","Gêneros de divulgação científica — leitura de dados/gráfico e confiabilidade","","EM13LP30 — analisar texto de divulgação científica e dados","gap: campo estudo/pesquisa"),
    (13,1,"Português","Argumentação — tese e tipos de argumento (campo da vida pública / texto legal)","","EM13LP15 — analisar argumentação em textos da vida pública","gap: argumentação / texto legal"),
    (14,1,"Português","Concordância verbal e nominal (análise linguística)","","EM13LP04 — empregar recursos gramaticais de concordância","campeão"),
    (15,1,"Português","Literatura — teatro e intertextualidade (humanismo)","Gil Vicente. Autos e farsas de Gil Vicente.","EM13LP46 — analisar obra literária e diálogos intertextuais","obra nova (não usada no SIM1)"),
    (16,1,"Arte","História da arte — arte moderna e contemporânea no Brasil e em Pernambuco","","EM13LGG304 — situar a obra no tempo e no espaço cultural","gap: história da arte"),
    (17,1,"Educação Física","Práticas corporais de aventura urbana — risco, segurança e espaços públicos","","EM13LGG203 — analisar práticas de aventura e ocupação urbana","gap: aventura urbana (ausente no SIM1)"),
    (18,1,"Português","Literatura — Arcadismo e lírica","Tomás Antônio Gonzaga. Marília de Dirceu & Cartas Chilenas.","EM13LP45 — analisar movimento literário e recursos líricos","obra nova (não usada no SIM1)"),
    (19,1,"Português","Literatura — literatura indígena e macrossistema em língua portuguesa","Daniel Munduruku. O Karaíba: uma História do pré-Brasil.","EM13LP49 — analisar produção de matriz indígena e ancestralidade","obra: matriz indígena"),
    (20,1,"Língua estrangeira","Leitura e compreensão — ideia principal e inferência lexical","","EM13LGG401 — ler e compreender textos em língua estrangeira","100% interpretação (Inglês/Espanhol)"),
    (21,1,"Língua estrangeira","Leitura e compreensão — posição do enunciador e argumentação","","EM13LGG402 — identificar ponto de vista e argumentos","interpretação"),
    (22,1,"Língua estrangeira","Conhecimento gramatical em contexto — tempos verbais e conectores","","EM13LGG403 — analisar recursos gramaticais no texto","gramática contextualizada"),
    (23,1,"Língua estrangeira","Leitura — gênero multimodal e aspectos socioculturais","","EM13LGG404 — relacionar texto e contexto sociocultural","interpretação"),
    (24,1,"Geografia","Introdução à Geografia — paisagem, conceitos e objeto de estudo","","EM13CHS106 — compreender conceitos e a produção do espaço","campeão (princípios)"),
    (25,1,"Geografia","Cartografia — coordenadas, escala e projeções","","EM13CHS101 — ler e interpretar linguagens cartográficas","campeão"),
    (26,1,"História","Introdução aos estudos históricos — fontes e trabalho do historiador","Antonio C. Olivieri e M. A. Villa (orgs.). Cronistas do Descobrimento.","EM13CHS101 — analisar fontes e a produção do conhecimento histórico","obra como texto-base (interdisciplinar) + gap fontes"),
    (27,1,"Filosofia","Origens da Filosofia — mito, senso comum e pré-socráticos","","EM13CHS102 — compreender a passagem do mito ao logos","campeão"),
    (28,1,"Geografia","Relações Terra-Sol — movimentos e suas consequências","","EM13CHS205 — relacionar dinâmicas naturais e sociais","campeão"),
    (29,1,"Filosofia","Sócrates, Platão e Aristóteles — ética e política","","EM13CHS603 — analisar concepções de ética e cidadania","campeão"),
    (30,1,"História","Surgimento da humanidade — povoamento das Américas e povos indígenas","","EM13CHS103 — analisar povoamento e agência dos povos originários","gap: agência dos povos originários"),
    (31,1,"Geografia","Geologia, relevo e solos","","EM13CHS205 — analisar processos da geografia física","campeão"),
    (32,1,"História","Antigo Oriente — Egito e Oriente Médio","","EM13CHS106 — comparar sociedades e suas organizações","campeão"),
    (33,1,"História","Civilização Grega — política e pensamento no Mediterrâneo","","EM13CHS106 — analisar formas de organização política antiga","campeão"),
    (34,1,"Geografia","Climatologia — tempo, clima e poluição atmosférica","","EM13CHS306 — relacionar clima, sociedade e impactos","campeão"),
    (35,1,"Geografia","Recursos hídricos e bacias hidrográficas","","EM13CHS206 — analisar uso e gestão dos recursos hídricos","campeão (hidrografia)"),
    (36,1,"Filosofia","Filosofias modernas — racionalismo e empirismo (Descartes/Locke)","","EM13CHS102 — comparar correntes do pensamento moderno","gap: filosofia moderna"),
    (37,1,"História","Civilização Romana — sociedade e religiosidades; romanos na África","","EM13CHS106 — analisar sociedades e religiosidades antigas","tempero: África mediterrânica"),
    (38,1,"História","Europa medieval — sociedades, poder e religiosidades","","EM13CHS106 — analisar estruturas da Europa medieval","campeão"),
    (39,1,"Geografia","Biosfera, biomas e vegetação","","EM13CHS206 — relacionar biomas e dinâmicas ambientais","tempero: biomas (pouco coberto)"),
    (40,1,"História","Cidades e comércio na Europa e Afro-Ásia (séc. IV–XV)","","EM13CHS106 — analisar redes de comércio e trocas culturais","gap: Afro-Ásia / comércio"),
    (41,1,"Geografia","Questão ambiental, gestão e sustentabilidade — saneamento","","EM13CHS306 — avaliar problemas ambientais e sustentabilidade","campeão"),
    (42,1,"Sociologia","Introdução à Sociologia — o olhar sociológico e o estranhamento","","EM13CHS101 — compreender o olhar das ciências sociais","campeão"),
    (43,1,"Filosofia","Filosofia e questões contemporâneas — mídias, fake news e ideologia","","EM13CHS502 — analisar dilemas ético-políticos contemporâneos","gap: filosofia contemporânea"),
    (44,1,"História","Império Muçulmano — sociedades islâmicas, viajantes e relações interculturais","","EM13CHS106 — analisar o mundo islâmico e trocas interculturais","gap: Império Muçulmano / viajantes"),
    (45,1,"Sociologia","Cultura, diversidade e identidade (antropologia)","","EM13CHS502 — analisar cultura, identidade e diversidade","campeão"),
    # ---------------- DIA 2 ----------------
    (46,2,"Matemática","Razão, proporção e regra de três","","EM13MAT303 — resolver problemas com razões e proporções","campeão #1 (freq. 10)"),
    (47,2,"Matemática","Porcentagem e variação percentual","","EM13MAT203 — resolver problemas de porcentagem","campeão"),
    (48,2,"Matemática","Matemática financeira — juros e descontos","","EM13MAT203 — aplicar porcentagem em contexto financeiro","campeão"),
    (49,2,"Matemática","Expressões algébricas e produtos notáveis","","EM13MAT101 — operar com expressões algébricas","base"),
    (50,2,"Matemática","Equações e sistemas do 1º grau","","EM13MAT301 — resolver e interpretar sistemas do 1º grau","gap: sistemas"),
    (51,2,"Matemática","Equação do 2º grau — situação-problema","","EM13MAT301 — resolver equações do 2º grau em contexto","base"),
    (52,2,"Matemática","Função afim — modelagem","","EM13MAT302 — modelar situações com função afim","campeão (funções)"),
    (53,2,"Matemática","Função afim — leitura e construção de gráfico","","EM13MAT302 — relacionar função afim e sua representação","campeão"),
    (54,2,"Matemática","Função quadrática — máximos e mínimos","","EM13MAT304 — analisar a função quadrática","campeão (freq. 9)"),
    (55,2,"Matemática","Função quadrática — raízes e gráfico","","EM13MAT304 — interpretar raízes e concavidade","campeão"),
    (56,2,"Matemática","Função exponencial — crescimento e decaimento","","EM13MAT304 — modelar com função exponencial","campeão (freq. 4)"),
    (57,2,"Matemática","Progressão aritmética (PA)","","EM13MAT507 — reconhecer e aplicar padrões de PA","campeão (freq. 8)"),
    (58,2,"Matemática","Progressão geométrica (PG)","","EM13MAT507 — reconhecer e aplicar padrões de PG","par do campeão PA"),
    (59,2,"Matemática","Grandezas e medidas — conversões, SI e notação científica","","EM13MAT201 — converter e estimar grandezas","base"),
    (60,2,"Matemática","Área e perímetro de figuras planas","","EM13MAT308 — resolver problemas de área e perímetro","campeão (quadriláteros)"),
    (61,2,"Matemática","Volume do paralelepípedo retângulo","","EM13MAT507 — calcular volume em situação-problema","gap: volume (audit)"),
    (62,2,"Matemática","Grandezas proporcionais — regra de três composta","","EM13MAT303 — aplicar proporcionalidade composta","campeão"),
    (63,2,"Matemática","Estatística — média, moda e mediana","","EM13MAT406 — interpretar medidas de tendência central","campeão (freq. 6)"),
    (64,2,"Matemática","Estatística — interpretação de gráficos e tabelas","","EM13MAT316 — ler criticamente representações estatísticas","campeão (freq. 5)"),
    (65,2,"Matemática","Estatística — amplitude, variância e desvio padrão (dispersão)","","EM13MAT406 — comparar distribuições pela dispersão","gap: dispersão (audit)"),
    (66,2,"Matemática","Probabilidade — espaço amostral e eventos","","EM13MAT311 — calcular probabilidade em situação-problema","gap: probabilidade (audit)"),
    (67,2,"Matemática","Modelagem com funções (situação-problema interdisciplinar)","","EM13MAT302 — modelar fenômeno com função adequada","curinga interdisciplinar"),
    (68,2,"Física","Conhecimentos básicos — grandezas, vetores e notação científica","","EM13CNT101 — operar com grandezas e vetores","base"),
    (69,2,"Biologia","Bioquímica — água, sais, carboidratos, lipídios e proteínas","","EM13CNT201 — relacionar biomoléculas e funções vitais","campeão"),
    (70,2,"Química","Propriedades da matéria — estados e separação de misturas","","EM13CNT104 — analisar propriedades e transformações da matéria","campeão"),
    (71,2,"Biologia","Citologia — organelas e membranas","","EM13CNT201 — relacionar estrutura e função celular","campeão"),
    (72,2,"Biologia","Metabolismo energético — respiração e fotossíntese","","EM13CNT202 — analisar fluxos de matéria e energia na célula","campeão"),
    (73,2,"Física","Cinemática — MU e MUV","","EM13CNT101 — descrever movimentos por gráficos e equações","campeão"),
    (74,2,"Física","Cinemática — lançamentos e movimento circular","","EM13CNT101 — analisar movimentos em duas dimensões","campeão"),
    (75,2,"Biologia","Origem da vida — hipóteses, experimentos e método científico","","EM13CNT203 — avaliar hipóteses sobre a origem da vida","gap: método científico como operação"),
    (76,2,"Biologia","Reprodução e embriologia animal","","EM13CNT202 — relacionar reprodução e desenvolvimento","base"),
    (77,2,"Física","Dinâmica — Leis de Newton e forças","","EM13CNT205 — aplicar as leis de Newton","campeão"),
    (78,2,"Química","Modelos atômicos e periodicidade (tabela periódica)","","EM13CNT101 — relacionar estrutura atômica e propriedades","campeão"),
    (79,2,"Química","Ligações químicas, geometria molecular e polaridade","","EM13CNT101 — relacionar ligações e propriedades das substâncias","campeão"),
    (80,2,"Física","Matéria e energia — trabalho, potência e conservação","","EM13CNT205 — aplicar conservação de energia","tempero: bloco pouco coberto"),
    (81,2,"Química","Funções inorgânicas — ácidos, bases, sais e óxidos","","EM13CNT301 — analisar funções inorgânicas no cotidiano","campeão"),
    (82,2,"Biologia","Ecologia — relações ecológicas e cadeias alimentares","","EM13CNT206 — analisar relações ecológicas e fluxo de energia","gap: ecologia (audit)"),
    (83,2,"Química","Transformações químicas — reações, balanceamento e estequiometria","","EM13CNT301 — quantificar transformações químicas","gap: balanceamento/estequiometria"),
    (84,2,"Física","Hidrostática — pressão, Stevin e empuxo (Arquimedes)","","EM13CNT205 — aplicar princípios da hidrostática","gap: hidrostática (audit)"),
    (85,2,"Química","Radioatividade e carbono-14","","EM13CNT102 — analisar radioatividade e suas aplicações","gap: radioatividade (audit)"),
    (86,2,"Biologia","Ecologia e meio ambiente — ciclos, ação antrópica e sustentabilidade","","EM13CNT206 — avaliar impactos ambientais e sustentabilidade","gap: meio ambiente (audit)"),
    (87,2,"Física","Gravitação universal — Leis de Kepler","","EM13CNT204 — relacionar gravitação e movimento dos astros","campeão"),
    (88,2,"Biologia","Divisão celular — mitose e meiose","","EM13CNT201 — relacionar divisão celular e continuidade da vida","campeão"),
    (89,2,"Física","Matéria e energia — quantidade de movimento, impulso e colisões","","EM13CNT205 — aplicar conservação da quantidade de movimento","tempero"),
    (90,2,"Biologia","Aspectos sociais da Biologia — ISTs, saúde e primeiros socorros","","EM13CNT304 — relacionar biologia, saúde e sociedade","campeão"),
]

# Habilidade SECUNDÁRIA por item (alvo, a validar no item real). A principal está em LINHAS.
# Duas habilidades por questão = "principal · secundária".
SECUNDARIA = {
    1:"EM13LGG304 — situar a produção no contexto histórico-cultural",
    2:"EM13LP02 — aplicar estratégias de leitura",
    3:"EM13LGG105 — analisar interesses e ideologias na mídia",
    4:"EM13LP10 — analisar recursos multissemióticos",
    5:"EM13LGG204 — refletir sobre saúde e cultura corporal",
    6:"EM13LP04 — empregar recursos de articulação textual",
    7:"EM13LGG204 — respeitar e analisar variedades linguísticas",
    8:"EM13LGG202 — analisar sentidos das práticas corporais",
    9:"EM13LP02 — inferir sentidos no texto",
    10:"EM13LGG301 — fruir e analisar produções artísticas",
    11:"EM13LGG304 — reconhecer patrimônio cultural regional",
    12:"EM13LP32 — analisar dados, gráficos e confiabilidade",
    13:"EM13LP16 — posicionar-se criticamente em debate público",
    14:"EM13LP05 — analisar recursos da norma-padrão",
    15:"EM13LP48 — relacionar literatura e outras artes",
    16:"EM13LGG302 — analisar elementos formais da obra",
    17:"EM13LGG204 — refletir sobre risco, saúde e espaço público",
    18:"EM13LP47 — analisar o estilo de época",
    19:"EM13LP52 — valorizar literaturas de matrizes indígena e africana",
    20:"EM13LGG403 — mobilizar conhecimento gramatical na leitura",
    21:"EM13LGG401 — compreender o texto em língua estrangeira",
    22:"EM13LGG401 — compreender o texto em língua estrangeira",
    23:"EM13LGG402 — identificar sentidos socioculturais",
    24:"EM13CHS205 — analisar relações sociedade-natureza",
    25:"EM13CHS106 — usar escalas e linguagens de representação",
    26:"EM13CHS102 — analisar a produção do conhecimento histórico",
    27:"EM13CHS101 — identificar o olhar e o método filosófico",
    28:"EM13CHS206 — relacionar fenômenos naturais e sociais",
    29:"EM13CHS502 — analisar cidadania e vida política",
    30:"EM13CHS101 — trabalhar com fontes e temporalidades",
    31:"EM13CHS206 — analisar dinâmicas ambientais",
    32:"EM13CHS101 — comparar temporalidades e sociedades",
    33:"EM13CHS502 — analisar formas de poder e política",
    34:"EM13CHS206 — avaliar impactos ambientais",
    35:"EM13CHS306 — avaliar a gestão de recursos hídricos",
    36:"EM13CHS101 — comparar correntes do pensamento",
    37:"EM13CHS101 — analisar diversidade cultural e religiosa",
    38:"EM13CHS102 — analisar religiosidades e poder medieval",
    39:"EM13CHS306 — relacionar biodiversidade e sociedade",
    40:"EM13CHS205 — analisar territórios, redes e trocas",
    41:"EM13CHS206 — avaliar sustentabilidade e saneamento",
    42:"EM13CHS502 — analisar processos e instituições sociais",
    43:"EM13CHS503 — analisar mídias, cidadania e diversidade",
    44:"EM13CHS205 — analisar fronteiras e trocas culturais",
    45:"EM13CHS503 — valorizar a diversidade e combater preconceitos",
    46:"EM13MAT314 — resolver problemas com grandezas proporcionais",
    47:"EM13MAT303 — aplicar proporcionalidade",
    48:"EM13MAT303 — aplicar proporções e taxas",
    49:"EM13MAT301 — resolver equações do 1º e 2º grau",
    50:"EM13MAT302 — interpretar soluções de sistemas",
    51:"EM13MAT304 — relacionar com a função quadrática",
    52:"EM13MAT101 — interpretar taxa de variação",
    53:"EM13MAT401 — converter entre representações",
    54:"EM13MAT302 — modelar situação com função",
    55:"EM13MAT401 — relacionar gráfico e expressão",
    56:"EM13MAT403 — analisar crescimento/decaimento",
    57:"EM13MAT101 — reconhecer padrões numéricos",
    58:"EM13MAT403 — relacionar PG e função exponencial",
    59:"EM13MAT308 — estimar e converter medidas",
    60:"EM13MAT309 — resolver com unidades de medida",
    61:"EM13MAT309 — converter unidades de volume/capacidade",
    62:"EM13MAT314 — modelar proporcionalidade composta",
    63:"EM13MAT316 — ler representações estatísticas",
    64:"EM13MAT406 — interpretar medidas a partir do gráfico",
    65:"EM13MAT316 — comparar conjuntos de dados",
    66:"EM13MAT312 — resolver por contagem/combinatória",
    67:"EM13MAT101 — interpretar o contexto do problema",
    68:"EM13CNT205 — representar grandezas e vetores",
    69:"EM13CNT304 — relacionar composição química e saúde",
    70:"EM13CNT301 — analisar substâncias e misturas",
    71:"EM13CNT202 — relacionar estrutura e função celular",
    72:"EM13CNT201 — relacionar biomoléculas e energia",
    73:"EM13CNT205 — usar modelos matemáticos do movimento",
    74:"EM13CNT205 — aplicar composição de movimentos",
    75:"EM13CNT301 — argumentar com base em evidências",
    76:"EM13CNT202 — relacionar processos celulares",
    77:"EM13CNT101 — operar com forças e vetores",
    78:"EM13CNT104 — relacionar modelo atômico e propriedades",
    79:"EM13CNT104 — relacionar estrutura e propriedades",
    80:"EM13CNT301 — analisar transformações de energia",
    81:"EM13CNT306 — relacionar funções inorgânicas e ambiente",
    82:"EM13CNT306 — avaliar interferências nos ecossistemas",
    83:"EM13CNT207 — analisar pureza e rendimento",
    84:"EM13CNT205 — aplicar modelos da hidrostática",
    85:"EM13CNT307 — avaliar riscos e aplicações da radiação",
    86:"EM13CNT309 — propor ações de sustentabilidade",
    87:"EM13CNT205 — usar modelos matemáticos da gravitação",
    88:"EM13CNT202 — relacionar divisão celular e hereditariedade",
    89:"EM13CNT205 — aplicar conservação da quantidade de movimento",
    90:"EM13CNT207 — avaliar informação para decisões de saúde",
}

def hab_completa(n, hab):
    sec = SECUNDARIA.get(n, "")
    return f"{hab} (principal) · {sec} (secundária)" if sec else hab

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "esqueleto_sim2_ssa1.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Item","Nº","Dia","Matéria","Conteúdo planejado",
                    "Ideia do item","Obra","Habilidades (alvo)","Nota (tempero/frequência)"])
        for n,dia,mat,cont,obra,hab,temp in LINHAS:
            w.writerow([f"SIM2-Q{n:02d}", n, dia, mat, cont, "", obra, hab_completa(n,hab), temp])
    assert len(LINHAS) == 90, f"esperado 90, obtido {len(LINHAS)}"
    # contagem por matéria (conferência com o espelho 2026)
    from collections import Counter
    c = Counter(l[2] for l in LINHAS)
    print("CSV:", out)
    print("Itens:", len(LINHAS))
    print("Por matéria:", dict(c))
    obras = [(l[0], l[6]) for l in LINHAS if l[4]]
    print("Obras (%d posições):" % len(obras))
    for n,o in obras:
        print("  Q%02d: %s" % (n, o))

if __name__ == "__main__":
    main()
