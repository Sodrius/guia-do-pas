import csv
import zipfile
from pathlib import Path

import xlsxwriter


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "templates" / "controle_operacional_ssa1.xlsx"
VALOR_ITEM = 30

# nome_aba, prova-espelho, pasta, ano do espelho, índice do simulado
SIMULADOS = (
    ("SIMULADO 1", "SSA 1 — Processo 2025", "simulado_01_ssa1", 2025, 1),
    ("SIMULADO 2", "SSA 1 — Processo 2026", "simulado_02_ssa1", 2026, 2),
)

PESSOAS = (
    (1, "Arthur Dioclecio"),
    (2, "Mariana Kaori"),
    (3, "Luiz Pedro"),
    (4, "Ian Bicudo"),
    (5, "Aline Yume"),
)

# Conteúdo já definido no ciclo atual. A partir da montagem, o conteúdo de cada
# item passa a viver na planilha ao vivo; isto serve só para a primeira geração
# não perder o que já foi digitado. Estrutura: {índice_simulado: {nº do item:
# {"conteudo": ..., "criador": ...}}}. Pode ser esvaziado em ciclos futuros.
CONTEUDO_INICIAL = {
    1: {
        1: {"conteudo": "Variação linguística", "criador": 1},
        2: {"conteudo": "Variação linguística", "criador": 1},
        46: {"conteudo": "PA e PG", "criador": 3},
        47: {"conteudo": "Funções e função do 1°", "criador": 3},
        68: {"conteudo": "Origem da vida", "criador": 2},
        69: {"conteudo": "Citologia", "criador": 2},
        70: {"conteudo": "Cinemática", "criador": 4},
        74: {"conteudo": "Conhecimentos básicos fundamentais da física", "criador": 4},
    },
}

# Ordem das colunas definida pelo usuário na planilha ao vivo:
# bloco de referência, Gabarito, e depois o fluxo do item
# (Nº do criador -> Criador -> Feito -> Revisado -> R$ -> Arquivo -> Observações).
COLUNAS_ITENS = [
    "ID",
    "Prova-espelho",
    "Dia do espelho",
    "Item do espelho",
    "Print do espelho",
    "Matéria",
    "Conteúdo pedido",
    "Nível (0 a 10)",
    "Tem obra?",
    "Qual obra?",
    "Tem imagem?",
    "Gabarito",
    "Nº do criador",
    "Criador",
    "Feito",
    "Revisado",
    "R$",
    "Arquivo da questão pronta",
    "Observações",
]

MAPA_MATERIAS = {
    "lingua_portuguesa": "Português",
    "arte": "Arte",
    "educacao_fisica": "Educação Física",
    "lingua_estrangeira": "Língua estrangeira",
    "geografia": "Geografia",
    "historia": "História",
    "filosofia": "Filosofia",
    "sociologia": "Sociologia",
    "matematica": "Matemática",
    "biologia": "Biologia",
    "fisica": "Física",
    "quimica": "Química",
}


def carregar_metadados(ano):
    arquivo = (
        ROOT
        / "corpus"
        / "processed"
        / "ssa_upe"
        / "ssa1"
        / f"processo_{ano}"
        / "metadados_itens.csv"
    )
    resultado = {}
    if not arquivo.exists():
        return resultado
    with arquivo.open(encoding="utf-8-sig", newline="") as stream:
        for linha in csv.DictReader(stream):
            numero = int(linha["numero_global"])
            resultado[numero] = {
                "materia": MAPA_MATERIAS.get(
                    linha["classificacao_principal"], linha["classificacao_principal"]
                ),
                "print": Path(linha.get("arquivo_imagem", "")).name,
            }
    return resultado


