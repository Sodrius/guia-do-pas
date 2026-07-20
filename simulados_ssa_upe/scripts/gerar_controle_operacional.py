from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "templates" / "controle_operacional_ssa1.xlsx"

SIMULADOS = ("simulado_01_ssa1", "simulado_02_ssa1")
ESPELHOS = {
    "simulado_01_ssa1": "SSA 1 — Processo 2025 (aplicação 2024)",
    "simulado_02_ssa1": "SSA 1 — Processo 2024 (aplicação 2023)",
}
ELABORADORES_INICIAIS = (
    "Arthur Cortizo",
    "Daniel Amorim",
    "Davi",
    "João Lucas",
    "Júlia",
    "Lucca",
    "Manu Coura",
)

HEADERS = [
    "ID",
    "Simulado",
    "Fase",
    "Dia",
    "Questão",
    "Bloco",
    "Área",
    "Matéria principal",
    "Matéria secundária",
    "Conteúdo",
    "Subconteúdo",
    "Habilidade",
    "Nível do item (0 a 10)",
    "Edição do espelho",
    "Dia do espelho",
    "Nº do espelho",
    "Arquivo/print do espelho",
    "Justificativa do espelho",
    "Tem obra?",
    "Obra",
    "Tipo de obra",
    "Como a obra entra no item",
    "Imagem necessária?",
    "Tipo de imagem",
    "Imagem autoral?",
    "Responsável pela imagem",
    "Status da imagem",
    "Criador do item",
    "Data de atribuição",
    "Prazo",
    "Status de produção",
    "Item feito?",
    "Data de recebimento",
    "Versão vigente",
    "Arquivo da questão",
    "Gabarito",
    "Resolução recebida?",
    "Fontes recebidas?",
    "Revisor",
    "Status da revisão",
    "Gravidade da pendência",
    "Pendências/ajustes",
    "Originalidade conferida?",
    "Valor do item (R$)",
    "Adicional de imagem (R$)",
    "Ajuste (R$)",
    "Total previsto (R$)",
    "Total liberado (R$)",
    "Status do pagamento",
    "Data do pagamento",
    "Pasta sistemática",
    "Observações",
]

LISTAS = {
    "simulados": list(SIMULADOS),
    "fases": ["SSA1", "SSA2", "SSA3"],
    "dias": [1, 2],
    "areas": [
        "Linguagens e suas Tecnologias",
        "Matemática e suas Tecnologias",
        "Ciências da Natureza e suas Tecnologias",
        "Ciências Humanas e Sociais Aplicadas",
    ],
    "materias": [
        "Arte", "Biologia", "Educação Física", "Espanhol", "Filosofia",
        "Física", "Geografia", "História", "Inglês", "Literatura",
        "Matemática", "Português", "Química", "Interdisciplinar",
    ],
    "niveis": list(range(0, 11)),
    "sim_nao": ["Sim", "Não", "A definir"],
    "tipos_obra": [
        "Artes cênicas", "Artes visuais", "Livro/ensaio", "Literatura",
        "Música", "Relatório/documento", "Outra", "Não se aplica",
    ],
    "status_imagem": [
        "Não se aplica", "Pendente", "Em produção", "Recebida",
        "Em revisão", "Aprovada", "Substituir",
    ],
    "status_producao": [
        "Planejada", "Não atribuída", "Atribuída", "Em elaboração",
        "Recebida", "Em revisão", "Devolvida para correção", "Corrigida",
        "Aprovada", "Diagramada", "Conferida", "Finalizada",
        "Substituída", "Cancelada",
    ],
    "status_revisao": [
        "Não iniciada", "Em revisão", "Correção solicitada", "Aprovada",
        "Substituir", "Cancelada",
    ],
    "gravidades": ["Sem pendência", "Baixa", "Média", "Alta", "Bloqueadora"],
    "status_pagamento": [
        "Não liberado", "Liberado", "Agendado", "Pago", "Contestado",
        "Não se aplica",
    ],
    "gabaritos": ["A", "B", "C", "D", "E", "Anulada", "A definir"],
    "elaboradores": list(ELABORADORES_INICIAIS),
}


def add_title(ws, title, subtitle=None):
    ws["A1"] = title
    ws["A1"].font = Font(size=16, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor="17365D")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=8)
    if subtitle:
        ws["A2"] = subtitle
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=8)
        ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")


