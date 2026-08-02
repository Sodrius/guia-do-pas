/**
 * Monta a planilha de controle dos 5 simulados do PAS 1 (ciclo 2026).
 *
 * Gerado por scripts/gerar_planilha_pas1.py — não editar à mão.
 * Rode a função montarPlanilhaPAS1 uma vez, na planilha de destino.
 *
 * Cria: _CONFIG · MATRIZ · V1..V5 · LEM · REDACAO · PESSOAS · REVISAO
 * Se uma aba já existir, o conteúdo digitado é preservado: só as fórmulas,
 * validações e formatação são reaplicadas.
 */

var PROVAS = ["V1", "V2", "V3", "V4", "V5"];
var PERIODOS = {"V1": "06/04/26 - 13/04/26", "V2": "25/05/26 - 01/06/26", "V3": "24/08/26 - 31/08/26", "V4": "28/09/26 - 05/10/26", "V5": "02/11/26 - 16/11/26"};
var CAB_BLOCO = ["Bloco", "Nome do bloco", "Matérias", "Estímulo / obra", "Conteúdo 1", "Conteúdo 2", "Conteúdo 3", "Itens exatas", "Itens humanas", "Total de itens", "Tipos (A/B/C)", "Imagem autoral (qtd.)", "Tipo de estímulo", "Comando do bloco", "Briefing do bloco", "Nº resp.", "Responsável", "Entregue", "Recebido", "Nº rev.", "Revisor", "Valor (R$)", "Observações"];
var LARG_BLOCO = [80, 200, 170, 260, 230, 230, 230, 90, 95, 95, 110, 120, 140, 320, 380, 70, 150, 85, 85, 70, 150, 110, 260];
var TIPOS_ESTIMULO = ["Canção", "Obra visual", "Peça / teatro", "Audiovisual", "Artigo científico", "Texto jornalístico", "Poema", "Obra literária", "Gráfico / tabela", "Imagem autoral", "Mapa", "Charge / tirinha"];
var CONTEUDOS = {"V1": ["Matemática — Conjuntos e conjutos numéricos", "Matemática — Razão, proporção e regra de 3", "Matemática — Porcentagem", "Matemática — Função afim", "Física — MRU e MRUV", "Física — Cinemática vetorial", "Física — MCU - movimento circular uniforme", "Física — Queda livre e lançamentos", "Física — Forças e soma vetorial", "Química — Propriedades da matéria", "Química — Estados físicos e separação de misturas", "Química — Tabela periódica", "Química — Estrutura e modelos atômicos", "Química — Transformações da matéria", "Biologia — Citologia e Transportes", "Biologia — Divisão e ciclo celular", "Biologia — Método científico", "Biologia — Bioquímica", "Biologia — Metabolismo Energético", "Gramática — Morfologia", "Gramática — Período simples", "Gramática — Período composto", "Gramática — Funções da linguagem", "Gramática — Concordância verbal e nominal", "História — Pré-história", "História — Antiguidade Oriental", "História — Grécia antiga", "História — Roma antiga", "Geografia — Climatologia", "Geografia — Cartografia e escalas cartográficas", "Redação — Dissertação Argumentativa"], "V2": ["Matemática — Introdução à geometria plana", "Matemática — Triângulos", "Matemática — Semelhança de triângulos e Teorema de Tales", "Matemática — Função afim", "Matemática — Função quadrática", "Matemática — Introdução à matemática financeira", "Matemática — Porcentagens, aumentos e descontos", "Matemática — Aplicações com juros", "Física — Queda livre e lançamentos", "Física — Forças e soma vetorial", "Física — Leis de newton", "Física — Polias", "Física — Trabalho e energia", "Química — Estrutura e modelos atômicos", "Química — Propriedades da matéria", "Química — Tabela periódica", "Química — Ligações químicas", "Biologia — Citologia e Transportes", "Biologia — Divisão e ciclo celular", "Biologia — Evidências e processos evolutivos", "Biologia — Origem da Vida", "Gramática — Funções da linguagem", "Gramática — Uso da crase", "História — Alta Idade Média", "História — Baixa Idade Média", "História — Renascimento na história", "História — Início da colonização", "História — O ciclo do açúcar", "Geografia — Geologia, relevo e solos", "Geografia — Fontes de energia", "Geografia — Industrialização", "Geografia — Urbanização", "Redação — Dissertação Argumentativa"], "V3": ["Matemática — Progressão aritmética", "Matemática — Progressão geométrica", "Matemática — Sequência de Fibonacci", "Matemática — Polígonos", "Matemática — Triângulos", "Matemática — Função afim", "Matemática — Função quadrática", "Física — MCU - movimento circular uniforme", "Física — Trabalho e energia", "Física — Mecânica impulsiva e colisões", "Física — Centro de massa e torque", "Física — Hidrostática", "Química — Estados físicos e separações de misturas", "Química — Ligações químicas", "Química — Leis ponderais e Estequiometria", "Biologia — Introdução à ecologia", "Biologia — Relações ecológicas", "Biologia — Sucessão ecológica", "Biologia — Cadeia alimentar e fluxo energético", "Biologia — Teorias Evolutivas", "Biologia — Metabolismo Energético", "Gramática — Período composto", "Gramática — Vozes verbais", "História — Formação dos Estados Nacionais", "História — Absolutismo e mercantilismo", "História — O Ciclo do Ouro e os Bandeirantes", "Geografia — Hidrografia", "Geografia — Climatologia", "Geografia — Demografia", "Geografia — Questão ambiental e saneamento básico", "Redação — Dissertação Argumentativa"], "V4": ["Matemática — Potenciação", "Matemática — Função exponencial", "Matemática — Logaritmo", "Matemática — Função logarítmica", "Matemática — Polígonos", "Matemática — Circunferência", "Matemática — Quadriláteros", "Matemática — Progressão aritmética", "Matemática — Progressão geométrica", "Física — Centro de massa e torque", "Física — Leis de Kepler", "Física — Gravitação", "Física — Mecânica impulsiva e colisões", "Física — Polias", "Química — Ligações químicas", "Química — Leis ponderais e Estequiometria", "Química — Polaridade", "Química — Interações intermoleculares", "Química — Geometria molecular", "Biologia — Ciclos biogeoquímicos", "Biologia — Desequilíbrios ambientais", "Biologia — Biomas", "Biologia — Relações ecológicas", "Biologia — Citologia e transportes", "Biologia — Sexualidade", "Gramática — Período simples", "Gramática — Vozes verbais", "História — Crise no sistema colonial", "História — Os povos originários", "História — Colonização hispânica, francesa, inglesa e holandesa", "História — Grandes navegações e povos pré-colombianos", "Geografia — Agricultura e agropecuária", "Geografia — Industrialização", "Geografia — Urbanização", "Geografia — Globalização", "Redação — Dissertação Argumentativa"], "V5": ["Matemática — Progressão aritmética", "Matemática — Progressão Geométrica", "Matemática — Triângulos", "Matemática — Circunferência", "Matemática — Função exponencial", "Matemática — Função logarítmica", "Física — MRU e MRUV", "Física — Leis de Kepler", "Física — Gravitação", "Física — Leis de newton", "Física — Trabalho e energia", "Química — Tabela periódica", "Química — Leis ponderais e Estequiometria", "Química — Interações intermoleculares", "Química — Polaridade", "Química — Geometria molecular", "Biologia — Ciclos biogeoquímicos", "Biologia — Biomas brasileiros", "Biologia — Desequilíbrios ambientais", "Biologia — Citologia e transportes", "Biologia — Metabolismo energético", "Biologia — Origem da vida", "Gramática — Período simples", "Gramática — Período composto", "Gramática — Variação linguística", "História — Alta Idade Média", "História — Baixa Idade Média", "História — Pré-história", "História — Grécia Antiga", "História — Início da colonização", "História — O ciclo do açúcar", "Geografia — Geologia, relevo e solos", "Geografia — Agricultura e agropecuária", "Geografia — Cartografia e escalas cartográficas", "Geografia — Questão ambiental e Saneamento básico", "Redação — Dissertação Argumentativa"]};
var OBRAS = {"V1": ["Literatura — Estas noites longas que Deus fez num grave dia, Juião Bolseiro", "Literatura — Senhora minha, desde que vos vi, Afonso Fernandes", "Literatura — Dom Fulano, que eu sei que tem fama de covarde Dom Afonso Mendes de Besteiros", "Literatura — Carta a el-Rei Dom Manoel sobre o achamento do Brasil Pero Vaz de Caminha (trecho)", "Literatura — Sermão do Bom Ladrão (trechos), Padre Antônio Vieira", "Literatura — A Epopeia de Gilgamesh, Anônimo", "Filo/socio — Apologia de Sócrates, Platão", "Artes Visuais — Coliseu ou Anfiteatro Flaviano", "Artes Visuais — Manto tupinambá", "Artes Musicais — O Rubor Sanguinis, Hildegard Von Bingen", "Artes Musicais — Concerto Grosso op. 06 HWV 324 G minor – II Allegro, Arcangelo Corelli", "Artes Cênicas — Medeia, Eurípedes", "Obras Textuais e Audiovisuais — Guerras do Brasil – Episódio 1: as guerras de conquista, Luiz Bolognesi", "Obras Textuais e Audiovisuais — O Cerrado está morrendo. Revista Darcy nº 21.&#13;", "Obras Textuais e Audiovisuais — Nego Bispo, roteiro de Victor Dias", "Obras Textuais e Audiovisuais — Biólogo e quadrinista transformam artigo científico sobre o ciclo de vida dos insetos em história em quadrinhos", "Obras Textuais e Audiovisuais — Monitoramento oficial da vegetação brasileira por imagens de satélite"], "V2": ["Literatura — Maria Peres se confessou dia desses. Fernão Velho.", "Literatura — O poeta na sua última hora de vida, Gregório de Matos", "Literatura — Aos vícios, Gregório de Matos", "Literatura — Aos caramurus da Bahia, Gregório de Matos", "Filo/socio — Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil", "Artes Visuais — Lacoonte e seus filhos", "Artes Visuais — Universidade de Sankore", "Artes musicais — Ópera Dido e Eneias - When I am laid in earth - Dido's lamente, Henry Purcell", "Artes musicais — Tiro ao Álvaro (versão dos Demônios da Garoa), Adoniran Barbosa", "Artes musicais — Canto dos Escravos - Canto I, Clementina de Jesus", "Artes Cênicas — A Pena e a Lei. Ariano Suassuna.", "Obras Textuais e Audiovisuais — Linguagem humana existe há pelo menos 135 mil anos, Léo Ramos Chaves", "Obras Textuais e Audiovisuais — A categoria político-cultural de amefricanidade, Lélia Gonzalez", "Obras Textuais e Audiovisuais — Falas da Terra", "Obras Textuais e Audiovisuais — A Divina Comédia, Dante Alighieri (HQ)", "Obras Textuais e Audiovisuais — Chuvas, erosão e represas moldaram o rio São Francisco nos últimos 90 mil anos"], "V3": ["Literatura — O poeta muda o soneto pela terceira vez, Gregório de Matos", "Literatura — Soneto VII, Cláudio Manuel da Costa", "Literatura — Leia a posteridade, ó pátrio Rio, Cláudio Manoel da Costa", "Literatura — Bendito seja o dia, o mês, o ano, Francesco Petrarca", "Filo/socio — Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil", "Filo/socio — Apologia de Sócrates, Platão", "Artes visuais — Juízo Final, afresco na cúpula da Catedral de Santa Maria de Fiori", "Artes visuais — Igreja de São Jorge", "Artes visuais — Toca da Entrada do Baixão da Vaca", "Artes musicais — Palmares 1999. Natiruts.", "Artes musicais — Quatro Contas, Dona Onete", "Artes musicais — Libras, Banda Surdodum", "Artes Cênicas — Medeia, Eurípides", "Artes Cênicas — A Pena e a Lei. Ariano Suassuna.", "Obras Textuais e Audiovisuais — Clima de Risco, Eduardo Rajabally, TV Cultura", "Obras Textuais e Audiovisuais — Atividade antioxidante de frutas do cerrado", "Obras Textuais e Audiovisuais — OWERA. Xondaro Ka'aguy Reguá.", "Obras Textuais e Audiovisuais — O que tem debaixo da Terra, Erica Miranda Suckow (HQ)&#13;", "Obras Textuais e Audiovisuais — Abuela Grillo, Denis Chacon", "Obras Textuais e Audiovisuais — Nobel Prize Chemistry 2025 / Metal-Organic Frameworks / Explained in Animation, Comic PathsalaGrillo, Denis Chacon"], "V4": ["Literatura — Soneto XVIII, William Shakespeare", "Literatura — Canção Peregrina, Graça Graúna", "Literatura — Ogum à Beira-Mar, Jeferson Tenório", "Literatura — Ao desconcerto do mundo, Luís de Camões", "Filo/socio — Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil", "Filo/socio — Apologia de Sócrates, Platão", "Artes visuais — Universidade de Sankore", "Artes visuais — Forró Pé de Serra, J. Borges", "Artes musicais — Saga da Amazônia (versão Socorro Lira), Vital Farias", "Artes musicais — Sinfonia 2 – Brasília – 3 mov. – Restos de um reinado negro, César Guerra Peixe", "Artes musicais — Obrigado Darcy (O Brasil que vai além), Emicida", "Artes cênicas — Medeia, Eurípedes", "Artes cênicas — A Pena e a Lei. Ariano Suassuna.", "Obras Textuais e Audiovisuais — GPS, como funciona, JAES Company Português", "Obras Textuais e Audiovisuais — Terraplanismo, Pós-Verdade e as promessas não cumpridas da modernidade. Mariana Alvim.", "Obras Textuais e Audiovisuais — Discurso no Concílio de Clermont, Papa Urbano II", "Obras Textuais e Audiovisuais — As redes sociais são uma armadilha, Zygmunt Bauman&#13;", "Obras Textuais e Audiovisuais — A física da corrida, Átila Lamarino"], "V5": ["Literatura — Mudam-se os tempos, mudam-se as vontades, Luís de Camões", "Literatura — Bendito seja o dia, o mês, o ano, Francesco Petrarca&#13;", "Literatura — Carta a el-Rei Dom Manoel sobre o achamento do Brasil Pero Vaz de Caminha (trecho)", "Literatura — O poeta na sua última hora de vida, Gregório de Matos", "Filo/socio — Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil&#13;", "Filo/socio — Apologia de Sócrates, Platão", "Artes Visuais — Ourives trabalhando, Tumba 181", "Artes Visuais — Mosaico de Teodora, Basílica de San Vitale", "Artes Visuais — Igreja de São Jorge", "Artes Musicais — Sinfonia das Florestas, Ricardo Tacuchian", "Artes Musicais — Ondas do mar de Vigo, Martin Codax", "Artes Musicais — Tiro ao Álvaro (versão dos Demônios da Garoa), Adoniran Barbosa", "Artes Cênicas — Medeia, Eurípides", "Artes Cênicas — A Pena e a Lei. Ariano Suassuna.", "Obras Textuais e Audiovisuais — Terraplanismo, Pós-Verdade e as promessas não cumpridas da modernidade. Mariana Alvim.", "Obras Textuais e Audiovisuais — Falas da Terra. Globo.", "Obras Textuais e Audiovisuais — O Cerrado está morrendo. Revista Darcy nº 21.&#13;", "Obras Textuais e Audiovisuais — Garimpo de ouro na Amazônia: a origem da crise sanitária Yanomami, Paulo Cesar Basta&#13;", "Obras Textuais e Audiovisuais — Ideias para adiar o fim do mundo, Ailton Krenak&#13;", "Obras Textuais e Audiovisuais — América Latina, Fábio Brazz"]};
var MATRIZ = [["V1", "06/04/26 - 13/04/26", "Matemática", "Conjuntos e conjutos numéricos", "Conjuntos e conjutos numéricos", ""], ["V1", "06/04/26 - 13/04/26", "Matemática", "Matemática básica", "Razão, proporção e regra de 3", ""], ["V1", "06/04/26 - 13/04/26", "Matemática", "Matemática básica", "Porcentagem", ""], ["V1", "06/04/26 - 13/04/26", "Matemática", "Funções", "Função afim", ""], ["V1", "06/04/26 - 13/04/26", "Física", "Cinemática", "MRU e MRUV", ""], ["V1", "06/04/26 - 13/04/26", "Física", "Cinemática", "Cinemática vetorial", ""], ["V1", "06/04/26 - 13/04/26", "Física", "Cinemática", "MCU - movimento circular uniforme", ""], ["V1", "06/04/26 - 13/04/26", "Física", "Cinemática", "Queda livre e lançamentos", ""], ["V1", "06/04/26 - 13/04/26", "Física", "Dinâmica", "Forças e soma vetorial", ""], ["V1", "06/04/26 - 13/04/26", "Química", "Química Geral", "Propriedades da matéria", ""], ["V1", "06/04/26 - 13/04/26", "Química", "Química Geral", "Estados físicos e separação de misturas", ""], ["V1", "06/04/26 - 13/04/26", "Química", "Química Geral", "Tabela periódica", ""], ["V1", "06/04/26 - 13/04/26", "Química", "Química Geral", "Estrutura e modelos atômicos", ""], ["V1", "06/04/26 - 13/04/26", "Química", "Química Geral", "Transformações da matéria", ""], ["V1", "06/04/26 - 13/04/26", "Biologia", "Citologia", "Citologia e Transportes", ""], ["V1", "06/04/26 - 13/04/26", "Biologia", "Citologia", "Divisão e ciclo celular", ""], ["V1", "06/04/26 - 13/04/26", "Biologia", "Bioquímica", "Método científico", ""], ["V1", "06/04/26 - 13/04/26", "Biologia", "Bioquímica", "Bioquímica", ""], ["V1", "06/04/26 - 13/04/26", "Biologia", "Bioquímica", "Metabolismo Energético", ""], ["V1", "06/04/26 - 13/04/26", "Gramática", "Morfologia e sintaxe", "Morfologia", ""], ["V1", "06/04/26 - 13/04/26", "Gramática", "Morfologia e sintaxe", "Período simples", ""], ["V1", "06/04/26 - 13/04/26", "Gramática", "Morfologia e sintaxe", "Período composto", ""], ["V1", "06/04/26 - 13/04/26", "Gramática", "Ferramentas gramaticais", "Funções da linguagem", ""], ["V1", "06/04/26 - 13/04/26", "Gramática", "Ferramentas gramaticais", "Concordância verbal e nominal", ""], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "Estas noites longas que Deus fez num grave dia, Juião Bolseiro"], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "Senhora minha, desde que vos vi, Afonso Fernandes"], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "Dom Fulano, que eu sei que tem fama de covarde Dom Afonso Mendes de Besteiros"], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "Carta a el-Rei Dom Manoel sobre o achamento do Brasil Pero Vaz de Caminha (trecho)"], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "Sermão do Bom Ladrão (trechos), Padre Antônio Vieira"], ["V1", "06/04/26 - 13/04/26", "Literatura", "", "", "A Epopeia de Gilgamesh, Anônimo"], ["V1", "06/04/26 - 13/04/26", "História", "História Geral", "Pré-história", ""], ["V1", "06/04/26 - 13/04/26", "História", "História Geral", "Antiguidade Oriental", ""], ["V1", "06/04/26 - 13/04/26", "História", "História Geral", "Grécia antiga", ""], ["V1", "06/04/26 - 13/04/26", "História", "História Geral", "Roma antiga", ""], ["V1", "06/04/26 - 13/04/26", "Geografia", "Geografia Física", "Climatologia", ""], ["V1", "06/04/26 - 13/04/26", "Geografia", "Geografia Humana", "Cartografia e escalas cartográficas", ""], ["V1", "06/04/26 - 13/04/26", "Filo/socio", "", "", "Apologia de Sócrates, Platão"], ["V1", "06/04/26 - 13/04/26", "Artes Visuais", "", "", "Coliseu ou Anfiteatro Flaviano"], ["V1", "06/04/26 - 13/04/26", "Artes Visuais", "", "", "Manto tupinambá"], ["V1", "06/04/26 - 13/04/26", "Artes Musicais", "", "", "O Rubor Sanguinis, Hildegard Von Bingen"], ["V1", "06/04/26 - 13/04/26", "Artes Musicais", "", "", "Concerto Grosso op. 06 HWV 324 G minor – II Allegro, Arcangelo Corelli"], ["V1", "06/04/26 - 13/04/26", "Artes Cênicas", "", "", "Medeia, Eurípedes"], ["V1", "06/04/26 - 13/04/26", "Obras Textuais e Audiovisuais", "", "", "Guerras do Brasil – Episódio 1: as guerras de conquista, Luiz Bolognesi"], ["V1", "06/04/26 - 13/04/26", "Obras Textuais e Audiovisuais", "", "", "O Cerrado está morrendo. Revista Darcy nº 21.&#13;"], ["V1", "06/04/26 - 13/04/26", "Obras Textuais e Audiovisuais", "", "", "Nego Bispo, roteiro de Victor Dias"], ["V1", "06/04/26 - 13/04/26", "Obras Textuais e Audiovisuais", "", "", "Biólogo e quadrinista transformam artigo científico sobre o ciclo de vida dos insetos em história em quadrinhos"], ["V1", "06/04/26 - 13/04/26", "Obras Textuais e Audiovisuais", "", "", "Monitoramento oficial da vegetação brasileira por imagens de satélite"], ["V1", "06/04/26 - 13/04/26", "Redação", "", "Dissertação Argumentativa", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Geometria Plana", "Introdução à geometria plana", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Geometria Plana", "Triângulos", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Geometria Plana", "Semelhança de triângulos e Teorema de Tales", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Funções", "Função afim", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Funções", "Função quadrática", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Matemática financeira", "Introdução à matemática financeira", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Matemática financeira", "Porcentagens, aumentos e descontos", ""], ["V2", "25/05/26 - 01/06/26", "Matemática", "Matemática financeira", "Aplicações com juros", ""], ["V2", "25/05/26 - 01/06/26", "Física", "Cinemática", "Queda livre e lançamentos", ""], ["V2", "25/05/26 - 01/06/26", "Física", "Dinâmica", "Forças e soma vetorial", ""], ["V2", "25/05/26 - 01/06/26", "Física", "Dinâmica", "Leis de newton", ""], ["V2", "25/05/26 - 01/06/26", "Física", "Dinâmica", "Polias", ""], ["V2", "25/05/26 - 01/06/26", "Física", "Dinâmica", "Trabalho e energia", ""], ["V2", "25/05/26 - 01/06/26", "Química", "Química geral", "Estrutura e modelos atômicos", ""], ["V2", "25/05/26 - 01/06/26", "Química", "Química geral", "Propriedades da matéria", ""], ["V2", "25/05/26 - 01/06/26", "Química", "Química geral", "Tabela periódica", ""], ["V2", "25/05/26 - 01/06/26", "Química", "Química geral", "Ligações químicas", ""], ["V2", "25/05/26 - 01/06/26", "Biologia", "Citologia", "Citologia e Transportes", ""], ["V2", "25/05/26 - 01/06/26", "Biologia", "Citologia", "Divisão e ciclo celular", ""], ["V2", "25/05/26 - 01/06/26", "Biologia", "Evolução", "Evidências e processos evolutivos", ""], ["V2", "25/05/26 - 01/06/26", "Biologia", "Evolução", "Origem da Vida", ""], ["V2", "25/05/26 - 01/06/26", "Gramática", "Ferramentas gramaticais", "Funções da linguagem", ""], ["V2", "25/05/26 - 01/06/26", "Gramática", "Ferramentas gramaticais", "Uso da crase", ""], ["V2", "25/05/26 - 01/06/26", "Literatura", "", "", "Maria Peres se confessou dia desses. Fernão Velho."], ["V2", "25/05/26 - 01/06/26", "Literatura", "", "", "O poeta na sua última hora de vida, Gregório de Matos"], ["V2", "25/05/26 - 01/06/26", "Literatura", "", "", "Aos vícios, Gregório de Matos"], ["V2", "25/05/26 - 01/06/26", "Literatura", "", "", "Aos caramurus da Bahia, Gregório de Matos"], ["V2", "25/05/26 - 01/06/26", "História", "História Geral", "Alta Idade Média", ""], ["V2", "25/05/26 - 01/06/26", "História", "História Geral", "Baixa Idade Média", ""], ["V2", "25/05/26 - 01/06/26", "História", "História Geral", "Renascimento na história", ""], ["V2", "25/05/26 - 01/06/26", "História", "História do Brasil", "Início da colonização", ""], ["V2", "25/05/26 - 01/06/26", "História", "História do Brasil", "O ciclo do açúcar", ""], ["V2", "25/05/26 - 01/06/26", "Geografia", "Geografia Física", "Geologia, relevo e solos", ""], ["V2", "25/05/26 - 01/06/26", "Geografia", "Geografia Humana", "Fontes de energia", ""], ["V2", "25/05/26 - 01/06/26", "Geografia", "Geografia Humana", "Industrialização", ""], ["V2", "25/05/26 - 01/06/26", "Geografia", "Geografia Humana", "Urbanização", ""], ["V2", "25/05/26 - 01/06/26", "Filo/socio", "", "", "Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil"], ["V2", "25/05/26 - 01/06/26", "Artes Visuais", "", "", "Lacoonte e seus filhos"], ["V2", "25/05/26 - 01/06/26", "Artes Visuais", "", "", "Universidade de Sankore"], ["V2", "25/05/26 - 01/06/26", "Artes musicais", "", "", "Ópera Dido e Eneias - When I am laid in earth - Dido's lamente, Henry Purcell"], ["V2", "25/05/26 - 01/06/26", "Artes musicais", "", "", "Tiro ao Álvaro (versão dos Demônios da Garoa), Adoniran Barbosa"], ["V2", "25/05/26 - 01/06/26", "Artes musicais", "", "", "Canto dos Escravos - Canto I, Clementina de Jesus"], ["V2", "25/05/26 - 01/06/26", "Artes Cênicas", "", "", "A Pena e a Lei. Ariano Suassuna."], ["V2", "25/05/26 - 01/06/26", "Obras Textuais e Audiovisuais", "", "", "Linguagem humana existe há pelo menos 135 mil anos, Léo Ramos Chaves"], ["V2", "25/05/26 - 01/06/26", "Obras Textuais e Audiovisuais", "", "", "A categoria político-cultural de amefricanidade, Lélia Gonzalez"], ["V2", "25/05/26 - 01/06/26", "Obras Textuais e Audiovisuais", "", "", "Falas da Terra"], ["V2", "25/05/26 - 01/06/26", "Obras Textuais e Audiovisuais", "", "", "A Divina Comédia, Dante Alighieri (HQ)"], ["V2", "25/05/26 - 01/06/26", "Obras Textuais e Audiovisuais", "", "", "Chuvas, erosão e represas moldaram o rio São Francisco nos últimos 90 mil anos"], ["V2", "25/05/26 - 01/06/26", "Redação", "", "Dissertação Argumentativa", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Sequências numéricas", "Progressão aritmética", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Sequências numéricas", "Progressão geométrica", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Sequências numéricas", "Sequência de Fibonacci", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Geometria Plana", "Polígonos", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Geometria Plana", "Triângulos", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Funções", "Função afim", ""], ["V3", "24/08/26 - 31/08/26", "Matemática", "Funções", "Função quadrática", ""], ["V3", "24/08/26 - 31/08/26", "Física", "Cinemática", "MCU - movimento circular uniforme", ""], ["V3", "24/08/26 - 31/08/26", "Física", "Dinâmica", "Trabalho e energia", ""], ["V3", "24/08/26 - 31/08/26", "Física", "Dinâmica", "Mecânica impulsiva e colisões", ""], ["V3", "24/08/26 - 31/08/26", "Física", "Estática", "Centro de massa e torque", ""], ["V3", "24/08/26 - 31/08/26", "Física", "Estática", "Hidrostática", ""], ["V3", "24/08/26 - 31/08/26", "Química", "Química geral", "Estados físicos e separações de misturas", ""], ["V3", "24/08/26 - 31/08/26", "Química", "Química geral", "Ligações químicas", ""], ["V3", "24/08/26 - 31/08/26", "Química", "Química geral", "Leis ponderais e Estequiometria", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Ecologia", "Introdução à ecologia", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Ecologia", "Relações ecológicas", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Ecologia", "Sucessão ecológica", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Ecologia", "Cadeia alimentar e fluxo energético", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Evolução", "Teorias Evolutivas", ""], ["V3", "24/08/26 - 31/08/26", "Biologia", "Bioquímica", "Metabolismo Energético", ""], ["V3", "24/08/26 - 31/08/26", "Gramática", "Morfologia e sintaxe", "Período composto", ""], ["V3", "24/08/26 - 31/08/26", "Gramática", "Ferramentas gramaticais", "Vozes verbais", ""], ["V3", "24/08/26 - 31/08/26", "Literatura", "", "", "O poeta muda o soneto pela terceira vez, Gregório de Matos"], ["V3", "24/08/26 - 31/08/26", "Literatura", "", "", "Soneto VII, Cláudio Manuel da Costa"], ["V3", "24/08/26 - 31/08/26", "Literatura", "", "", "Leia a posteridade, ó pátrio Rio, Cláudio Manoel da Costa"], ["V3", "24/08/26 - 31/08/26", "Literatura", "", "", "Bendito seja o dia, o mês, o ano, Francesco Petrarca"], ["V3", "24/08/26 - 31/08/26", "História", "História Geral", "Formação dos Estados Nacionais", ""], ["V3", "24/08/26 - 31/08/26", "História", "História Geral", "Absolutismo e mercantilismo", ""], ["V3", "24/08/26 - 31/08/26", "História", "História do Brasil", "O Ciclo do Ouro e os Bandeirantes", ""], ["V3", "24/08/26 - 31/08/26", "Geografia", "Geografia Física", "Hidrografia", ""], ["V3", "24/08/26 - 31/08/26", "Geografia", "Geografia Física", "Climatologia", ""], ["V3", "24/08/26 - 31/08/26", "Geografia", "Geografia Humana", "Demografia", ""], ["V3", "24/08/26 - 31/08/26", "Geografia", "Geografia Humana", "Questão ambiental e saneamento básico", ""], ["V3", "24/08/26 - 31/08/26", "Filo/socio", "", "", "Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil"], ["V3", "24/08/26 - 31/08/26", "Filo/socio", "", "", "Apologia de Sócrates, Platão"], ["V3", "24/08/26 - 31/08/26", "Artes visuais", "", "", "Juízo Final, afresco na cúpula da Catedral de Santa Maria de Fiori"], ["V3", "24/08/26 - 31/08/26", "Artes visuais", "", "", "Igreja de São Jorge"], ["V3", "24/08/26 - 31/08/26", "Artes visuais", "", "", "Toca da Entrada do Baixão da Vaca"], ["V3", "24/08/26 - 31/08/26", "Artes musicais", "", "", "Palmares 1999. Natiruts."], ["V3", "24/08/26 - 31/08/26", "Artes musicais", "", "", "Quatro Contas, Dona Onete"], ["V3", "24/08/26 - 31/08/26", "Artes musicais", "", "", "Libras, Banda Surdodum"], ["V3", "24/08/26 - 31/08/26", "Artes Cênicas", "", "", "Medeia, Eurípides"], ["V3", "24/08/26 - 31/08/26", "Artes Cênicas", "", "", "A Pena e a Lei. Ariano Suassuna."], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "Clima de Risco, Eduardo Rajabally, TV Cultura"], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "Atividade antioxidante de frutas do cerrado"], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "OWERA. Xondaro Ka'aguy Reguá."], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "O que tem debaixo da Terra, Erica Miranda Suckow (HQ)&#13;"], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "Abuela Grillo, Denis Chacon"], ["V3", "24/08/26 - 31/08/26", "Obras Textuais e Audiovisuais", "", "", "Nobel Prize Chemistry 2025 / Metal-Organic Frameworks / Explained in Animation, Comic PathsalaGrillo, Denis Chacon"], ["V3", "24/08/26 - 31/08/26", "Redação", "", "Dissertação Argumentativa", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Exponencial e logaritmo", "Potenciação", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Exponencial e logaritmo", "Função exponencial", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Exponencial e logaritmo", "Logaritmo", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Exponencial e logaritmo", "Função logarítmica", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Geometria plana", "Polígonos", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Geometria plana", "Circunferência", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Geometria plana", "Quadriláteros", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Sequências numéricas", "Progressão aritmética", ""], ["V4", "28/09/26 - 05/10/26", "Matemática", "Sequências numéricas", "Progressão geométrica", ""], ["V4", "28/09/26 - 05/10/26", "Física", "Estática", "Centro de massa e torque", ""], ["V4", "28/09/26 - 05/10/26", "Física", "Gravitação", "Leis de Kepler", ""], ["V4", "28/09/26 - 05/10/26", "Física", "Gravitação", "Gravitação", ""], ["V4", "28/09/26 - 05/10/26", "Física", "Dinâmica", "Mecânica impulsiva e colisões", ""], ["V4", "28/09/26 - 05/10/26", "Física", "Dinâmica", "Polias", ""], ["V4", "28/09/26 - 05/10/26", "Química", "Química geral", "Ligações químicas", ""], ["V4", "28/09/26 - 05/10/26", "Química", "Química geral", "Leis ponderais e Estequiometria", ""], ["V4", "28/09/26 - 05/10/26", "Química", "Química geral", "Polaridade", ""], ["V4", "28/09/26 - 05/10/26", "Química", "Química geral", "Interações intermoleculares", ""], ["V4", "28/09/26 - 05/10/26", "Química", "Química geral", "Geometria molecular", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Ecologia", "Ciclos biogeoquímicos", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Ecologia", "Desequilíbrios ambientais", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Ecologia", "Biomas", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Ecologia", "Relações ecológicas", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Citologia e transportes", "Citologia e transportes", ""], ["V4", "28/09/26 - 05/10/26", "Biologia", "Corpo humano", "Sexualidade", ""], ["V4", "28/09/26 - 05/10/26", "Gramática", "Morfologia e sintaxe", "Período simples", ""], ["V4", "28/09/26 - 05/10/26", "Gramática", "Ferramentas gramaticais", "Vozes verbais", ""], ["V4", "28/09/26 - 05/10/26", "Literatura", "", "", "Soneto XVIII, William Shakespeare"], ["V4", "28/09/26 - 05/10/26", "Literatura", "", "", "Canção Peregrina, Graça Graúna"], ["V4", "28/09/26 - 05/10/26", "Literatura", "", "", "Ogum à Beira-Mar, Jeferson Tenório"], ["V4", "28/09/26 - 05/10/26", "Literatura", "", "", "Ao desconcerto do mundo, Luís de Camões"], ["V4", "28/09/26 - 05/10/26", "História", "História do Brasil", "Crise no sistema colonial", ""], ["V4", "28/09/26 - 05/10/26", "História", "História do Brasil", "Os povos originários", ""], ["V4", "28/09/26 - 05/10/26", "História", "História Geral", "Colonização hispânica, francesa, inglesa e holandesa", ""], ["V4", "28/09/26 - 05/10/26", "História", "História Geral", "Grandes navegações e povos pré-colombianos", ""], ["V4", "28/09/26 - 05/10/26", "Geografia", "Geografia Humana", "Agricultura e agropecuária", ""], ["V4", "28/09/26 - 05/10/26", "Geografia", "Geografia Humana", "Industrialização", ""], ["V4", "28/09/26 - 05/10/26", "Geografia", "Geografia Humana", "Urbanização", ""], ["V4", "28/09/26 - 05/10/26", "Geografia", "Geografia Humana", "Globalização", ""], ["V4", "28/09/26 - 05/10/26", "Filo/socio", "", "", "Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil"], ["V4", "28/09/26 - 05/10/26", "Filo/socio", "", "", "Apologia de Sócrates, Platão"], ["V4", "28/09/26 - 05/10/26", "Artes visuais", "", "", "Universidade de Sankore"], ["V4", "28/09/26 - 05/10/26", "Artes visuais", "", "", "Forró Pé de Serra, J. Borges"], ["V4", "28/09/26 - 05/10/26", "Artes musicais", "", "", "Saga da Amazônia (versão Socorro Lira), Vital Farias"], ["V4", "28/09/26 - 05/10/26", "Artes musicais", "", "", "Sinfonia 2 – Brasília – 3 mov. – Restos de um reinado negro, César Guerra Peixe"], ["V4", "28/09/26 - 05/10/26", "Artes musicais", "", "", "Obrigado Darcy (O Brasil que vai além), Emicida"], ["V4", "28/09/26 - 05/10/26", "Artes cênicas", "", "", "Medeia, Eurípedes"], ["V4", "28/09/26 - 05/10/26", "Artes cênicas", "", "", "A Pena e a Lei. Ariano Suassuna."], ["V4", "28/09/26 - 05/10/26", "Obras Textuais e Audiovisuais", "", "", "GPS, como funciona, JAES Company Português"], ["V4", "28/09/26 - 05/10/26", "Obras Textuais e Audiovisuais", "", "", "Terraplanismo, Pós-Verdade e as promessas não cumpridas da modernidade. Mariana Alvim."], ["V4", "28/09/26 - 05/10/26", "Obras Textuais e Audiovisuais", "", "", "Discurso no Concílio de Clermont, Papa Urbano II"], ["V4", "28/09/26 - 05/10/26", "Obras Textuais e Audiovisuais", "", "", "As redes sociais são uma armadilha, Zygmunt Bauman&#13;"], ["V4", "28/09/26 - 05/10/26", "Obras Textuais e Audiovisuais", "", "", "A física da corrida, Átila Lamarino"], ["V4", "28/09/26 - 05/10/26", "Redação", "", "Dissertação Argumentativa", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Sequências numéricas", "Progressão aritmética", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Sequências numéricas", "Progressão Geométrica", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Geometria plana", "Triângulos", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Geometria plana", "Circunferência", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Exponencial e logaritmo", "Função exponencial", ""], ["V5", "02/11/26 - 16/11/26", "Matemática", "Exponencial e logaritmo", "Função logarítmica", ""], ["V5", "02/11/26 - 16/11/26", "Física", "Cinemática", "MRU e MRUV", ""], ["V5", "02/11/26 - 16/11/26", "Física", "Gravitação", "Leis de Kepler", ""], ["V5", "02/11/26 - 16/11/26", "Física", "Gravitação", "Gravitação", ""], ["V5", "02/11/26 - 16/11/26", "Física", "Dinâmica", "Leis de newton", ""], ["V5", "02/11/26 - 16/11/26", "Física", "Dinâmica", "Trabalho e energia", ""], ["V5", "02/11/26 - 16/11/26", "Química", "Química geral", "Tabela periódica", ""], ["V5", "02/11/26 - 16/11/26", "Química", "Química geral", "Leis ponderais e Estequiometria", ""], ["V5", "02/11/26 - 16/11/26", "Química", "Química geral", "Interações intermoleculares", ""], ["V5", "02/11/26 - 16/11/26", "Química", "Química geral", "Polaridade", ""], ["V5", "02/11/26 - 16/11/26", "Química", "Química geral", "Geometria molecular", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Ecologia", "Ciclos biogeoquímicos", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Ecologia", "Biomas brasileiros", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Ecologia", "Desequilíbrios ambientais", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Citologia", "Citologia e transportes", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Bioquímica", "Metabolismo energético", ""], ["V5", "02/11/26 - 16/11/26", "Biologia", "Evolução", "Origem da vida", ""], ["V5", "02/11/26 - 16/11/26", "Gramática", "Morfologia e sintaxe", "Período simples", ""], ["V5", "02/11/26 - 16/11/26", "Gramática", "Morfologia e sintaxe", "Período composto", ""], ["V5", "02/11/26 - 16/11/26", "Gramática", "Ferramentas gramaticais", "Variação linguística", ""], ["V5", "02/11/26 - 16/11/26", "Literatura", "", "", "Mudam-se os tempos, mudam-se as vontades, Luís de Camões"], ["V5", "02/11/26 - 16/11/26", "Literatura", "", "", "Bendito seja o dia, o mês, o ano, Francesco Petrarca&#13;"], ["V5", "02/11/26 - 16/11/26", "Literatura", "", "", "Carta a el-Rei Dom Manoel sobre o achamento do Brasil Pero Vaz de Caminha (trecho)"], ["V5", "02/11/26 - 16/11/26", "Literatura", "", "", "O poeta na sua última hora de vida, Gregório de Matos"], ["V5", "02/11/26 - 16/11/26", "História", "História Geral", "Alta Idade Média", ""], ["V5", "02/11/26 - 16/11/26", "História", "História Geral", "Baixa Idade Média", ""], ["V5", "02/11/26 - 16/11/26", "História", "História Geral", "Pré-história", ""], ["V5", "02/11/26 - 16/11/26", "História", "História Geral", "Grécia Antiga", ""], ["V5", "02/11/26 - 16/11/26", "História", "História do Brasil", "Início da colonização", ""], ["V5", "02/11/26 - 16/11/26", "História", "História do Brasil", "O ciclo do açúcar", ""], ["V5", "02/11/26 - 16/11/26", "Geografia", "Geografia Física", "Geologia, relevo e solos", ""], ["V5", "02/11/26 - 16/11/26", "Geografia", "Geografia Humana", "Agricultura e agropecuária", ""], ["V5", "02/11/26 - 16/11/26", "Geografia", "Geografia Humana", "Cartografia e escalas cartográficas", ""], ["V5", "02/11/26 - 16/11/26", "Geografia", "Geografia Humana", "Questão ambiental e Saneamento básico", ""], ["V5", "02/11/26 - 16/11/26", "Filo/socio", "", "", "Incisos I a XII do Artigo 5º da Constituição da República Federativa do Brasil&#13;"], ["V5", "02/11/26 - 16/11/26", "Filo/socio", "", "", "Apologia de Sócrates, Platão"], ["V5", "02/11/26 - 16/11/26", "Artes Visuais", "", "", "Ourives trabalhando, Tumba 181"], ["V5", "02/11/26 - 16/11/26", "Artes Visuais", "", "", "Mosaico de Teodora, Basílica de San Vitale"], ["V5", "02/11/26 - 16/11/26", "Artes Visuais", "", "", "Igreja de São Jorge"], ["V5", "02/11/26 - 16/11/26", "Artes Musicais", "", "", "Sinfonia das Florestas, Ricardo Tacuchian"], ["V5", "02/11/26 - 16/11/26", "Artes Musicais", "", "", "Ondas do mar de Vigo, Martin Codax"], ["V5", "02/11/26 - 16/11/26", "Artes Musicais", "", "", "Tiro ao Álvaro (versão dos Demônios da Garoa), Adoniran Barbosa"], ["V5", "02/11/26 - 16/11/26", "Artes Cênicas", "", "", "Medeia, Eurípides"], ["V5", "02/11/26 - 16/11/26", "Artes Cênicas", "", "", "A Pena e a Lei. Ariano Suassuna."], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "Terraplanismo, Pós-Verdade e as promessas não cumpridas da modernidade. Mariana Alvim."], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "Falas da Terra. Globo."], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "O Cerrado está morrendo. Revista Darcy nº 21.&#13;"], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "Garimpo de ouro na Amazônia: a origem da crise sanitária Yanomami, Paulo Cesar Basta&#13;"], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "Ideias para adiar o fim do mundo, Ailton Krenak&#13;"], ["V5", "02/11/26 - 16/11/26", "Obras Textuais e Audiovisuais", "", "", "América Latina, Fábio Brazz"], ["V5", "02/11/26 - 16/11/26", "Redação", "", "Dissertação Argumentativa", ""]];
var COR = {"referencia": "#D9EAF7", "preencher": "#FFF2CC", "automatico": "#E7E6E6", "caixa": "#D9EAD3", "titulo": "#17365D", "totais": "#D9D9D9"};
var LINHAS_BLOCO = 40;
var LINHAS_PESSOAS = 25;

function montarPlanilhaPAS1() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  forcarLocalePtBr(ss);
  if (ss.getName().indexOf('sans titre') >= 0 || ss.getName().indexOf('Untitled') >= 0) {
    ss.rename('Simulados PAS 1 — 2026 · controle');
  }

  criarConfig(ss);
  criarMatriz(ss);
  PROVAS.forEach(function (p) { criarAbaProva(ss, p); });
  criarLem(ss);
  criarRedacao(ss);
  criarPessoas(ss);
  criarRevisao(ss);
  ordenarAbas(ss);
  removerAbaPadrao(ss);

  try {
    SpreadsheetApp.getUi().alert('Planilha do PAS 1 montada. Confira a aba _CONFIG antes de encomendar.');
  } catch (e) { /* rodando sem interface */ }
}

