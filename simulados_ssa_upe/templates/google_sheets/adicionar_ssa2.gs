/**
 * Acrescenta o SSA 2 ao controle "control_ssa_1_e_2".
 *
 * O que faz:
 *  1. Cria a aba "ITENS SSA2" duplicando a aba ITENS (herda cores, larguras,
 *     caixas de selecao, validacoes e formatacao condicional) e a preenche com
 *     os 180 itens: SSA2V1-Q01..Q90 (espelho Processo 2025) e
 *     SSA2V2-Q01..Q90 (espelho Processo 2026).
 *     Colunas A-E (referencia) e P (Observacoes = frente/conteudo do raio-x)
 *     vem prontas; F-K ficam em branco para o coordenador organizar.
 *     As formulas de Criador (L) e R$ (O) sao copiadas da propria aba ITENS.
 *  2. Acrescenta na aba PESSOAS quatro colunas novas (itens feitos e valor de
 *     cada versao do SSA 2) e passa o "Total base" a somar S1 + S2 + SSA2 V1 +
 *     SSA2 V2, mantendo bonus, pago e linha de totais funcionando.
 *
 * E idempotente: rodar de novo nao duplica aba nem colunas e nao apaga o que
 * o coordenador ja tiver digitado na aba ITENS SSA2.
 *
 * Rode a funcao adicionarSSA2.
 */

// Nomes aceitos para cada aba (o coordenador renomeia as abas com o tempo).
var SSA2_ABA_ITENS = ['ITENS', 'SSA1', 'SSA 1'];
var SSA2_ABA = ['ITENS SSA2', 'SSA2', 'SSA 2'];
var SSA2_ABA_PESSOAS = ['PESSOAS'];
var SSA2_N_ITENS = 180;
var SSA2_N_COLS = 16;            // A..P
var SSA2_VALOR_ITEM = 30;
var SSA2_PRIMEIRA_PESSOA = 2;
var SSA2_ULTIMA_PESSOA = 31;

var SSA2_CABECALHOS = [
  'Itens feitos SSA2 V1',
  'Valor SSA2 V1 (R$)',
  'Itens feitos SSA2 V2',
  'Valor SSA2 V2 (R$)'
];