def create_readme(wb):
    ws = wb.active
    ws.title = "LEIA-ME"
    add_title(
        ws,
        "Controle operacional de simulados SSA/UPE",
        "Arquivo permanente do Guia do PAS. Os 180 itens iniciais correspondem a dois simulados SSA 1 de 90 questões.",
    )
    instructions = [
        ("1. ITENS", "Uma linha por questão. As colunas Criador do item, Nível do item (0 a 10), Tem obra? e Item feito? permitem controlar rapidamente a produção."),
        ("2. ESPELHO", "Simulado 1 usa o SSA 1 do processo 2025; Simulado 2 usa o SSA 1 do processo 2024. Obra e imagem são campos separados."),
        ("3. ELABORADORES", "Cadastre contato, dados de pagamento e valores-padrão. A lista alimenta os menus da aba ITENS."),
        ("4. PAGAMENTOS", "Resume quantidade atribuída, recebida e aprovada, total previsto, liberado e pago por pessoa."),
        ("5. ARQUIVOS", "Cada item tem pasta própria: simulados/<simulado>/questoes/Qxxx/. Não use nomes como final2.docx."),
        ("6. PAGAR", "O total só entra em 'Total liberado' quando a revisão estiver Aprovada. Marque o pagamento depois da transferência."),
        ("7. CLASSIFICAÇÃO", "Campos derivados automaticamente do corpus devem permanecer marcados como pendentes de revisão humana."),
    ]
    ws.append([])
    for row, (label, text) in enumerate(instructions, start=4):
        ws.cell(row, 1, label).font = Font(bold=True, color="17365D")
        ws.cell(row, 2, text)
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=8)
        ws.cell(row, 2).alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[row].height = 34
    ws.column_dimensions["A"].width = 20
    for col in "BCDEFGH":
        ws.column_dimensions[col].width = 18
    ws.sheet_view.showGridLines = False


def create_lists(wb):
    ws = wb.create_sheet("LISTAS")
    for col_idx, (name, values) in enumerate(LISTAS.items(), start=1):
        ws.cell(1, col_idx, name)
        ws.cell(1, col_idx).font = Font(bold=True)
        for row_idx, value in enumerate(values, start=2):
            ws.cell(row_idx, col_idx, value)
    ws.sheet_state = "hidden"


def list_formula(name):
    keys = list(LISTAS)
    col = keys.index(name) + 1
    letter = ws_col_letter(col)
    return f"'LISTAS'!${letter}$2:${letter}${len(LISTAS[name]) + 40}"


def ws_col_letter(col):
    result = ""
    while col:
        col, remainder = divmod(col - 1, 26)
        result = chr(65 + remainder) + result
    return result


def add_validation(ws, header_map, header, list_name, start=2, end=1000):
    dv = DataValidation(type="list", formula1=list_formula(list_name), allow_blank=True)
    dv.error = "Escolha um valor da lista."
    dv.errorTitle = "Valor inválido"
    ws.add_data_validation(dv)
    col = ws_col_letter(header_map[header])
    dv.add(f"{col}{start}:{col}{end}")