/* ------------------------------------------------------------------ utils */

/**
 * setSpreadsheetLocale não comita a tempo de as fórmulas escritas na MESMA
 * execução já reconhecerem os nomes de função em português (observado em
 * 2026-07-31: planilha nasceu com locale fr, "SE" saía como #NAME?/Fonction
 * inconnue mesmo com o locale setado antes). Força, dá flush, confere e
 * tenta de novo antes de seguir — só então é seguro escrever fórmulas em
 * SE/SOMA/PROCV/etc.
 */
function forcarLocalePtBr(ss) {
  for (var tentativa = 0; tentativa < 3; tentativa++) {
    ss.setSpreadsheetLocale('pt_BR');
    SpreadsheetApp.flush();
    Utilities.sleep(1200);
    if (ss.getSpreadsheetLocale() === 'pt_BR') return;
  }
  throw new Error('Não consegui fixar o locale pt_BR da planilha (ficou em "' +
    ss.getSpreadsheetLocale() + '"). Rode Arquivo > Configurações > Local > ' +
    'Brasil manualmente e execute montarPlanilhaPAS1 de novo.');
}

function aba(ss, nome) {
  var s = ss.getSheetByName(nome);
  return s ? s : ss.insertSheet(nome);
}

function col(n) {  // 1 -> A
  var s = '';
  while (n > 0) { var r = (n - 1) % 26; s = String.fromCharCode(65 + r) + s; n = Math.floor((n - 1) / 26); }
  return s;
}