// [ID, Prova-espelho, Item, Print, Materia, Observacoes]
var SSA2_DADOS = [
  ["SSA2V1-Q01", "SSA 2 — Processo 2025", 1, "01_portugues_ssa2_2025.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V1-Q02", "SSA 2 — Processo 2025", 2, "02_portugues_ssa2_2025.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V1-Q03", "SSA 2 — Processo 2025", 3, "03_portugues_ssa2_2025.png", "Português", "Argumentação"],
  ["SSA2V1-Q04", "SSA 2 — Processo 2025", 4, "04_portugues_ssa2_2025.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V1-Q05", "SSA 2 — Processo 2025", 5, "05_portugues_ssa2_2025.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V1-Q06", "SSA 2 — Processo 2025", 6, "06_portugues_ssa2_2025.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V1-Q07", "SSA 2 — Processo 2025", 7, "07_sociologia_ssa2_2025.png", "Sociologia", "Questão indígena e Meio ambiente"],
  ["SSA2V1-Q08", "SSA 2 — Processo 2025", 8, "08_portugues_ssa2_2025.png", "Português", "Romantismo"],
  ["SSA2V1-Q09", "SSA 2 — Processo 2025", 9, "09_arte_ssa2_2025.png", "Arte", "História da música"],
  ["SSA2V1-Q10", "SSA 2 — Processo 2025", 10, "10_geografia_ssa2_2025.png", "Geografia", "Questão ambiental e Saneamento básico"],
  ["SSA2V1-Q11", "SSA 2 — Processo 2025", 11, "11_portugues_ssa2_2025.png", "Português", "Simbolismo e Parnasianismo"],
  ["SSA2V1-Q12", "SSA 2 — Processo 2025", 12, "12_portugues_ssa2_2025.png", "Português", "Simbolismo e Parnasianismo"],
  ["SSA2V1-Q13", "SSA 2 — Processo 2025", 13, "13_portugues_ssa2_2025.png", "Português", "Simbolismo e Parnasianismo"],
  ["SSA2V1-Q14", "SSA 2 — Processo 2025", 14, "14_portugues_ssa2_2025.png", "Português", "Simbolismo e Parnasianismo"],
  ["SSA2V1-Q15", "SSA 2 — Processo 2025", 15, "15_arte_ssa2_2025.png", "Arte", "História da música"],
  ["SSA2V1-Q16", "SSA 2 — Processo 2025", 16, "16_sociologia_ssa2_2025.png", "Sociologia", "Juventude, cultura e meios de comunicação"],
  ["SSA2V1-Q17", "SSA 2 — Processo 2025", 17, "17_sociologia_ssa2_2025.png", "Sociologia", "Juventude, cultura e meios de comunicação"],
  ["SSA2V1-Q18", "SSA 2 — Processo 2025", 18, "18_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q19", "SSA 2 — Processo 2025", 19, "19_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q20", "SSA 2 — Processo 2025", 20, "20_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q21", "SSA 2 — Processo 2025", 21, "21_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q22", "SSA 2 — Processo 2025", 22, "22_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q23", "SSA 2 — Processo 2025", 23, "23_lingua_estrangeira_ssa2_2025.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V1-Q24", "SSA 2 — Processo 2025", 24, "24_geografia_ssa2_2025.png", "Geografia", "Oriente Médio"],
  ["SSA2V1-Q25", "SSA 2 — Processo 2025", 25, "25_historia_ssa2_2025.png", "História", "Período Regencial e Revoltas Regenciais"],
  ["SSA2V1-Q26", "SSA 2 — Processo 2025", 26, "26_sociologia_ssa2_2025.png", "Sociologia", "Antropologia e cultura"],
  ["SSA2V1-Q27", "SSA 2 — Processo 2025", 27, "27_arte_ssa2_2025.png", "Arte", "Arte Barroca"],
  ["SSA2V1-Q28", "SSA 2 — Processo 2025", 28, "28_sociologia_ssa2_2025.png", "Sociologia", "Max Weber e Karl Marx"],
  ["SSA2V1-Q29", "SSA 2 — Processo 2025", 29, "29_geografia_ssa2_2025.png", "Geografia", "Geopolítica da África"],
  ["SSA2V1-Q30", "SSA 2 — Processo 2025", 30, "30_geografia_ssa2_2025.png", "Geografia", "Economia Brasileira"],
  ["SSA2V1-Q31", "SSA 2 — Processo 2025", 31, "31_historia_ssa2_2025.png", "História", "História da África"],
  ["SSA2V1-Q32", "SSA 2 — Processo 2025", 32, "32_sociologia_ssa2_2025.png", "Sociologia", "Juventude, cultura e meios de comunicação"],
  ["SSA2V1-Q33", "SSA 2 — Processo 2025", 33, "33_sociologia_ssa2_2025.png", "Sociologia", "Questão indígena e Meio ambiente"],
  ["SSA2V1-Q34", "SSA 2 — Processo 2025", 34, "34_historia_ssa2_2025.png", "História", "Os povos originários"],
  ["SSA2V1-Q35", "SSA 2 — Processo 2025", 35, "35_sociologia_ssa2_2025.png", "Sociologia", "Construção étnico-racial do Brasil e o Racismo estrutural"],
  ["SSA2V1-Q36", "SSA 2 — Processo 2025", 36, "36_historia_ssa2_2025.png", "História", "Formação dos Estados Nacionais"],
  ["SSA2V1-Q37", "SSA 2 — Processo 2025", 37, "37_sociologia_ssa2_2025.png", "Sociologia", "Construção étnico-racial do Brasil e o Racismo estrutural"],
  ["SSA2V1-Q38", "SSA 2 — Processo 2025", 38, "38_geografia_ssa2_2025.png", "Geografia", "Geopolítica da América Latina"],
  ["SSA2V1-Q39", "SSA 2 — Processo 2025", 39, "39_sociologia_ssa2_2025.png", "Sociologia", "Desigualdade, inclusão social e trabalho"],
  ["SSA2V1-Q40", "SSA 2 — Processo 2025", 40, "40_sociologia_ssa2_2025.png", "Sociologia", "Questão indígena e Meio ambiente"],
  ["SSA2V1-Q41", "SSA 2 — Processo 2025", 41, "41_historia_ssa2_2025.png", "História", "Primeira República"],
  ["SSA2V1-Q42", "SSA 2 — Processo 2025", 42, "42_geografia_ssa2_2025.png", "Geografia", "Questão ambiental e Saneamento básico"],
  ["SSA2V1-Q43", "SSA 2 — Processo 2025", 43, "43_sociologia_ssa2_2025.png", "Sociologia", "Política, poder e Estado"],
  ["SSA2V1-Q44", "SSA 2 — Processo 2025", 44, "44_historia_ssa2_2025.png", "História", "O Sistema Escravagista"],
  ["SSA2V1-Q45", "SSA 2 — Processo 2025", 45, "45_sociologia_ssa2_2025.png", "Sociologia", "Questão indígena e Meio ambiente"],
  ["SSA2V1-Q46", "SSA 2 — Processo 2025", 46, "46_matematica_ssa2_2025.png", "Matemática", "Progressão geométrica"],
  ["SSA2V1-Q47", "SSA 2 — Processo 2025", 47, "47_matematica_ssa2_2025.png", "Matemática", "Razão, proporção e regra de 3"],
  ["SSA2V1-Q48", "SSA 2 — Processo 2025", 48, "48_matematica_ssa2_2025.png", "Matemática", "Razão, proporção e regra de 3"],
  ["SSA2V1-Q49", "SSA 2 — Processo 2025", 49, "49_matematica_ssa2_2025.png", "Matemática", "Razão, proporção e regra de 3"],
  ["SSA2V1-Q50", "SSA 2 — Processo 2025", 50, "50_matematica_ssa2_2025.png", "Matemática", "Potenciação"],
  ["SSA2V1-Q51", "SSA 2 — Processo 2025", 51, "51_matematica_ssa2_2025.png", "Matemática", "Circunferência"],
  ["SSA2V1-Q52", "SSA 2 — Processo 2025", 52, "52_matematica_ssa2_2025.png", "Matemática", "Introdução à Análise Combinatória - PFC"],
  ["SSA2V1-Q53", "SSA 2 — Processo 2025", 53, "53_matematica_ssa2_2025.png", "Matemática", "Aplicações com juros"],
  ["SSA2V1-Q54", "SSA 2 — Processo 2025", 54, "54_matematica_ssa2_2025.png", "Matemática", "Aplicações com juros"],
  ["SSA2V1-Q55", "SSA 2 — Processo 2025", 55, "55_matematica_ssa2_2025.png", "Matemática", "Esferas"],
  ["SSA2V1-Q56", "SSA 2 — Processo 2025", 56, "56_matematica_ssa2_2025.png", "Matemática", "Medidas de tendência central"],
  ["SSA2V1-Q57", "SSA 2 — Processo 2025", 57, "57_matematica_ssa2_2025.png", "Matemática", "Polígonos"],
  ["SSA2V1-Q58", "SSA 2 — Processo 2025", 58, "58_matematica_ssa2_2025.png", "Matemática", "Logaritmo"],
  ["SSA2V1-Q59", "SSA 2 — Processo 2025", 59, "59_matematica_ssa2_2025.png", "Matemática", "Pirâmides"],
  ["SSA2V1-Q60", "SSA 2 — Processo 2025", 60, "60_matematica_ssa2_2025.png", "Matemática", "Porcentagem, Aumentos e Descontos"],
  ["SSA2V1-Q61", "SSA 2 — Processo 2025", 61, "61_matematica_ssa2_2025.png", "Matemática", "Função Logarítmica"],
  ["SSA2V1-Q62", "SSA 2 — Processo 2025", 62, "62_matematica_ssa2_2025.png", "Matemática", "Função afim"],
  ["SSA2V1-Q63", "SSA 2 — Processo 2025", 63, "63_matematica_ssa2_2025.png", "Matemática", "Permutação e Arranjo"],
  ["SSA2V1-Q64", "SSA 2 — Processo 2025", 64, "64_matematica_ssa2_2025.png", "Matemática", "Cilindros"],
  ["SSA2V1-Q65", "SSA 2 — Processo 2025", 65, "65_matematica_ssa2_2025.png", "Matemática", "Combinação"],
  ["SSA2V1-Q66", "SSA 2 — Processo 2025", 66, "66_matematica_ssa2_2025.png", "Matemática", "Prismas"],
  ["SSA2V1-Q67", "SSA 2 — Processo 2025", 67, "67_matematica_ssa2_2025.png", "Matemática", "Razão, proporção e regra de 3"],
  ["SSA2V1-Q68", "SSA 2 — Processo 2025", 68, "68_biologia_ssa2_2025.png", "Biologia", "Taxonomia e Filogenética"],
  ["SSA2V1-Q69", "SSA 2 — Processo 2025", 69, "69_biologia_ssa2_2025.png", "Biologia", "Briófitas, Pteridófitas e Gimnospermas"],
  ["SSA2V1-Q70", "SSA 2 — Processo 2025", 70, "70_fisica_ssa2_2025.png", "Física", "Calor e troca de calor"],
  ["SSA2V1-Q71", "SSA 2 — Processo 2025", 71, "71_quimica_ssa2_2025.png", "Química", "Titulação"],
  ["SSA2V1-Q72", "SSA 2 — Processo 2025", 72, "72_fisica_ssa2_2025.png", "Física", "Leis da termodinâmica"],
  ["SSA2V1-Q73", "SSA 2 — Processo 2025", 73, "73_fisica_ssa2_2025.png", "Física", "Calor e troca de calor"],
  ["SSA2V1-Q74", "SSA 2 — Processo 2025", 74, "74_quimica_ssa2_2025.png", "Química", "Química ambiental"],
  ["SSA2V1-Q75", "SSA 2 — Processo 2025", 75, "75_quimica_ssa2_2025.png", "Química", "Propriedades coligativas"],
  ["SSA2V1-Q76", "SSA 2 — Processo 2025", 76, "76_biologia_ssa2_2025.png", "Biologia", "Angiospermas"],
  ["SSA2V1-Q77", "SSA 2 — Processo 2025", 77, "77_fisica_ssa2_2025.png", "Física", "Máquinas Térmicas"],
  ["SSA2V1-Q78", "SSA 2 — Processo 2025", 78, "78_quimica_ssa2_2025.png", "Química", "Cinética química"],
  ["SSA2V1-Q79", "SSA 2 — Processo 2025", 79, "79_biologia_ssa2_2025.png", "Biologia", "Vírus e Viroses"],
  ["SSA2V1-Q80", "SSA 2 — Processo 2025", 80, "80_fisica_ssa2_2025.png", "Física", "Calor e troca de calor"],
  ["SSA2V1-Q81", "SSA 2 — Processo 2025", 81, "81_biologia_ssa2_2025.png", "Biologia", "Sistema Digestório"],
  ["SSA2V1-Q82", "SSA 2 — Processo 2025", 82, "82_quimica_ssa2_2025.png", "Química", "Concentrações e soluções"],
  ["SSA2V1-Q83", "SSA 2 — Processo 2025", 83, "83_biologia_ssa2_2025.png", "Biologia", "Relações Ecológicas"],
  ["SSA2V1-Q84", "SSA 2 — Processo 2025", 84, "84_quimica_ssa2_2025.png", "Química", "Cinética química"],
  ["SSA2V1-Q85", "SSA 2 — Processo 2025", 85, "85_biologia_ssa2_2025.png", "Biologia", "Platelmintos, Nematelmintos e suas Parasitoses"],
  ["SSA2V1-Q86", "SSA 2 — Processo 2025", 86, "86_fisica_ssa2_2025.png", "Física", "Tubos sonoros e Cordas vibrantes"],
  ["SSA2V1-Q87", "SSA 2 — Processo 2025", 87, "87_fisica_ssa2_2025.png", "Física", "Fenômenos ondulatórios"],
  ["SSA2V1-Q88", "SSA 2 — Processo 2025", 88, "88_biologia_ssa2_2025.png", "Biologia", "Cordados - peixes e anfíbios"],
  ["SSA2V1-Q89", "SSA 2 — Processo 2025", 89, "89_quimica_ssa2_2025.png", "Química", "Equilíbrio químico e deslocamento"],
  ["SSA2V1-Q90", "SSA 2 — Processo 2025", 90, "90_biologia_ssa2_2025.png", "Biologia", "Artrópodes e Equinodermos"],
  ["SSA2V2-Q01", "SSA 2 — Processo 2026", 1, "01_portugues_ssa2_2026.png", "Português", "Outros gêneros textuais"],
  ["SSA2V2-Q02", "SSA 2 — Processo 2026", 2, "02_portugues_ssa2_2026.png", "Português", "Figuras de linguagem"],
  ["SSA2V2-Q03", "SSA 2 — Processo 2026", 3, "03_portugues_ssa2_2026.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V2-Q04", "SSA 2 — Processo 2026", 4, "04_portugues_ssa2_2026.png", "Português", "Romantismo"],
  ["SSA2V2-Q05", "SSA 2 — Processo 2026", 5, "05_portugues_ssa2_2026.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V2-Q06", "SSA 2 — Processo 2026", 6, "06_educacao_fisica_ssa2_2026.png", "Educação Física", "Esporte e benefícios para o indivíduo"],
  ["SSA2V2-Q07", "SSA 2 — Processo 2026", 7, "07_portugues_ssa2_2026.png", "Português", "Realismo e naturalismo"],
  ["SSA2V2-Q08", "SSA 2 — Processo 2026", 8, "08_portugues_ssa2_2026.png", "Português", "Figuras de linguagem"],
  ["SSA2V2-Q09", "SSA 2 — Processo 2026", 9, "09_portugues_ssa2_2026.png", "Português", "Morfologia"],
  ["SSA2V2-Q10", "SSA 2 — Processo 2026", 10, "10_educacao_fisica_ssa2_2026.png", "Educação Física", "Esporte e benefícios para o indivíduo"],
  ["SSA2V2-Q11", "SSA 2 — Processo 2026", 11, "11_portugues_ssa2_2026.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V2-Q12", "SSA 2 — Processo 2026", 12, "12_portugues_ssa2_2026.png", "Português", "Outros gêneros textuais"],
  ["SSA2V2-Q13", "SSA 2 — Processo 2026", 13, "13_geografia_ssa2_2026.png", "Geografia", "Atualidades"],
  ["SSA2V2-Q14", "SSA 2 — Processo 2026", 14, "14_portugues_ssa2_2026.png", "Português", "Romantismo"],
  ["SSA2V2-Q15", "SSA 2 — Processo 2026", 15, "15_portugues_ssa2_2026.png", "Português", "Romantismo"],
  ["SSA2V2-Q16", "SSA 2 — Processo 2026", 16, "16_portugues_ssa2_2026.png", "Português", "Romantismo"],
  ["SSA2V2-Q17", "SSA 2 — Processo 2026", 17, "17_portugues_ssa2_2026.png", "Português", "Compreensão e Interpretação textual"],
  ["SSA2V2-Q18", "SSA 2 — Processo 2026", 18, "18_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q19", "SSA 2 — Processo 2026", 19, "19_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q20", "SSA 2 — Processo 2026", 20, "20_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q21", "SSA 2 — Processo 2026", 21, "21_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q22", "SSA 2 — Processo 2026", 22, "22_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q23", "SSA 2 — Processo 2026", 23, "23_lingua_estrangeira_ssa2_2026.png", "Língua estrangeira", "Interpretação (Inglês/Espanhol)"],
  ["SSA2V2-Q24", "SSA 2 — Processo 2026", 24, "24_geografia_ssa2_2026.png", "Geografia", "Geopolítica da Europa e Ásia"],
  ["SSA2V2-Q25", "SSA 2 — Processo 2026", 25, "25_sociologia_ssa2_2026.png", "Sociologia", "Gênero e diversidade sexual"],
  ["SSA2V2-Q26", "SSA 2 — Processo 2026", 26, "26_sociologia_ssa2_2026.png", "Sociologia", "Construção étnico-racial do Brasil e o Racismo estrutural"],
  ["SSA2V2-Q27", "SSA 2 — Processo 2026", 27, "27_historia_ssa2_2026.png", "História", "Período Regencial e Revoltas Regenciais"],
  ["SSA2V2-Q28", "SSA 2 — Processo 2026", 28, "28_geografia_ssa2_2026.png", "Geografia", "Questão ambiental e Saneamento básico"],
  ["SSA2V2-Q29", "SSA 2 — Processo 2026", 29, "29_sociologia_ssa2_2026.png", "Sociologia", "Juventude, cultura e meios de comunicação"],
  ["SSA2V2-Q30", "SSA 2 — Processo 2026", 30, "30_historia_ssa2_2026.png", "História", "O Sistema Escravagista"],
  ["SSA2V2-Q31", "SSA 2 — Processo 2026", 31, "31_historia_ssa2_2026.png", "História", "Período Regencial e Revoltas Regenciais"],
  ["SSA2V2-Q32", "SSA 2 — Processo 2026", 32, "32_geografia_ssa2_2026.png", "Geografia", "Geopolítica da África"],
  ["SSA2V2-Q33", "SSA 2 — Processo 2026", 33, "33_sociologia_ssa2_2026.png", "Sociologia", "Desigualdade, inclusão social e trabalho"],
  ["SSA2V2-Q34", "SSA 2 — Processo 2026", 34, "34_historia_ssa2_2026.png", "História", "Revolução Industrial"],
  ["SSA2V2-Q35", "SSA 2 — Processo 2026", 35, "35_geografia_ssa2_2026.png", "Geografia", "Geopolítica da Europa e Ásia"],
  ["SSA2V2-Q36", "SSA 2 — Processo 2026", 36, "36_sociologia_ssa2_2026.png", "Sociologia", "Antropologia e cultura"],
  ["SSA2V2-Q37", "SSA 2 — Processo 2026", 37, "37_historia_ssa2_2026.png", "História", "Baixa idade média"],
  ["SSA2V2-Q38", "SSA 2 — Processo 2026", 38, "38_sociologia_ssa2_2026.png", "Sociologia", "Nascimento da sociologia, Comte, Durkheim e o Positivismo"],
  ["SSA2V2-Q39", "SSA 2 — Processo 2026", 39, "39_geografia_ssa2_2026.png", "Geografia", "Urbanização"],
  ["SSA2V2-Q40", "SSA 2 — Processo 2026", 40, "40_historia_ssa2_2026.png", "História", "Revolução Industrial"],
  ["SSA2V2-Q41", "SSA 2 — Processo 2026", 41, "41_sociologia_ssa2_2026.png", "Sociologia", "Política, poder e Estado"],
  ["SSA2V2-Q42", "SSA 2 — Processo 2026", 42, "42_geografia_ssa2_2026.png", "Geografia", "Urbanização"],
  ["SSA2V2-Q43", "SSA 2 — Processo 2026", 43, "43_geografia_ssa2_2026.png", "Geografia", "Integração entre países e Blocos econômicos"],
  ["SSA2V2-Q44", "SSA 2 — Processo 2026", 44, "44_sociologia_ssa2_2026.png", "Sociologia", "Antropologia e cultura"],
  ["SSA2V2-Q45", "SSA 2 — Processo 2026", 45, "45_historia_ssa2_2026.png", "História", "O Sistema Escravagista"],
  ["SSA2V2-Q46", "SSA 2 — Processo 2026", 46, "46_matematica_ssa2_2026.png", "Matemática", "Porcentagem, Aumentos e Descontos"],
  ["SSA2V2-Q47", "SSA 2 — Processo 2026", 47, "47_matematica_ssa2_2026.png", "Matemática", "Prismas"],
  ["SSA2V2-Q48", "SSA 2 — Processo 2026", 48, "48_matematica_ssa2_2026.png", "Matemática", "Interpretação de gráficos e tabelas"],
  ["SSA2V2-Q49", "SSA 2 — Processo 2026", 49, "49_matematica_ssa2_2026.png", "Matemática", "Quadriláteros"],
  ["SSA2V2-Q50", "SSA 2 — Processo 2026", 50, "50_matematica_ssa2_2026.png", "Matemática", "Função exponencial"],
  ["SSA2V2-Q51", "SSA 2 — Processo 2026", 51, "51_matematica_ssa2_2026.png", "Matemática", "Aplicações com juros"],
  ["SSA2V2-Q52", "SSA 2 — Processo 2026", 52, "52_matematica_ssa2_2026.png", "Matemática", "Progressão geométrica"],
  ["SSA2V2-Q53", "SSA 2 — Processo 2026", 53, "53_matematica_ssa2_2026.png", "Matemática", "Logaritmo"],
  ["SSA2V2-Q54", "SSA 2 — Processo 2026", 54, "54_matematica_ssa2_2026.png", "Matemática", "Permutação e Arranjo"],
  ["SSA2V2-Q55", "SSA 2 — Processo 2026", 55, "55_matematica_ssa2_2026.png", "Matemática", "Interpretação de gráficos e tabelas"],
  ["SSA2V2-Q56", "SSA 2 — Processo 2026", 56, "56_matematica_ssa2_2026.png", "Matemática", "Polígonos"],
  ["SSA2V2-Q57", "SSA 2 — Processo 2026", 57, "57_matematica_ssa2_2026.png", "Matemática", "Mínimo múltiplo comum (MMC) e Mínimo divisor comum (MDC)"],
  ["SSA2V2-Q58", "SSA 2 — Processo 2026", 58, "58_matematica_ssa2_2026.png", "Matemática", "Prismas"],
  ["SSA2V2-Q59", "SSA 2 — Processo 2026", 59, "59_matematica_ssa2_2026.png", "Matemática", "Permutação e Arranjo"],
  ["SSA2V2-Q60", "SSA 2 — Processo 2026", 60, "60_matematica_ssa2_2026.png", "Matemática", "Poliedros e planificação de sólidos"],
  ["SSA2V2-Q61", "SSA 2 — Processo 2026", 61, "61_matematica_ssa2_2026.png", "Matemática", "Raciocínio lógico"],
  ["SSA2V2-Q62", "SSA 2 — Processo 2026", 62, "62_matematica_ssa2_2026.png", "Matemática", "Troncos de Pirâmide"],
  ["SSA2V2-Q63", "SSA 2 — Processo 2026", 63, "63_matematica_ssa2_2026.png", "Matemática", "Polígonos"],
  ["SSA2V2-Q64", "SSA 2 — Processo 2026", 64, "64_matematica_ssa2_2026.png", "Matemática", "Polígonos"],
  ["SSA2V2-Q65", "SSA 2 — Processo 2026", 65, "65_matematica_ssa2_2026.png", "Matemática", "Logaritmo"],
  ["SSA2V2-Q66", "SSA 2 — Processo 2026", 66, "66_matematica_ssa2_2026.png", "Matemática", "Prismas"],
  ["SSA2V2-Q67", "SSA 2 — Processo 2026", 67, "67_matematica_ssa2_2026.png", "Matemática", "Combinação"],
  ["SSA2V2-Q68", "SSA 2 — Processo 2026", 68, "68_fisica_ssa2_2026.png", "Física", "Leis da termodinâmica"],
  ["SSA2V2-Q69", "SSA 2 — Processo 2026", 69, "69_biologia_ssa2_2026.png", "Biologia", "Sistema Imune"],
  ["SSA2V2-Q70", "SSA 2 — Processo 2026", 70, "70_fisica_ssa2_2026.png", "Física", "Transformações Gasosas"],
  ["SSA2V2-Q71", "SSA 2 — Processo 2026", 71, "71_quimica_ssa2_2026.png", "Química", "Equilíbrio químico e deslocamento"],
  ["SSA2V2-Q72", "SSA 2 — Processo 2026", 72, "72_fisica_ssa2_2026.png", "Física", "Óptica da visão"],
  ["SSA2V2-Q73", "SSA 2 — Processo 2026", 73, "73_fisica_ssa2_2026.png", "Física", "Transformações Gasosas"],
  ["SSA2V2-Q74", "SSA 2 — Processo 2026", 74, "74_biologia_ssa2_2026.png", "Biologia", "Platelmintos, Nematelmintos e suas Parasitoses"],
  ["SSA2V2-Q75", "SSA 2 — Processo 2026", 75, "75_biologia_ssa2_2026.png", "Biologia", "Protozoários, protozooses e algas"],
  ["SSA2V2-Q76", "SSA 2 — Processo 2026", 76, "76_quimica_ssa2_2026.png", "Química", "Leis ponderais e Estequiometria"],
  ["SSA2V2-Q77", "SSA 2 — Processo 2026", 77, "77_fisica_ssa2_2026.png", "Física", "A Relatividade"],
  ["SSA2V2-Q78", "SSA 2 — Processo 2026", 78, "78_biologia_ssa2_2026.png", "Biologia", "Anatomia e fisiologia comparada"],
  ["SSA2V2-Q79", "SSA 2 — Processo 2026", 79, "79_biologia_ssa2_2026.png", "Biologia", "Sistema Nervoso e endócrino"],
  ["SSA2V2-Q80", "SSA 2 — Processo 2026", 80, "80_quimica_ssa2_2026.png", "Química", "Cinética química"],
  ["SSA2V2-Q81", "SSA 2 — Processo 2026", 81, "81_fisica_ssa2_2026.png", "Física", "Máquinas Térmicas"],
  ["SSA2V2-Q82", "SSA 2 — Processo 2026", 82, "82_fisica_ssa2_2026.png", "Física", "Princípios da óptica, reflexão e espelhos planos"],
  ["SSA2V2-Q83", "SSA 2 — Processo 2026", 83, "83_quimica_ssa2_2026.png", "Química", "Termoquímica"],
  ["SSA2V2-Q84", "SSA 2 — Processo 2026", 84, "84_biologia_ssa2_2026.png", "Biologia", "Sistema Imune"],
  ["SSA2V2-Q85", "SSA 2 — Processo 2026", 85, "85_biologia_ssa2_2026.png", "Biologia", "Citologia e Transportes"],
  ["SSA2V2-Q86", "SSA 2 — Processo 2026", 86, "86_fisica_ssa2_2026.png", "Física", "Máquinas Térmicas"],
  ["SSA2V2-Q87", "SSA 2 — Processo 2026", 87, "87_fisica_ssa2_2026.png", "Física", "Princípios da óptica, reflexão e espelhos planos"],
  ["SSA2V2-Q88", "SSA 2 — Processo 2026", 88, "88_quimica_ssa2_2026.png", "Química", "Termoquímica"],
  ["SSA2V2-Q89", "SSA 2 — Processo 2026", 89, "89_biologia_ssa2_2026.png", "Biologia", "Angiospermas"],
  ["SSA2V2-Q90", "SSA 2 — Processo 2026", 90, "90_quimica_ssa2_2026.png", "Química", "Equilíbrio iônico"]
];


