import csv
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "templates" / "controle_operacional_ssa1.xlsx"
VALOR_ITEM = 30

SIMULADOS = (
    ("Simulado 1", "SSA 1 — Processo 2025", "simulado_01_ssa1", 2025),
    ("Simulado 2", "SSA 1 — Processo 2024", "simulado_02_ssa1", 2024),
)

PESSOAS = (
    (1, "Arthur Cortizo"),
    (2, "Daniel Amorim"),
    (3, "Davi"),
    (4, "João Lucas"),
    (5, "Júlia"),
    (6, "Lucca"),
    (7, "Manu Coura"),
)

COLUNAS_ITENS = [
    "ID",
    "Simulado",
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
    "Nº do criador",
    "Criador",
    "Feito (X)",
    "Arquivo da questão pronta",
    "Revisado (X)",
    "Gabarito",
    "Valor devido (R$)",
    "Pago (X)",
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


def carregar_metadados_2025():
    arquivo = (
        ROOT
        / "corpus"
        / "processed"
        / "ssa_upe"
        / "ssa1"
        / "processo_2025"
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
                    linha["classificacao_principal"],
                    linha["classificacao_principal"],
                ),
                "print": (
                    "corpus/processed/ssa_upe/ssa1/processo_2025/"
                    + linha["arquivo_imagem"]
                ),
            }
    return resultado


def estilizar_cabecalho(ws):
    for celula in ws[1]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = PatternFill("solid", fgColor="17365D")
        celula.alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[1].height = 36


def criar_instrucoes(wb):
    ws = wb.active
    ws.title = "COMO USAR"
    ws["A1"] = "Controle simples — dois simulados SSA 1"
    ws["A1"].font = Font(size=16, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor="17365D")
    ws.merge_cells("A1:F1")
    linhas = [
        "1. Na aba ITENS, cada linha corresponde ao mesmo número da prova oficial usada como espelho.",
        "2. Simulado 1 usa o processo 2025; Simulado 2 usa o processo 2024.",
        "3. Digite o Nº do criador. O nome aparecerá automaticamente.",
        "4. Quando a questão estiver pronta, marque X em Feito (X). Isso libera R$ 30 no resumo da pessoa.",
        "5. Obra e imagem não alteram o valor: todo item pronto vale R$ 30.",
        "6. Cadastre ou altere números, nomes e dados de pagamento na aba PESSOAS.",
    ]
    for indice, texto in enumerate(linhas, start=3):
        ws.cell(indice, 1, texto)
        ws.merge_cells(start_row=indice, start_column=1, end_row=indice, end_column=6)
        ws.cell(indice, 1).alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[indice].height = 30
    ws.column_dimensions["A"].width = 100
    ws.sheet_view.showGridLines = False


def criar_pessoas(wb):
    ws = wb.create_sheet("PESSOAS")
    cabecalho = [
        "Nº",
        "Nome",
        "Contato",
        "Chave/forma de pagamento",
        "Itens atribuídos",
        "Itens feitos",
        "Valor por item (R$)",
        "Total devido (R$)",
        "Total pago (R$)",
        "Saldo a pagar (R$)",
    ]
    ws.append(cabecalho)
    pessoas = dict(PESSOAS)
    for linha, numero in enumerate(range(1, 31), start=2):
        ws.cell(linha, 1, numero)
        ws.cell(linha, 2, pessoas.get(numero, ""))
        ws.cell(linha, 5, f'=IF(B{linha}="","",COUNTIF(ITENS!$M$2:$M$181,A{linha}))')
        ws.cell(linha, 6, f'=IF(B{linha}="","",COUNTIFS(ITENS!$M$2:$M$181,A{linha},ITENS!$O$2:$O$181,"X"))')
        ws.cell(linha, 7, f'=IF(B{linha}="","",{VALOR_ITEM})')
        ws.cell(linha, 8, f'=IF(B{linha}="","",F{linha}*G{linha})')
        ws.cell(linha, 9, f'=IF(B{linha}="","",COUNTIFS(ITENS!$M$2:$M$181,A{linha},ITENS!$O$2:$O$181,"X",ITENS!$T$2:$T$181,"X")*{VALOR_ITEM})')
        ws.cell(linha, 10, f'=IF(B{linha}="","",H{linha}-I{linha})')

    tabela = Table(displayName="TabelaPessoas", ref="A1:J31")
    tabela.tableStyleInfo = TableStyleInfo(name="TableStyleMedium4", showRowStripes=True)
    ws.add_table(tabela)
    ws.freeze_panes = "A2"
    estilizar_cabecalho(ws)
    larguras = [8, 24, 25, 30, 18, 16, 21, 21, 20, 21]
    for indice, largura in enumerate(larguras, start=1):
        ws.column_dimensions[chr(64 + indice)].width = largura
    for linha in range(2, 32):
        for coluna in range(7, 11):
            ws.cell(linha, coluna).number_format = 'R$ #,##0.00'