def create_items(wb):
    ws = wb.create_sheet("ITENS")
    ws.append(HEADERS)
    header_map = {header: idx for idx, header in enumerate(HEADERS, start=1)}

    row = 2
    for sim_index, simulado in enumerate(SIMULADOS, start=1):
        for number in range(1, 91):
            day = 1 if number <= 45 else 2
            item_id = f"SSA1-SIM{sim_index:02d}-Q{number:03d}"
            folder = f"simulados/{simulado}/questoes/Q{number:03d}/"
            values = {header: "" for header in HEADERS}
            values.update({
                "ID": item_id,
                "Simulado": simulado,
                "Fase": "SSA1",
                "Dia": day,
                "Questão": number,
                "Nível do item (0 a 10)": "",
                "Edição do espelho": ESPELHOS[simulado],
                "Dia do espelho": day,
                "Nº do espelho": number,
                "Tem obra?": "A definir",
                "Imagem necessária?": "A definir",
                "Imagem autoral?": "A definir",
                "Status da imagem": "Não se aplica",
                "Status de produção": "Planejada",
                "Item feito?": "Não",
                "Versão vigente": "01",
                "Resolução recebida?": "Não",
                "Fontes recebidas?": "Não",
                "Status da revisão": "Não iniciada",
                "Gravidade da pendência": "Sem pendência",
                "Originalidade conferida?": "Não",
                "Status do pagamento": "Não liberado",
                "Pasta sistemática": folder,
            })
            for col_idx, header in enumerate(HEADERS, start=1):
                ws.cell(row, col_idx, values[header])
            ws.cell(row, header_map["Total previsto (R$)"], f'=SUM(AR{row}:AT{row})')
            ws.cell(row, header_map["Total liberado (R$)"], f'=IF(AN{row}="Aprovada",AU{row},0)')
            row += 1

    end_row = row - 1
    table = Table(displayName="TabelaItens", ref=f"A1:{ws_col_letter(len(HEADERS))}{end_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showFirstColumn=False, showLastColumn=False)
    ws.add_table(table)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = table.ref
    ws.row_dimensions[1].height = 42

    widths = {
        "A": 21, "B": 19, "C": 9, "D": 7, "E": 9, "F": 14, "G": 28,
        "H": 20, "I": 20, "J": 24, "K": 22, "L": 30, "M": 13,
        "N": 28, "O": 13, "P": 14, "Q": 38, "R": 34, "S": 16, "T": 25,
        "U": 18, "V": 32, "W": 18, "X": 22, "Y": 16, "Z": 22, "AA": 18,
        "AB": 22, "AC": 15, "AD": 15, "AE": 24, "AF": 12, "AG": 18,
        "AH": 14, "AI": 42, "AJ": 10, "AK": 18, "AL": 16, "AM": 20,
        "AN": 22, "AO": 20, "AP": 36, "AQ": 22, "AR": 18, "AS": 21,
        "AT": 15, "AU": 20, "AV": 20, "AW": 20, "AX": 18, "AY": 42, "AZ": 34,
    }
    for col, width in widths.items():
        ws.column_dimensions[col].width = width
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="17365D")
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for cells in ws.iter_rows(min_row=2, max_row=end_row):
        for cell in cells:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    validation_map = {
        "Simulado": "simulados", "Fase": "fases", "Dia": "dias", "Área": "areas",
        "Matéria principal": "materias", "Matéria secundária": "materias",
        "Nível do item (0 a 10)": "niveis", "Dia do espelho": "dias",
        "Tem obra?": "sim_nao", "Tipo de obra": "tipos_obra",
        "Imagem necessária?": "sim_nao", "Imagem autoral?": "sim_nao",
        "Status da imagem": "status_imagem", "Criador do item": "elaboradores",
        "Status de produção": "status_producao", "Item feito?": "sim_nao",
        "Gabarito": "gabaritos", "Resolução recebida?": "sim_nao",
        "Fontes recebidas?": "sim_nao", "Status da revisão": "status_revisao",
        "Gravidade da pendência": "gravidades", "Originalidade conferida?": "sim_nao",
        "Status do pagamento": "status_pagamento",
    }
    for header, list_name in validation_map.items():
        add_validation(ws, header_map, header, list_name, end=end_row)

    red = PatternFill("solid", fgColor="F4CCCC")
    yellow = PatternFill("solid", fgColor="FFF2CC")
    green = PatternFill("solid", fgColor="D9EAD3")
    ws.conditional_formatting.add(f"A2:AZ{end_row}", FormulaRule(formula=['$AE2="Não atribuída"'], fill=yellow))
    ws.conditional_formatting.add(f"A2:AZ{end_row}", FormulaRule(formula=['$AN2="Correção solicitada"'], fill=red))
    ws.conditional_formatting.add(f"A2:AZ{end_row}", FormulaRule(formula=['$AN2="Aprovada"'], fill=green))
    ws.conditional_formatting.add(f"A2:AZ{end_row}", FormulaRule(formula=['AND($AD2<TODAY(),$AE2<>"Aprovada",$AD2<>"")'], fill=red))
    return end_row


def create_people(wb):
    ws = wb.create_sheet("ELABORADORES")
    headers = [
        "Nome", "Contato", "Matérias", "Chave/forma de pagamento",
        "Valor-padrão por item (R$)", "Adicional-padrão imagem (R$)",
        "Disponibilidade", "Item-teste", "Status", "Observações",
    ]
    ws.append(headers)
    for name in ELABORADORES_INICIAIS:
        ws.append([name, "", "", "", "", "", "", "", "Em avaliação", ""])
    table = Table(displayName="TabelaElaboradores", ref=f"A1:J{ws.max_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium4", showRowStripes=True)
    ws.add_table(table)
    ws.freeze_panes = "A2"
    for col, width in zip("ABCDEFGHIJ", [24, 24, 30, 30, 25, 29, 22, 16, 18, 36]):
        ws.column_dimensions[col].width = width