function adicionarSSA2() {
  var ss = SpreadsheetApp.getActive();
  var existente = ssa2_acharAba(ss, SSA2_ABA);
  var aba = ssa2_criarAba(ss);
  ssa2_preencherAba(ss, aba, !existente);
  ssa2_ajustarResumo(aba);
  ssa2_integrarPessoas(ss, aba);
  SpreadsheetApp.flush();
  ss.toast('Aba "ITENS SSA2" com 180 itens + colunas do SSA 2 na PESSOAS.',
           'Guia do PAS', 8);
}


/** Duplica a aba ITENS para nascer com a mesma cara. */
function ssa2_criarAba(ss) {
  var existente = ssa2_acharAba(ss, SSA2_ABA);
  if (existente) {
    return existente;
  }
  var itens = ssa2_acharAba(ss, SSA2_ABA_ITENS);
  if (!itens) {
    throw new Error('A aba ' + SSA2_ABA_ITENS[0] + ' nao foi encontrada. Abas: ' + ssa2_nomesDasAbas(ss));
  }
  var copia = itens.copyTo(ss).setName(SSA2_ABA[0]);
  ss.setActiveSheet(copia);
  ss.moveActiveSheet(itens.getIndex() + 1);
  copia.setTabColor('#0F9D58');
  return copia;
}