def criar_formatos(workbook):
    return {
        "titulo": workbook.add_format(
            {"bold": True, "font_size": 16, "font_color": "white", "bg_color": "#17365D"}
        ),
        "texto": workbook.add_format({"text_wrap": True, "valign": "top"}),
        "celula": workbook.add_format({"text_wrap": True, "valign": "top"}),
        "entrada": workbook.add_format(
            {"text_wrap": True, "valign": "top", "bg_color": "#FFF2CC"}
        ),
        "entrada_inteiro": workbook.add_format(
            {"num_format": "0", "valign": "top", "bg_color": "#FFF2CC"}
        ),
        "referencia": workbook.add_format(
            {"text_wrap": True, "valign": "top", "bg_color": "#D9EAF7"}
        ),
        "automatico": workbook.add_format(
            {"text_wrap": True, "valign": "top", "bg_color": "#E7E6E6"}
        ),
        "automatico_dinheiro": workbook.add_format(
            {
                "num_format": 'R$ #,##0.00',
                "text_wrap": True,
                "valign": "top",
                "bg_color": "#E7E6E6",
            }
        ),
        "dinheiro": workbook.add_format(
            {"num_format": 'R$ #,##0.00', "text_wrap": True, "valign": "top"}
        ),
        "checkbox": workbook.add_format(
            {"align": "center", "valign": "vcenter", "bg_color": "#D9EAD3"}
        ),
        "percentual": workbook.add_format(
            {"num_format": "0%", "valign": "top", "bg_color": "#FFF2CC"}
        ),
        "verde": workbook.add_format({"bg_color": "#D9EAD3"}),
        "roxo": workbook.add_format({"bg_color": "#D9D2E9"}),
        "amarelo": workbook.add_format({"bg_color": "#FFF2CC"}),
        "total_rotulo": workbook.add_format(
            {"bold": True, "valign": "top", "bg_color": "#D9D9D9"}
        ),
        "total_dinheiro": workbook.add_format(
            {
                "bold": True,
                "num_format": "R$ #,##0.00",
                "valign": "top",
                "bg_color": "#D9D9D9",
            }
        ),
        "total_num": workbook.add_format(
            {"bold": True, "valign": "top", "bg_color": "#D9D9D9"}
        ),
    }


def criar_instrucoes(workbook, formatos):
    ws = workbook.add_worksheet("COMO USAR")
    ws.hide_gridlines(2)
    ws.merge_range("A1:F1", "Controle simples — dois simulados SSA 1", formatos["titulo"])
    instrucoes = [
        "1. Cada simulado tem sua própria aba (SIMULADO 1 e SIMULADO 2); cada linha corresponde ao número da prova oficial usada como espelho.",
        "2. SIMULADO 1 usa o processo 2025; SIMULADO 2 usa o processo 2026.",
        "3. Digite o Nº do criador. O nome aparecerá automaticamente na coluna ao lado.",
        "4. No Google Planilhas, execute uma vez o configurador fornecido em templates/google_sheets.",
        "5. Cada caixa Feito marcada soma R$ 30 para o criador. Obra ou imagem não altera o valor.",
        "6. A linha inteira fica verde quando Feito e roxa quando Revisado.",
        "7. Na aba PESSOAS, marque Pago S1 ou Pago S2 quando quitar o simulado inteiro; a linha TOTAIS mostra o total geral a pagar.",
        "8. Para o bônus, marque Haverá bônus? e escolha 12% ou 25%; os valores serão calculados.",
        "9. Cores: amarelo = preencher; verde = Feito; roxo = Revisado; azul/cinza = referência ou cálculo automático.",
    ]
    for linha, texto in enumerate(instrucoes, start=2):
        ws.merge_range(linha, 0, linha, 5, texto, formatos["texto"])
        ws.set_row(linha, 28)
    ws.set_column("A:A", 100)