function cabecalho(sheet, titulos, larguras) {
  sheet.getRange(1, 1, 1, titulos.length).setValues([titulos])
       .setFontWeight('bold').setBackground(COR.titulo).setFontColor('#FFFFFF')
       .setVerticalAlignment('middle').setWrap(true);
  sheet.setRowHeight(1, 40);
  for (var i = 0; i < larguras.length; i++) sheet.setColumnWidth(i + 1, larguras[i]);
  sheet.setFrozenRows(1);
}

function caixas(sheet, linha, coluna, nLinhas) {
  var rg = sheet.getRange(linha, coluna, nLinhas, 1);
  rg.insertCheckboxes();
  rg.setBackground(COR.caixa).setHorizontalAlignment('center');
}

function menu(sheet, linha, coluna, nLinhas, valores, permitirOutros) {
  if (!valores.length) return;
  var regra = SpreadsheetApp.newDataValidation().requireValueInList(valores, true)
              .setAllowInvalid(!!permitirOutros).build();
  sheet.getRange(linha, coluna, nLinhas, 1).setDataValidation(regra);
}

/* ----------------------------------------------------------------- _CONFIG */

function criarConfig(ss) {
  var s = aba(ss, '_CONFIG');
  if (s.getLastRow() > 1) { return; }   // já configurada: não sobrescreve valores
  var dados = [
    ['Parâmetro', 'Valor', 'Observação'],
    ['Preço por item de exatas (R$)', 12, 'Confirmado pelo coordenador em 31/07/2026'],
    ['Preço por item de humanas (R$)', 10, 'Confirmado pelo coordenador em 31/07/2026'],
    ['Adicional por imagem autoral (R$)', '', 'Cobrança POR IMAGEM — preencha só se for esta a forma'],
    ['Adicional por bloco com imagem (R$)', '', 'Cobrança POR BLOCO — preencha só se for esta a forma'],
    ['Valor da proposta de redação (R$)', '', 'Uma proposta por prova'],
    ['Preço por item de língua estrangeira (R$)', 10, 'Tratado como humanas'],
    ['Itens de LEM por idioma por prova', 10, 'Inglês e espanhol'],
    ['', '', ''],
    ['COMO FUNCIONA', '', ''],
    ['Valor do bloco', '', '= exatas × preço exatas + humanas × preço humanas + imagem'],
    ['Imagem', '', 'Preencha APENAS uma das duas linhas de adicional. Se as duas estiverem preenchidas, as duas somam.'],
  ];
  s.getRange(1, 1, dados.length, 3).setValues(dados);
  s.getRange(1, 1, 1, 3).setFontWeight('bold').setBackground(COR.titulo).setFontColor('#FFFFFF');
  s.getRange(2, 2, 7, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(9, 1, 1, 3).setBackground('#FFFFFF');
  s.getRange(10, 1, 1, 3).setFontWeight('bold');
  s.setColumnWidth(1, 280); s.setColumnWidth(2, 120); s.setColumnWidth(3, 520);
  s.setFrozenRows(1);
}

function refConfig(linha) { return "_CONFIG!$B$" + linha; }

/* ------------------------------------------------------------------ MATRIZ */

function criarMatriz(ss) {
  var s = aba(ss, 'MATRIZ');
  s.clear();
  var cab = ['Prova', 'Janela de aplicação', 'Matéria', 'Frente', 'Conteúdo', 'Obra'];
  cabecalho(s, cab, [70, 170, 150, 200, 300, 420]);
  if (MATRIZ.length) s.getRange(2, 1, MATRIZ.length, 6).setValues(MATRIZ);
  s.getRange(2, 1, Math.max(MATRIZ.length, 1), 6).setBackground(COR.referencia);
  s.getRange(1, 1, s.getMaxRows(), 6).setFontSize(10);
  s.setFrozenColumns(1);
}

/* -------------------------------------------------------------- abas prova */

function criarAbaProva(ss, prova) {
  var nova = !ss.getSheetByName(prova);
  var s = aba(ss, prova);
  cabecalho(s, CAB_BLOCO, LARG_BLOCO);

  var n = LINHAS_BLOCO;
  var lin = 2;

  // faixas de cor por natureza da coluna
  s.getRange(lin, 1, n, 7).setBackground(COR.preencher);    // A..G planejamento
  s.getRange(lin, 8, n, 2).setBackground(COR.preencher);    // H,I itens
  s.getRange(lin, 10, n, 1).setBackground(COR.automatico);  // J total
  s.getRange(lin, 11, n, 5).setBackground(COR.preencher);   // K..O
  s.getRange(lin, 16, n, 1).setBackground(COR.preencher);   // P nº resp
  s.getRange(lin, 17, n, 1).setBackground(COR.automatico);  // Q responsável
  s.getRange(lin, 20, n, 1).setBackground(COR.preencher);   // T nº revisor
  s.getRange(lin, 21, n, 1).setBackground(COR.automatico);  // U revisor
  s.getRange(lin, 22, n, 1).setBackground(COR.automatico);  // V valor
  s.getRange(lin, 23, n, 1).setBackground(COR.preencher);   // W observações

  caixas(s, lin, 18, n);   // R entregue
  caixas(s, lin, 19, n);   // S recebido

  // menus: conteúdos liberados NAQUELA prova (a restrição longitudinal)
  var libera = CONTEUDOS[prova] || [];
  var acervo = libera.concat(OBRAS[prova] || []);
  [5, 6, 7].forEach(function (c) { menu(s, lin, c, n, acervo, false); });
  menu(s, lin, 13, n, TIPOS_ESTIMULO, true);

  // fórmulas
  var fTotal = [], fResp = [], fRev = [], fValor = [];
  for (var i = 0; i < n; i++) {
    var r = lin + i;
    fTotal.push(['=IF(SUM(H' + r + ':I' + r + ')=0;"";SUM(H' + r + ':I' + r + '))']);
    fResp.push(['=IFERROR(VLOOKUP(P' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fRev.push(['=IFERROR(VLOOKUP(T' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fValor.push(['=IF(J' + r + '="";"";H' + r + '*' + refConfig(2) + '+I' + r + '*' + refConfig(3) +
                 '+IF(N(L' + r + ')>0;N(L' + r + ')*N(' + refConfig(4) + ')+N(' + refConfig(5) + ');0))']);
  }
  s.getRange(lin, 10, n, 1).setFormulas(fTotal);
  s.getRange(lin, 17, n, 1).setFormulas(fResp);
  s.getRange(lin, 21, n, 1).setFormulas(fRev);
  s.getRange(lin, 22, n, 1).setFormulas(fValor).setNumberFormat('R$ #,##0.00');

  // linha de totais
  var tot = lin + n;
  s.getRange(tot, 1).setValue('TOTAIS').setFontWeight('bold');
  s.getRange(tot, 8).setFormula('=SUM(H' + lin + ':H' + (tot - 1) + ')');
  s.getRange(tot, 9).setFormula('=SUM(I' + lin + ':I' + (tot - 1) + ')');
  s.getRange(tot, 10).setFormula('=SUM(J' + lin + ':J' + (tot - 1) + ')');
  s.getRange(tot, 12).setFormula('=SUM(L' + lin + ':L' + (tot - 1) + ')');
  s.getRange(tot, 22).setFormula('=SUM(V' + lin + ':V' + (tot - 1) + ')').setNumberFormat('R$ #,##0.00');
  s.getRange(tot, 1, 1, CAB_BLOCO.length).setBackground(COR.totais).setFontWeight('bold');

  // cabeçalho informativo da prova
  if (nova) {
    s.getRange(1, 1).setNote('Simulado ' + prova + ' — aplicação ' + (PERIODOS[prova] || '') +
      '\nOs menus de Conteúdo 1/2/3 trazem SÓ o que a matriz libera nesta prova.');
  }

  formatacaoCondicionalProva(s, lin, n);
  s.setFrozenColumns(2);
}

function formatacaoCondicionalProva(s, lin, n) {
  var faixa = s.getRange(lin, 1, n, CAB_BLOCO.length);
  var regras = [];
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$S' + lin + '=TRUE')
    .setBackground('#D9D2E9').setRanges([faixa]).build());
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$R' + lin + '=TRUE')
    .setBackground('#D9EAD3').setRanges([faixa]).build());
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=E($J' + lin + '<>"";$P' + lin + '="")')
    .setBackground('#FCE5CD').setRanges([faixa]).build());
  s.setConditionalFormatRules(regras);
}

/* --------------------------------------------------------------------- LEM */

function criarLem(ss) {
  if (ss.getSheetByName('LEM')) return;
  var s = aba(ss, 'LEM');
  var cab = ['Prova', 'Idioma', 'Faixa de itens', 'Gênero do texto-base', 'Foco',
             'Nº de itens', 'Nº resp.', 'Responsável', 'Entregue', 'Recebido', 'Valor (R$)', 'Observações'];
  cabecalho(s, cab, [70, 100, 110, 240, 240, 90, 70, 150, 85, 85, 110, 260]);
  var linhas = [];
  PROVAS.forEach(function (p) {
    ['Inglês', 'Espanhol'].forEach(function (idioma) {
      linhas.push([p, idioma, '1-10', '', '', 10, '', '', false, false, '', '']);
    });
  });
  s.getRange(2, 1, linhas.length, cab.length).setValues(linhas);
  s.getRange(2, 1, linhas.length, 3).setBackground(COR.referencia);
  s.getRange(2, 4, linhas.length, 4).setBackground(COR.preencher);
  s.getRange(2, 8, linhas.length, 1).setBackground(COR.automatico);
  caixas(s, 2, 9, linhas.length);
  caixas(s, 2, 10, linhas.length);
  var fR = [], fV = [];
  for (var i = 0; i < linhas.length; i++) {
    var r = 2 + i;
    fR.push(['=IFERROR(VLOOKUP(G' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fV.push(['=F' + r + '*' + refConfig(7)]);
  }
  s.getRange(2, 8, linhas.length, 1).setFormulas(fR);
  s.getRange(2, 11, linhas.length, 1).setFormulas(fV).setNumberFormat('R$ #,##0.00');
}

/* ----------------------------------------------------------------- REDACAO */

function criarRedacao(ss) {
  if (ss.getSheetByName('REDACAO')) return;
  var s = aba(ss, 'REDACAO');
  var cab = ['Prova', 'Janela', 'Eixo temático', 'Tema / proposta', 'Textos motivadores',
             'Critérios de correção', 'Nº resp.', 'Responsável', 'Entregue', 'Recebido',
             'Valor (R$)', 'Observações'];
  cabecalho(s, cab, [70, 170, 200, 320, 320, 300, 70, 150, 85, 85, 110, 260]);
  var linhas = PROVAS.map(function (p) {
    return [p, PERIODOS[p] || '', '', '', '', '', '', '', false, false, '', ''];
  });
  s.getRange(2, 1, linhas.length, cab.length).setValues(linhas);
  s.getRange(2, 1, linhas.length, 2).setBackground(COR.referencia);
  s.getRange(2, 3, linhas.length, 4).setBackground(COR.preencher);
  s.getRange(2, 8, linhas.length, 1).setBackground(COR.automatico);
  caixas(s, 2, 9, linhas.length);
  caixas(s, 2, 10, linhas.length);
  var fR = [], fV = [];
  for (var i = 0; i < linhas.length; i++) {
    var r = 2 + i;
    fR.push(['=IFERROR(VLOOKUP(G' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fV.push(['=' + refConfig(6)]);
  }
  s.getRange(2, 8, linhas.length, 1).setFormulas(fR);
  s.getRange(2, 11, linhas.length, 1).setFormulas(fV).setNumberFormat('R$ #,##0.00');
  s.getRange(1, 3).setNote('Regra longitudinal: os cinco temas não podem orbitar o mesmo eixo, ' +
    'e o tema conversa com as obras e blocos daquela prova.');
}

/* ---------------------------------------------------------------- PESSOAS  */

function criarPessoas(ss) {
  var nova = !ss.getSheetByName('PESSOAS');
  var s = aba(ss, 'PESSOAS');
  var cab = ['Nº', 'Nome', 'Chave de pagamento', 'Tipo de chave'];
  PROVAS.forEach(function (p) { cab.push('Valor ' + p + ' (R$)'); });
  cab = cab.concat(['LEM (R$)', 'Redação (R$)', 'Total elaboração (R$)',
                    'Total revisão (R$)', 'Ajuste manual (R$)', 'Motivo do ajuste',
                    'Total geral (R$)']);
  PROVAS.forEach(function (p) { cab.push('Pago ' + p); });
  var larg = [50, 170, 220, 120, 105, 105, 105, 105, 105, 105, 105, 130, 125, 120, 240, 125, 80, 80, 80, 80, 80];
  cabecalho(s, cab, larg);

  var n = LINHAS_PESSOAS;
  if (nova) {
    var nums = [];
    for (var i = 1; i <= n; i++) nums.push([i]);
    s.getRange(2, 1, n, 1).setValues(nums);
  }
  s.getRange(2, 1, n, 4).setBackground(COR.preencher);
  menu(s, 2, 4, n, ['CPF', 'Telefone', 'E-mail', 'Aleatória'], true);

  var fs = {};
  for (var p = 0; p < PROVAS.length; p++) fs[5 + p] = [];
  var fLem = [], fRed = [], fElab = [], fRev = [], fGeral = [];
  for (var i = 0; i < n; i++) {
    var r = 2 + i;
    for (var k = 0; k < PROVAS.length; k++) {
      fs[5 + k].push(['=SUMIF(' + PROVAS[k] + "!$Q:$Q;$B" + r + ';' + PROVAS[k] + '!$V:$V)']);
    }
    fLem.push(['=SUMIF(LEM!$H:$H;$B' + r + ';LEM!$K:$K)']);
    fRed.push(['=SUMIF(REDACAO!$H:$H;$B' + r + ';REDACAO!$K:$K)']);
    fElab.push(['=SUM(E' + r + ':K' + r + ')']);
    fRev.push(['=SUMIF(REVISAO!$B:$B;$B' + r + ';REVISAO!$J:$J)']);
    fGeral.push(['=L' + r + '+M' + r + '+N(N' + r + ')']);
  }
  for (var k2 = 0; k2 < PROVAS.length; k2++) {
    s.getRange(2, 5 + k2, n, 1).setFormulas(fs[5 + k2]).setNumberFormat('R$ #,##0.00');
  }
  s.getRange(2, 10, n, 1).setFormulas(fLem).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 11, n, 1).setFormulas(fRed).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setFormulas(fElab).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 13, n, 1).setFormulas(fRev).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 14, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 15, n, 1).setBackground(COR.preencher);
  s.getRange(2, 16, n, 1).setFormulas(fGeral).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 5, n, 9).setBackground(COR.automatico);
  s.getRange(2, 16, n, 1).setBackground(COR.automatico).setFontWeight('bold');
  for (var c = 0; c < PROVAS.length; c++) caixas(s, 2, 17 + c, n);

  var tot = 2 + n;
  s.getRange(tot, 2).setValue('TOTAIS').setFontWeight('bold');
  for (var c2 = 5; c2 <= 16; c2++) {
    s.getRange(tot, c2).setFormula('=SUM(' + col(c2) + '2:' + col(c2) + (tot - 1) + ')')
     .setNumberFormat('R$ #,##0.00');
  }
  s.getRange(tot, 1, 1, cab.length).setBackground(COR.totais).setFontWeight('bold');

  // alerta: tem valor a receber e não tem chave cadastrada
  var faixa = s.getRange(2, 1, n, 4);
  s.setConditionalFormatRules([SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=E($P2>0;$C2="")').setBackground('#F4CCCC')
    .setRanges([faixa]).build()]);
  s.setFrozenColumns(2);
}

/* ---------------------------------------------------------------- REVISAO  */

function criarRevisao(ss) {
  if (ss.getSheetByName('REVISAO')) return;
  var s = aba(ss, 'REVISAO');
  var cab = ['Nº rev.', 'Revisor', 'Valor por lote (R$)'];
  PROVAS.forEach(function (p) { cab.push(p); });
  cab = cab.concat(['Lotes concluídos', 'Total devido (R$)', 'Já pago (R$)', 'Saldo (R$)', 'Observações']);
  cabecalho(s, cab, [70, 170, 130, 70, 70, 70, 70, 70, 120, 130, 120, 120, 260]);

  var n = 10;
  s.getRange(2, 1, n, 1).setBackground(COR.preencher);
  s.getRange(2, 2, n, 1).setBackground(COR.automatico);
  s.getRange(2, 3, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  for (var c = 0; c < PROVAS.length; c++) caixas(s, 2, 4 + c, n);
  s.getRange(2, 9, n, 2).setBackground(COR.automatico);
  s.getRange(2, 11, n, 1).setBackground(COR.preencher).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setBackground(COR.automatico).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 13, n, 1).setBackground(COR.preencher);

  var fNome = [], fLotes = [], fTot = [], fSaldo = [];
  for (var i = 0; i < n; i++) {
    var r = 2 + i;
    fNome.push(['=IFERROR(VLOOKUP(A' + r + ';PESSOAS!$A$2:$B$' + (LINHAS_PESSOAS + 1) + ';2;FALSE);"")']);
    fLotes.push(['=COUNTIF(D' + r + ':H' + r + ';TRUE)']);
    fTot.push(['=N(C' + r + ')*I' + r]);
    fSaldo.push(['=J' + r + '-N(K' + r + ')']);
  }
  s.getRange(2, 2, n, 1).setFormulas(fNome);
  s.getRange(2, 9, n, 1).setFormulas(fLotes);
  s.getRange(2, 10, n, 1).setFormulas(fTot).setNumberFormat('R$ #,##0.00');
  s.getRange(2, 12, n, 1).setFormulas(fSaldo).setNumberFormat('R$ #,##0.00');

  var tot = 2 + n;
  s.getRange(tot, 2).setValue('TOTAIS').setFontWeight('bold');
  [10, 11, 12].forEach(function (c) {
    s.getRange(tot, c).setFormula('=SUM(' + col(c) + '2:' + col(c) + (tot - 1) + ')')
     .setNumberFormat('R$ #,##0.00');
  });
  s.getRange(tot, 1, 1, cab.length).setBackground(COR.totais).setFontWeight('bold');
  s.getRange(1, 4).setNote('Uma caixa por prova. O pagamento é por lote fechado: marque a prova revisada e o total sai sozinho.');
}

/* ------------------------------------------------------------------ ordem  */

function ordenarAbas(ss) {
  var ordem = ['V1', 'V2', 'V3', 'V4', 'V5', 'LEM', 'REDACAO', 'MATRIZ', 'PESSOAS', 'REVISAO', '_CONFIG'];
  for (var i = 0; i < ordem.length; i++) {
    var s = ss.getSheetByName(ordem[i]);
    if (s) { ss.setActiveSheet(s); ss.moveActiveSheet(i + 1); }
  }
  // _CONFIG fica visível de propósito: é onde os preços são conferidos.
}

function removerAbaPadrao(ss) {
  ['Página1', 'Sheet1', 'Feuille 1', 'Folha1'].forEach(function (nome) {
    var s = ss.getSheetByName(nome);
    if (s && s.getLastRow() === 0) ss.deleteSheet(s);
  });
}