/** Deixa exatamente 180 linhas de item e escreve o bloco de referencia. */
function ssa2_preencherAba(ss, aba, nova) {
  var itens = ssa2_acharAba(ss, SSA2_ABA_ITENS);
  var alvo = SSA2_N_ITENS + 1;                      // ultima linha de dados

  if (!nova) {
    // A aba ja existia: o coordenador pode ter acrescentado linhas (as versoes
    // de lingua estrangeira, por exemplo). Nao mexer nos dados dele - so
    // reafirmar as formulas calculadas.
    ssa2_copiarFormulaAte(itens, aba, 12);
    ssa2_copiarFormulaAte(itens, aba, 15);
    return;
  }

  var ultima = aba.getLastRow();
  if (ultima > alvo) {
    aba.deleteRows(alvo + 1, ultima - alvo);
  } else if (ultima < alvo) {
    aba.insertRowsAfter(ultima, alvo - ultima);
    aba.getRange(ultima, 1, 1, SSA2_N_COLS)
       .copyTo(aba.getRange(ultima + 1, 1, alvo - ultima, SSA2_N_COLS),
               SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  }
  if (aba.getMaxRows() < alvo) {
    aba.insertRowsAfter(aba.getMaxRows(), alvo - aba.getMaxRows());
  }

  var jaPreenchida = aba.getRange('A2').getValue() === SSA2_DADOS[0][0];

  // Referencia (A-E) e Observacoes (P): sempre reescritas, sao geradas.
  var refs = SSA2_DADOS.map(function (l) { return [l[0], l[1], l[2], l[3], l[4]]; });
  var obs = SSA2_DADOS.map(function (l) { return [l[5]]; });
  aba.getRange(2, 1, SSA2_N_ITENS, 5).setValues(refs);
  aba.getRange(2, 16, SSA2_N_ITENS, 1).setValues(obs);

  if (!jaPreenchida) {
    // Primeira vez: limpa o que veio do SSA 1 nas colunas de trabalho.
    aba.getRange(2, 6, SSA2_N_ITENS, 5).clearContent();   // F..J
    aba.getRange(2, 11, SSA2_N_ITENS, 1).clearContent();  // K (No do criador)
    ssa2_marcarFalso(aba.getRange(2, 13, SSA2_N_ITENS, 1));    // M Feito
    ssa2_marcarFalso(aba.getRange(2, 14, SSA2_N_ITENS, 1));    // N Pronto
  }

  // Criador (L) e R$ (O): mesma formula da aba ITENS, ajustada por linha.
  ssa2_copiarFormula(itens, aba, 12);
  ssa2_copiarFormula(itens, aba, 15);
}


function ssa2_marcarFalso(intervalo) {
  var falsos = [];
  for (var i = 0; i < intervalo.getNumRows(); i++) {
    falsos.push([false]);
  }
  intervalo.setValues(falsos);
}


/** Igual ao ssa2_copiarFormula, mas cobrindo as linhas que a aba tiver hoje. */
function ssa2_copiarFormulaAte(origem, destino, coluna) {
  var ultima = destino.getLastRow();
  if (ultima < 2) {
    return;
  }
  var formula = origem.getRange(2, coluna).getFormulaR1C1();
  if (!formula) {
    return;
  }
  var linhas = [];
  for (var i = 2; i <= ultima; i++) {
    linhas.push([formula]);
  }
  var alvo = destino.getRange(2, coluna, ultima - 1, 1);
  alvo.clearDataValidations();
  alvo.setFormulasR1C1(linhas);
}


/** Repete na aba nova a formula que a aba ITENS usa naquela coluna. */
function ssa2_copiarFormula(origem, destino, coluna) {
  var formula = origem.getRange(2, coluna).getFormulaR1C1();
  if (!formula) {
    return;
  }
  var linhas = [];
  for (var i = 0; i < SSA2_N_ITENS; i++) {
    linhas.push([formula]);
  }
  var alvo = destino.getRange(2, coluna, SSA2_N_ITENS, 1);
  // A coluna Criador herda uma validacao que rejeita a propria formula:
  // como o valor e calculado, a validacao nao faz sentido nesta aba.
  alvo.clearDataValidations();
  alvo.setFormulasR1C1(linhas);
}


/** Diagnostico: mostra no registro o que ficou nas celulas calculadas. */
function ssa2_diagnostico() {
  var ss = SpreadsheetApp.getActive();
  var aba = ssa2_acharAba(ss, SSA2_ABA);
  var pessoas = ssa2_acharAba(ss, SSA2_ABA_PESSOAS);
  var linhas = [];
  ['L2', 'O2'].forEach(function (c) {
    linhas.push(aba.getName() + '!' + c + '  formula=' + aba.getRange(c).getFormula() +
                '  valor=' + aba.getRange(c).getValue());
  });
  ['I2', 'J2', 'K2', 'M2'].forEach(function (c) {
    linhas.push('PESSOAS!' + c + '  formula=' + pessoas.getRange(c).getFormula() +
                '  valor=' + pessoas.getRange(c).getValue());
  });
  Logger.log(linhas.join('\n'));
}


/**
 * O bloco RESUMO copiado conta "SIM1-*"/"SIM2-*". Troca pelos prefixos do
 * SSA 2 (nas formulas e nos rotulos) para contar as duas versoes novas.
 */
function ssa2_ajustarResumo(aba) {
  var bloco = aba.getRange(1, 17, 12, 6);   // Q1:V12
  var formulas = bloco.getFormulas();
  var valores = bloco.getValues();
  var mudou = false;
  var saida = [];

  for (var i = 0; i < formulas.length; i++) {
    saida.push([]);
    for (var j = 0; j < formulas[i].length; j++) {
      var celula = formulas[i][j] ? formulas[i][j] : valores[i][j];
      if (typeof celula === 'string' && celula) {
        var antes = celula;
        celula = celula.replace(/SIM1-/g, 'SSA2V1-').replace(/SIM2-/g, 'SSA2V2-');
        if (celula === 'Simulado 1') {
          celula = 'SSA 2 V1 (2025)';
        } else if (celula === 'Simulado 2') {
          celula = 'SSA 2 V2 (2026)';
        }
        if (celula !== antes) {
          mudou = true;
        }
      }
      saida[i].push(celula);
    }
  }
  if (mudou) {
    bloco.setValues(saida);
  }
}


/** Quatro colunas novas na PESSOAS + Total base somando os quatro simulados. */
function ssa2_integrarPessoas(ss, abaSSA2) {
  var ref = ssa2_refAba(abaSSA2);
  var sep = ssa2_separador(ssa2_acharAba(ss, SSA2_ABA_ITENS));
  var pessoas = ssa2_acharAba(ss, SSA2_ABA_PESSOAS);
  if (!pessoas) {
    throw new Error('A aba ' + SSA2_ABA_PESSOAS[0] + ' nao foi encontrada. Abas: ' + ssa2_nomesDasAbas(ss));
  }
  var cabecalho = pessoas.getRange(1, 1, 1, pessoas.getLastColumn())
                         .getValues()[0]
                         .map(function (v) { return String(v).trim(); });

  var col = cabecalho.indexOf(SSA2_CABECALHOS[0]) + 1;
  if (col === 0) {
    var depois = cabecalho.indexOf('Valor S2 (R$)') + 1;
    if (depois === 0) {
      throw new Error('Nao achei a coluna "Valor S2 (R$)" na aba PESSOAS.');
    }
    pessoas.insertColumnsAfter(depois, 4);
    col = depois + 1;
    pessoas.getRange(1, depois, 1, 1)
           .copyTo(pessoas.getRange(1, col, 1, 4),
                   SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
    pessoas.getRange(1, col, 1, 4).setValues([SSA2_CABECALHOS]);
    for (var w = 0; w < 4; w++) {
      pessoas.setColumnWidth(col + w, 19 * 7);
    }
  }

  var cV1 = col, cVal1 = col + 1, cV2 = col + 2, cVal2 = col + 3;
  var letraV1 = ssa2_letra(cV1), letraVal1 = ssa2_letra(cVal1);
  var letraV2 = ssa2_letra(cV2), letraVal2 = ssa2_letra(cVal2);

  var novo = pessoas.getRange(1, 1, 1, pessoas.getLastColumn())
                    .getValues()[0]
                    .map(function (v) { return String(v).trim(); });
  var cValS1 = ssa2_letra(novo.indexOf('Valor S1 (R$)') + 1);
  var cValS2 = ssa2_letra(novo.indexOf('Valor S2 (R$)') + 1);
  var cTotal = novo.indexOf('Total base (R$)') + 1;

  var n = SSA2_ULTIMA_PESSOA - SSA2_PRIMEIRA_PESSOA + 1;
  var fV1 = [], fVal1 = [], fV2 = [], fVal2 = [], fTotal = [];
  for (var linha = SSA2_PRIMEIRA_PESSOA; linha <= SSA2_ULTIMA_PESSOA; linha++) {
    var L = String(linha);
    fV1.push([ssa2_contagem(ref, sep, L, 'SSA2V1')]);
    fVal1.push([ssa2_se(sep, L, letraV1 + L + '*' + SSA2_VALOR_ITEM)]);
    fV2.push([ssa2_contagem(ref, sep, L, 'SSA2V2')]);
    fVal2.push([ssa2_se(sep, L, letraV2 + L + '*' + SSA2_VALOR_ITEM)]);
    fTotal.push([ssa2_se(sep, L, cValS1 + L + '+' + cValS2 + L +
                    '+' + letraVal1 + L + '+' + letraVal2 + L)]);
  }
  pessoas.getRange(SSA2_PRIMEIRA_PESSOA, cV1, n, 1).setFormulas(fV1).setNumberFormat('0');
  pessoas.getRange(SSA2_PRIMEIRA_PESSOA, cVal1, n, 1).setFormulas(fVal1)
         .setNumberFormat('R$ #,##0.00');
  pessoas.getRange(SSA2_PRIMEIRA_PESSOA, cV2, n, 1).setFormulas(fV2).setNumberFormat('0');
  pessoas.getRange(SSA2_PRIMEIRA_PESSOA, cVal2, n, 1).setFormulas(fVal2)
         .setNumberFormat('R$ #,##0.00');
  if (cTotal > 0) {
    pessoas.getRange(SSA2_PRIMEIRA_PESSOA, cTotal, n, 1).setFormulas(fTotal);
  }

  ssa2_somarNaLinhaDeTotais(pessoas, [cV1, cVal1, cV2, cVal2], cValS1);
}


/**
 * O ssa2_separador de argumentos segue a configuracao regional da planilha (aqui e
 * ";"). Le uma formula que ja existe e funciona para descobrir qual usar.
 */
function ssa2_separador(abaModelo) {
  var f = '';
  if (abaModelo) {
    f = abaModelo.getRange(2, 12).getFormula() || abaModelo.getRange(2, 15).getFormula();
  }
  return String(f).indexOf(';') >= 0 ? ';' : ',';
}


/** =IF(B{linha}=""; ""; corpo) no ssa2_separador certo. */
function ssa2_se(sep, linha, corpo) {
  return '=IF($B' + linha + '=""' + sep + '""' + sep + corpo + ')';
}


function ssa2_contagem(ref, sep, linha, prefixo) {
  return ssa2_se(sep, linha, 'COUNTIFS(' +
            ref + '!$K$2:$K' + sep + '$A' + linha + sep +
            ref + '!$A$2:$A' + sep + '"' + prefixo + '-*"' + sep +
            ref + '!$M$2:$M' + sep + 'TRUE)');
}


/** Acha a linha de totais pelo SUM ja existente e replica nas colunas novas. */
function ssa2_somarNaLinhaDeTotais(pessoas, colunas, colunaModelo) {
  var indiceModelo = ssa2_numeroDaColuna(colunaModelo);
  var ultima = Math.min(pessoas.getLastRow(), SSA2_ULTIMA_PESSOA + 8);
  var linhaTotais = 0;
  for (var linha = SSA2_ULTIMA_PESSOA + 1; linha <= ultima; linha++) {
    var f = pessoas.getRange(linha, indiceModelo).getFormula();
    if (f && f.toUpperCase().indexOf('SUM(') >= 0) {
      linhaTotais = linha;
      break;
    }
  }
  if (!linhaTotais) {
    return;
  }
  var modelo = pessoas.getRange(linhaTotais, indiceModelo);
  for (var i = 0; i < colunas.length; i++) {
    var alvo = pessoas.getRange(linhaTotais, colunas[i]);
    modelo.copyTo(alvo, SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
    alvo.setFormula('=SUM(' + ssa2_letra(colunas[i]) + SSA2_PRIMEIRA_PESSOA + ':' +
                    ssa2_letra(colunas[i]) + SSA2_ULTIMA_PESSOA + ')');
    alvo.setNumberFormat(i % 2 === 0 ? '0' : 'R$ #,##0.00');
  }
}


/** Acha a aba pelo nome ignorando caixa e espacos extras. */
function ssa2_acharAba(ss, nomes) {
  var abas = ss.getSheets();
  var alvos = (typeof nomes === 'string' ? [nomes] : nomes).map(ssa2_normalizar);
  for (var a = 0; a < alvos.length; a++) {
    for (var i = 0; i < abas.length; i++) {
      if (ssa2_normalizar(abas[i].getName()) === alvos[a]) {
        return abas[i];
      }
    }
  }
  return null;
}


function ssa2_normalizar(nome) {
  return String(nome).toUpperCase().replace(/\s+/g, ' ').trim();
}


/**
 * Nome da aba pronto para entrar numa formula. Sempre entre aspas simples:
 * nomes como SSA2 sao ambiguos (SSA2 tambem e a celula da coluna SSA, linha 2)
 * e o Planilhas devolve #ERRO! ssa2_se a referencia vier sem aspas.
 */
function ssa2_refAba(aba) {
  return "'" + String(aba.getName()).replace(/'/g, "''") + "'";
}


function ssa2_nomesDasAbas(ss) {
  return ss.getSheets().map(function (s) { return '[' + s.getName() + ']'; }).join(' ');
}


function ssa2_letra(indice) {
  var s = '';
  while (indice > 0) {
    var resto = (indice - 1) % 26;
    s = String.fromCharCode(65 + resto) + s;
    indice = Math.floor((indice - 1) / 26);
  }
  return s;
}


function ssa2_numeroDaColuna(letras) {
  var n = 0;
  for (var i = 0; i < letras.length; i++) {
    n = n * 26 + (letras.charCodeAt(i) - 64);
  }
  return n;
}