def criar_simulado(workbook, formatos, nome_aba, espelho, pasta, ano, indice):
    """Cria uma aba de itens para um simulado. As duas abas são idênticas em
    formatação — só mudam o ID, o espelho e os metadados."""
    ws = workbook.add_worksheet(nome_aba)
    metadados = carregar_metadados(ano)
    conteudo_inicial = CONTEUDO_INICIAL.get(indice, {})
    ultima_linha = 90  # 90 itens: linhas 2 a 91 no Excel

    for numero in range(1, 91):
        linha = numero  # índice 0-based da linha na planilha (linha 1 = cabeçalho)
        excel = linha + 1
        dia = 1 if numero <= 45 else 2
        dados = metadados.get(numero, {})
        inicial = conteudo_inicial.get(numero, {})
        valores = [
            f"SIM{indice}-Q{numero:02d}",
            espelho,
            dia,
            numero,
            dados.get("print", ""),
            dados.get("materia", ""),
            inicial.get("conteudo", ""),
            "",
            "",
            "",
            "",
        ]
        for coluna, valor in enumerate(valores):
            formato = formatos["referencia"] if coluna <= 4 else formatos["entrada"]
            ws.write(linha, coluna, valor, formato)

        # 11=Gabarito (entrada), 12=Nº do criador (inteiro), 13=Criador (nome
        # automático), 14=Feito, 15=Revisado, 16=R$, 17=Arquivo, 18=Observações.
        ws.write_blank(linha, 11, None, formatos["entrada"])
        criador_inicial = inicial.get("criador")
        if criador_inicial is not None:
            ws.write_number(linha, 12, criador_inicial, formatos["entrada_inteiro"])
        else:
            ws.write_blank(linha, 12, None, formatos["entrada_inteiro"])
        ws.write_formula(
            linha,
            13,
            f'=IFERROR(VLOOKUP(M{excel},PESSOAS!$A$2:$B$31,2,FALSE),"")',
            formatos["automatico"],
            "",
        )
        ws.write_boolean(linha, 14, False, formatos["checkbox"])
        ws.write_boolean(linha, 15, False, formatos["checkbox"])
        ws.write_formula(
            linha, 16, f"=IF(O{excel},{VALOR_ITEM},0)", formatos["automatico_dinheiro"], 0
        )
        ws.write(linha, 17, f"simulados/{pasta}/questoes/Q{numero:03d}/", formatos["entrada"])
        ws.write_blank(linha, 18, None, formatos["entrada"])

    ws.add_table(
        0,
        0,
        ultima_linha,
        18,
        {
            "name": f"TabelaSimulado{indice}",
            "style": "Table Style Medium 2",
            "columns": [{"header": coluna} for coluna in COLUNAS_ITENS],
        },
    )
    ws.freeze_panes(1, 4)
    ws.set_row(0, 38)
    # Larguras seguindo a nova ordem: ...Tem imagem, Gabarito, Nº criador,
    # Criador, Feito, Revisado, R$, Arquivo, Observações.
    larguras = [21, 27, 14, 15, 45, 20, 28, 17, 13, 25, 14, 12, 14, 23, 9, 10, 12, 42, 35]
    for coluna, largura in enumerate(larguras):
        ws.set_column(coluna, coluna, largura)
    ws.set_column(12, 12, 14, formatos["entrada_inteiro"])  # Nº do criador sem .0

    ws.data_validation(1, 7, ultima_linha, 7, {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": 10})
    ws.data_validation(1, 8, ultima_linha, 8, {"validate": "list", "source": ["Sim", "Não"]})
    ws.data_validation(1, 10, ultima_linha, 10, {"validate": "list", "source": ["Sim", "Não"]})
    ws.data_validation(1, 12, ultima_linha, 12, {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 99})
    # Prioridade das cores da linha: roxo (Revisado, coluna P) vence verde
    # (Feito, coluna O), que vence o amarelo de "falta atribuir criador".
    # A primeira regra adicionada tem prioridade.
    ws.conditional_format(1, 0, ultima_linha, 18, {"type": "formula", "criteria": "=$P2=TRUE", "format": formatos["roxo"]})
    ws.conditional_format(1, 0, ultima_linha, 18, {"type": "formula", "criteria": "=$O2=TRUE", "format": formatos["verde"]})
    ws.conditional_format(1, 12, ultima_linha, 13, {"type": "formula", "criteria": '=AND($M2="",$O2=FALSE)', "format": formatos["amarelo"]})


def criar_pessoas(workbook, formatos):
    ws = workbook.add_worksheet("PESSOAS")
    cabecalho = [
        "Nº",
        "Nome",
        "Contato",
        "Chave/forma de pagamento",
        "Itens feitos S1",
        "Valor S1 (R$)",
        "Pago S1",
        "Itens feitos S2",
        "Valor S2 (R$)",
        "Pago S2",
        "Total base (R$)",
        "Haverá bônus?",
        "Percentual do bônus",
        "Valor bônus (R$)",
        "Total com bônus (R$)",
        "Total pago (R$)",
        "Saldo a pagar (R$)",
    ]
    pessoas = dict(PESSOAS)
    for linha, numero in enumerate(range(1, 31), start=1):
        excel = linha + 1
        nome = pessoas.get(numero, "")
        ws.write_number(linha, 0, numero, formatos["entrada_inteiro"])
        ws.write(linha, 1, nome, formatos["entrada"])
        ws.write_blank(linha, 2, None, formatos["entrada"])
        ws.write_blank(linha, 3, None, formatos["entrada"])
        ws.write_formula(linha, 4, f'=IF(B{excel}="","",COUNTIFS(\'SIMULADO 1\'!$M$2:$M$91,A{excel},\'SIMULADO 1\'!$O$2:$O$91,TRUE))', formatos["automatico"], "")
        ws.write_formula(linha, 5, f'=IF(B{excel}="","",E{excel}*{VALOR_ITEM})', formatos["automatico_dinheiro"], "")
        ws.write_boolean(linha, 6, False, formatos["checkbox"])
        ws.write_formula(linha, 7, f'=IF(B{excel}="","",COUNTIFS(\'SIMULADO 2\'!$M$2:$M$91,A{excel},\'SIMULADO 2\'!$O$2:$O$91,TRUE))', formatos["automatico"], "")
        ws.write_formula(linha, 8, f'=IF(B{excel}="","",H{excel}*{VALOR_ITEM})', formatos["automatico_dinheiro"], "")
        ws.write_boolean(linha, 9, False, formatos["checkbox"])
        ws.write_formula(linha, 10, f'=IF(B{excel}="","",F{excel}+I{excel})', formatos["automatico_dinheiro"], "")
        ws.write_boolean(linha, 11, False, formatos["checkbox"])
        ws.write_number(linha, 12, 0, formatos["percentual"])
        ws.write_formula(linha, 13, f'=IF(B{excel}="","",IF(L{excel},K{excel}*M{excel},0))', formatos["automatico_dinheiro"], "")
        ws.write_formula(linha, 14, f'=IF(B{excel}="","",K{excel}+N{excel})', formatos["automatico_dinheiro"], "")
        ws.write_formula(linha, 15, f'=IF(B{excel}="","",IF(G{excel},F{excel},0)+IF(J{excel},I{excel},0))', formatos["automatico_dinheiro"], "")
        ws.write_formula(linha, 16, f'=IF(B{excel}="","",O{excel}-P{excel})', formatos["automatico_dinheiro"], "")

    ws.add_table(
        0,
        0,
        30,
        16,
        {
            "name": "TabelaPessoas",
            "style": "Table Style Medium 4",
            "columns": [{"header": coluna} for coluna in cabecalho],
        },
    )

    # Linha de totais (fora da tabela): soma o que deve ser pago no geral.
    # Fica na linha 33 do Excel (índice 32), deixando a linha 32 em branco.
    tot = 32
    ws.write(tot, 0, "TOTAIS", formatos["total_rotulo"])
    for coluna in range(1, 4):
        ws.write_blank(tot, coluna, None, formatos["total_rotulo"])
    ws.write_formula(tot, 4, "=SUM(E2:E31)", formatos["total_num"])
    ws.write_formula(tot, 5, "=SUM(F2:F31)", formatos["total_dinheiro"])
    ws.write_blank(tot, 6, None, formatos["total_rotulo"])
    ws.write_formula(tot, 7, "=SUM(H2:H31)", formatos["total_num"])
    ws.write_formula(tot, 8, "=SUM(I2:I31)", formatos["total_dinheiro"])
    ws.write_blank(tot, 9, None, formatos["total_rotulo"])
    ws.write_formula(tot, 10, "=SUM(K2:K31)", formatos["total_dinheiro"])
    for coluna in (11, 12):
        ws.write_blank(tot, coluna, None, formatos["total_rotulo"])
    ws.write_formula(tot, 13, "=SUM(N2:N31)", formatos["total_dinheiro"])
    ws.write_formula(tot, 14, "=SUM(O2:O31)", formatos["total_dinheiro"])
    ws.write_formula(tot, 15, "=SUM(P2:P31)", formatos["total_dinheiro"])
    ws.write_formula(tot, 16, "=SUM(Q2:Q31)", formatos["total_dinheiro"])

    ws.freeze_panes(1, 0)
    ws.set_row(0, 38)
    larguras = [8, 24, 25, 30, 18, 19, 12, 18, 19, 12, 19, 17, 21, 19, 23, 20, 21]
    for coluna, largura in enumerate(larguras):
        ws.set_column(coluna, coluna, largura)
    ws.data_validation(1, 12, 30, 12, {"validate": "list", "source": [0, 0.12, 0.25]})
    ws.set_column(12, 12, 21, formatos["percentual"])


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    workbook = xlsxwriter.Workbook(OUTPUT)
    formatos = criar_formatos(workbook)
    criar_instrucoes(workbook, formatos)
    for nome_aba, espelho, pasta, ano, indice in SIMULADOS:
        criar_simulado(workbook, formatos, nome_aba, espelho, pasta, ano, indice)
    criar_pessoas(workbook, formatos)
    workbook.close()

    with zipfile.ZipFile(OUTPUT) as arquivo:
        # sheet1=COMO USAR, sheet2=SIMULADO 1, sheet3=SIMULADO 2, sheet4=PESSOAS
        simulado1 = arquivo.read("xl/worksheets/sheet2.xml")
        simulado2 = arquivo.read("xl/worksheets/sheet3.xml")
        planilha_pessoas = arquivo.read("xl/worksheets/sheet4.xml")
        textos = arquivo.read("xl/sharedStrings.xml")
        assert b"<c r=\"N2\"" in simulado1 and b"<c r=\"N2\"" in simulado2
        assert b"SIM1-Q01" in textos and b"SIM2-Q01" in textos
        assert b"Processo 2025" in textos and b"Processo 2026" in textos
        assert b"SIMULADO 1" in planilha_pessoas and b"SIMULADO 2" in planilha_pessoas
        assert b"0.12" in planilha_pessoas and b"0.25" in planilha_pessoas
        assert b"TOTAIS" in textos

    print(f"Criado e validado: {OUTPUT}")
    print("Compatível com Google Planilhas | 2 abas de 90 itens | valor fixo: R$ 30")


if __name__ == "__main__":
    main()