def create_payments(wb, items_end_row):
    ws = wb.create_sheet("PAGAMENTOS")
    headers = [
        "Criador do item", "Itens atribuídos", "Itens feitos", "Itens aprovados",
        "Imagens aprovadas", "Total previsto (R$)", "Total liberado (R$)",
        "Total marcado como pago (R$)", "Saldo liberado a pagar (R$)", "Observações",
    ]
    ws.append(headers)
    for row, name in enumerate(ELABORADORES_INICIAIS, start=2):
        ws.cell(row, 1, name)
        ws.cell(row, 2, f'=COUNTIF(ITENS!$AB$2:$AB${items_end_row},A{row})')
        ws.cell(row, 3, f'=COUNTIFS(ITENS!$AB$2:$AB${items_end_row},A{row},ITENS!$AF$2:$AF${items_end_row},"Sim")')
        ws.cell(row, 4, f'=COUNTIFS(ITENS!$AB$2:$AB${items_end_row},A{row},ITENS!$AN$2:$AN${items_end_row},"Aprovada")')
        ws.cell(row, 5, f'=COUNTIFS(ITENS!$Z$2:$Z${items_end_row},A{row},ITENS!$AA$2:$AA${items_end_row},"Aprovada")')
        ws.cell(row, 6, f'=SUMIF(ITENS!$AB$2:$AB${items_end_row},A{row},ITENS!$AU$2:$AU${items_end_row})')
        ws.cell(row, 7, f'=SUMIF(ITENS!$AB$2:$AB${items_end_row},A{row},ITENS!$AV$2:$AV${items_end_row})')
        ws.cell(row, 8, f'=SUMIFS(ITENS!$AV$2:$AV${items_end_row},ITENS!$AB$2:$AB${items_end_row},A{row},ITENS!$AW$2:$AW${items_end_row},"Pago")')
        ws.cell(row, 9, f'=G{row}-H{row}')
    table = Table(displayName="TabelaPagamentos", ref=f"A1:J{ws.max_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True)
    ws.add_table(table)
    ws.freeze_panes = "A2"
    for col, width in zip("ABCDEFGHIJ", [24, 18, 18, 18, 20, 23, 23, 29, 28, 36]):
        ws.column_dimensions[col].width = width
    for row in range(2, ws.max_row + 1):
        for col in range(6, 10):
            ws.cell(row, col).number_format = 'R$ #,##0.00'


def create_dashboard(wb, items_end_row):
    ws = wb.create_sheet("PAINEL", 1)
    add_title(ws, "Painel rápido", "Os indicadores são calculados a partir da aba ITENS.")
    metrics = [
        ("Total de itens", f"=COUNTA(ITENS!A2:A{items_end_row})"),
        ("Não atribuídos", f'=COUNTIF(ITENS!AE2:AE{items_end_row},"Não atribuída")+COUNTIF(ITENS!AB2:AB{items_end_row},"")'),
        ("Em elaboração", f'=COUNTIF(ITENS!AE2:AE{items_end_row},"Em elaboração")'),
        ("Itens feitos", f'=COUNTIF(ITENS!AF2:AF{items_end_row},"Sim")'),
        ("Aguardando revisão", f'=COUNTIF(ITENS!AN2:AN{items_end_row},"Não iniciada")-COUNTIF(ITENS!AF2:AF{items_end_row},"Não")'),
        ("Correção solicitada", f'=COUNTIF(ITENS!AN2:AN{items_end_row},"Correção solicitada")'),
        ("Aprovados", f'=COUNTIF(ITENS!AN2:AN{items_end_row},"Aprovada")'),
        ("Imagens pendentes", f'=COUNTIFS(ITENS!W2:W{items_end_row},"Sim",ITENS!AA2:AA{items_end_row},"<>Aprovada")'),
        ("Pagamento liberado", f'=SUM(ITENS!AV2:AV{items_end_row})'),
        ("Saldo a pagar", f'=SUM(PAGAMENTOS!I2:I{len(ELABORADORES_INICIAIS)+1})'),
    ]
    for row, (label, formula) in enumerate(metrics, start=4):
        ws.cell(row, 1, label).font = Font(bold=True)
        ws.cell(row, 2, formula)
        ws.cell(row, 1).fill = PatternFill("solid", fgColor="D9EAF7")
        ws.cell(row, 2).fill = PatternFill("solid", fgColor="EAF3F8")
    ws["B12"].number_format = 'R$ #,##0.00'
    ws["B13"].number_format = 'R$ #,##0.00'
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 20
    ws.sheet_view.showGridLines = False


def style_all(wb):
    thin = Side(style="thin", color="D9E1F2")
    for ws in wb.worksheets:
        if ws.title == "LISTAS":
            continue
        for row in ws.iter_rows():
            for cell in row:
                cell.border = Border(bottom=thin)
                cell.alignment = Alignment(vertical="top", wrap_text=True)


def main():
    wb = Workbook()
    create_readme(wb)
    create_lists(wb)
    items_end_row = create_items(wb)
    create_people(wb)
    create_payments(wb, items_end_row)
    create_dashboard(wb, items_end_row)
    style_all(wb)
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUTPUT)

    # Validação estrutural após salvar.
    checked = load_workbook(OUTPUT, data_only=False)
    assert checked["ITENS"].max_row == 181
    assert checked["ITENS"]["A2"].value == "SSA1-SIM01-Q001"
    assert checked["ITENS"]["A181"].value == "SSA1-SIM02-Q090"
    assert checked["PAGAMENTOS"]["F2"].value.startswith("=SUMIF")
    print(f"Criado e validado: {OUTPUT}")
    print("Itens: 180 | Simulados: 2 | Questões por simulado: 90")


if __name__ == "__main__":
    main()