def criar_itens(wb):
    ws = wb.create_sheet("ITENS", 1)
    ws.append(COLUNAS_ITENS)
    metadados_2025 = carregar_metadados_2025()
    linha = 2

    for indice_simulado, (nome, espelho, pasta, ano) in enumerate(SIMULADOS, start=1):
        for numero in range(1, 91):
            dia = 1 if numero <= 45 else 2
            dados = metadados_2025.get(numero, {}) if ano == 2025 else {}
            valores = [
                f"SSA1-SIM{indice_simulado:02d}-Q{numero:03d}",
                nome,
                espelho,
                dia,
                numero,
                dados.get("print", ""),
                dados.get("materia", ""),
                "",
                "",
                "",
                "",
                "",
                "",
                f'=IFERROR(VLOOKUP(M{linha},PESSOAS!$A$2:$B$31,2,FALSE),"")',
                "",
                f"simulados/{pasta}/questoes/Q{numero:03d}/",
                "",
                "",
                f'=IF(O{linha}="X",{VALOR_ITEM},0)',
                "",
                "",
            ]
            ws.append(valores)
            linha += 1

    fim = ws.max_row
    tabela = Table(displayName="TabelaItens", ref=f"A1:U{fim}")
    tabela.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tabela)
    ws.freeze_panes = "F2"
    ws.auto_filter.ref = tabela.ref
    estilizar_cabecalho(ws)

    larguras = [21, 14, 27, 14, 15, 45, 20, 28, 17, 13, 25, 14, 14, 23, 13, 42, 15, 12, 20, 12, 35]
    for indice, largura in enumerate(larguras, start=1):
        letra = ws.cell(1, indice).column_letter
        ws.column_dimensions[letra].width = largura
    for cells in ws.iter_rows(min_row=2, max_row=fim):
        for celula in cells:
            celula.alignment = Alignment(wrap_text=True, vertical="top")
        cells[18].number_format = 'R$ #,##0.00'

    lista_x = DataValidation(type="list", formula1='"X"', allow_blank=True)
    lista_sim_nao = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True)
    nivel = DataValidation(type="whole", operator="between", formula1="0", formula2="10", allow_blank=True)
    numero_criador = DataValidation(type="whole", operator="between", formula1="1", formula2="99", allow_blank=True)
    for validacao in (lista_x, lista_sim_nao, nivel, numero_criador):
        ws.add_data_validation(validacao)
    for intervalo in (f"O2:O{fim}", f"Q2:Q{fim}", f"T2:T{fim}"):
        lista_x.add(intervalo)
    for intervalo in (f"J2:J{fim}", f"L2:L{fim}"):
        lista_sim_nao.add(intervalo)
    nivel.add(f"I2:I{fim}")
    numero_criador.add(f"M2:M{fim}")

    verde = PatternFill("solid", fgColor="D9EAD3")
    amarelo = PatternFill("solid", fgColor="FFF2CC")
    ws.conditional_formatting.add(f"A2:U{fim}", FormulaRule(formula=['$O2="X"'], fill=verde))
    ws.conditional_formatting.add(f"M2:N{fim}", FormulaRule(formula=['AND($M2="",$O2<>"X")'], fill=amarelo))


def main():
    wb = Workbook()
    criar_instrucoes(wb)
    criar_itens(wb)
    criar_pessoas(wb)
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUTPUT)

    teste = load_workbook(OUTPUT, data_only=False)
    assert teste.sheetnames == ["COMO USAR", "ITENS", "PESSOAS"]
    assert teste["ITENS"].max_row == 181
    assert teste["ITENS"]["C2"].value == "SSA 1 — Processo 2025"
    assert teste["ITENS"]["C92"].value == "SSA 1 — Processo 2024"
    assert teste["ITENS"]["S2"].value == '=IF(O2="X",30,0)'
    print(f"Criado e validado: {OUTPUT}")
    print("180 itens | valor fixo: R$ 30 | conclusão marcada com X")


if __name__ == "__main__":
    main()
