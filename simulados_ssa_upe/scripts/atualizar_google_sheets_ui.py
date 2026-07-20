"""[OBSOLETO] Migração da planilha por colagem via interface web (Selenium).

Este script foi usado quando o controle tinha uma única aba `ITENS` e a migração
era feita por colagem de TSV. O fluxo atual é outro e mais confiável:

    1. Arquivo > Importar > Substituir planilha com controle_operacional_ssa1.xlsx
    2. Extensões > Apps Script > executar configurarControleSSA (configurar_checkboxes.gs)

Ver templates/google_sheets/COMO_IMPORTAR.md. Mantido apenas como referência
histórica; não reflete a estrutura de duas abas (SIMULADO 1 / SIMULADO 2).

O script baixa o estado corrente, preserva os campos manuais, cola o esquema
gerado localmente, cria checkboxes/lista de bônus e reexporta para validação.
Requer Windows, Chrome, selenium e openpyxl.
"""

import argparse
import os
import tempfile
import time
import urllib.request
from pathlib import Path

from openpyxl import load_workbook
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


ROOT = Path(__file__).resolve().parents[1]
ARQUIVO_MODELO = ROOT / "templates" / "controle_operacional_ssa1.xlsx"
PASTA_BACKUP = ROOT / "backups" / "google_sheets"
BACKUP_LEGADO = PASTA_BACKUP / "controle_mestre_antes_migracao_2026-07-20.xlsx"
ID_PADRAO = "1IeLJDazRVPkYHb1XANgMJugD58VOIpVlYzTgUqqRu1I"
GID_ITENS = "1200136001"
GID_PESSOAS = "311229031"


def baixar_xlsx(sheet_id, destino):
    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx&t={time.time_ns()}"
    urllib.request.urlretrieve(url, destino)


def texto_tsv(ws, linha_final, coluna_final):
    linhas = []
    for linha in range(1, linha_final + 1):
        valores = []
        for coluna in range(1, coluna_final + 1):
            valor = ws.cell(linha, coluna).value
            if valor is None:
                texto = ""
            elif valor is True:
                texto = "TRUE"
            elif valor is False:
                texto = "FALSE"
            else:
                texto = str(valor)
                if texto.startswith("="):
                    # A planilha usa localidade pt-BR e, portanto, ponto e
                    # vírgula como separador de argumentos.
                    texto = texto.replace(",", ";")
            valores.append(texto.replace("\t", " ").replace("\r", " ").replace("\n", " "))
        linhas.append("\t".join(valores))
    return "\r\n".join(linhas)


def preparar_dados(atual, modelo):
    wb_atual = load_workbook(atual, data_only=False)
    wb_legado = load_workbook(BACKUP_LEGADO, data_only=False) if BACKUP_LEGADO.exists() else None
    # Se uma tentativa anterior foi interrompida depois da limpeza, recupere os
    # campos humanos do backup legado, nunca da aba temporariamente vazia.
    if not wb_atual["ITENS"]["A2"].value and wb_legado:
        wb_atual = wb_legado
    wb_novo = load_workbook(modelo, data_only=False)
    itens_atual = wb_atual["ITENS"]
    itens_novo = wb_novo["ITENS"]

    # Campos manuais. A primeira migração parte do esquema legado; execuções
    # posteriores partem do esquema novo. Se uma tentativa interrompida tiver
    # colocado fórmula em campo manual, volte ao backup legado.
    cabecalhos_atuais = [itens_atual.cell(1, c).value for c in range(1, 21)]
    esquema_novo = len(cabecalhos_atuais) >= 12 and cabecalhos_atuais[11] == "Nº do criador"
    campo_criador_corrompido = any(
        isinstance(itens_atual.cell(linha, 12).value, str)
        and itens_atual.cell(linha, 12).value.startswith("=")
        for linha in range(2, min(itens_atual.max_row, 181) + 1)
    )
    if esquema_novo and not campo_criador_corrompido:
        mapa = {c: c for c in (7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 19)}
    else:
        if wb_legado:
            itens_atual = wb_legado["ITENS"]
        mapa = {7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 13: 12, 15: 14,
                20: 15, 16: 16, 12: 17, 19: 19}
    for linha in range(2, 182):
        for origem, destino in mapa.items():
            itens_novo.cell(linha, destino).value = itens_atual.cell(linha, origem).value

    pessoas_atual = wb_atual["PESSOAS"]
    if not pessoas_atual["B2"].value and wb_legado:
        pessoas_atual = wb_legado["PESSOAS"]
    pessoas_novo = wb_novo["PESSOAS"]
    for linha in range(2, 32):
        for coluna in range(1, 5):
            pessoas_novo.cell(linha, coluna).value = pessoas_atual.cell(linha, coluna).value

    return texto_tsv(itens_novo, 181, 19), texto_tsv(pessoas_novo, 31, 17)


def selecionar(driver, intervalo):
    caixa = WebDriverWait(driver, 30).until(lambda d: d.find_element(By.ID, "t-name-box"))
    caixa.click()
    caixa.send_keys(Keys.CONTROL, "a")
    caixa.send_keys(intervalo)
    caixa.send_keys(Keys.ENTER)
    time.sleep(0.5)


def limpar_e_colar(driver, intervalo_limpeza, intervalo_inicial, tsv):
    selecionar(driver, intervalo_limpeza)
    ActionChains(driver).send_keys(Keys.DELETE).perform()
    selecionar(driver, intervalo_inicial)
    # Um ClipboardEvent com TSV aciona o mesmo importador matricial usado pelo
    # Ctrl+V. Isso evita a inconsistência do clipboard entre Chrome headless e
    # o processo Python no Windows.
    driver.execute_script(
        """
        const dados = new DataTransfer();
        dados.setData('text/plain', arguments[0]);
        document.activeElement.dispatchEvent(new ClipboardEvent('paste', {
          clipboardData: dados, bubbles: true, cancelable: true
        }));
        """,
        tsv,
    )
    time.sleep(4)


def clicar_menu(driver, menu_id, rotulo):
    driver.find_element(By.ID, menu_id).click()
    alvo = WebDriverWait(driver, 15).until(
        lambda d: next(
            (e for e in d.find_elements(By.CSS_SELECTOR, "[role=menuitem]")
             if e.is_displayed() and e.text.strip() == rotulo),
            None,
        )
    )
    alvo.click()
    time.sleep(1)


def inserir_checkbox(driver, intervalo):
    selecionar(driver, intervalo)
    clicar_menu(driver, "docs-insert-menu", "Caixa de seleção")


def configurar_percentuais(driver):
    selecionar(driver, "M2:M31")
    clicar_menu(driver, "docs-insert-menu", "Lista suspensa")
    espera = WebDriverWait(driver, 20)
    espera.until(lambda d: len([
        e for e in d.find_elements(By.CSS_SELECTOR, 'input[aria-label="Valor"]') if e.is_displayed()
    ]) >= 1)
    while True:
        entradas = [e for e in driver.find_elements(By.CSS_SELECTOR, 'input[aria-label="Valor"]')
                    if e.is_displayed()]
        if len(entradas) >= 3:
            break
        botao = next(e for e in driver.find_elements(By.XPATH, "//*[normalize-space(text())='Adicionar outro item']")
                     if e.is_displayed())
        botao.click()
        time.sleep(0.5)
    for entrada, valor in zip(entradas[:3], ("0%", "12%", "25%")):
        entrada.click()
        entrada.send_keys(Keys.CONTROL, "a")
        entrada.send_keys(valor)
    concluido = next(e for e in driver.find_elements(By.XPATH, "//*[normalize-space(text())='Concluído']")
                     if e.is_displayed())
    concluido.click()
    time.sleep(3)


def validar_exportacao(arquivo):
    wb = load_workbook(arquivo, data_only=False)
    itens = wb["ITENS"]
    pessoas = wb["PESSOAS"]
    assert itens["A2"].value == "SIM1-Q01"
    assert itens["A92"].value == "SIM2-Q01"
    assert str(itens["B2"].value).endswith("Processo 2025")
    assert str(itens["B92"].value).endswith("Processo 2026")
    assert all((itens.cell(r, 5).value or "").endswith("_ssa1_2025.png") for r in range(2, 92))
    assert all((itens.cell(r, 5).value or "").endswith("_ssa1_2026.png") for r in range(92, 182))
    assert "SIM1-*" in pessoas["E2"].value and "SIM2-*" in pessoas["H2"].value
    assert pessoas["N2"].value and pessoas["O2"].value and pessoas["Q2"].value
    assert [pessoas.cell(2, c).value for c in (7, 10, 12)] == [False, False, False]
    assert len(pessoas.data_validations.dataValidation) >= 1
    return wb


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sheet-id", default=ID_PADRAO)
    parser.add_argument("--modelo", type=Path, default=ARQUIVO_MODELO)
    parser.add_argument("--visivel", action="store_true", help="Abre o Chrome visível.")
    args = parser.parse_args()

    PASTA_BACKUP.mkdir(parents=True, exist_ok=True)
    carimbo = time.strftime("%Y-%m-%d_%H%M%S")
    backup = PASTA_BACKUP / f"controle_mestre_pre_ui_{carimbo}.xlsx"
    baixar_xlsx(args.sheet_id, backup)
    tsv_itens, tsv_pessoas = preparar_dados(backup, args.modelo)

    opcoes = webdriver.ChromeOptions()
    if not args.visivel:
        opcoes.add_argument("--headless=new")
    opcoes.add_argument("--window-size=1920,1080")
    opcoes.add_argument("--lang=pt-BR")
    opcoes.add_argument("--disable-gpu")
    opcoes.add_argument("--no-sandbox")
    perfil = Path(tempfile.mkdtemp(prefix="ssa_google_sheets_"))
    opcoes.add_argument(f"--user-data-dir={perfil}")
    driver = webdriver.Chrome(options=opcoes)
    try:
        base = f"https://docs.google.com/spreadsheets/d/{args.sheet_id}/edit"
        driver.get(f"{base}?gid={GID_ITENS}#gid={GID_ITENS}")
        WebDriverWait(driver, 30).until(lambda d: d.title.endswith("Google Planilhas"))
        time.sleep(5)
        limpar_e_colar(driver, "A1:Y1000", "A1", tsv_itens)
        inserir_checkbox(driver, "N2:N181")
        inserir_checkbox(driver, "P2:P181")

        driver.get(f"{base}?gid={GID_PESSOAS}#gid={GID_PESSOAS}")
        time.sleep(6)
        limpar_e_colar(driver, "A1:Q1000", "A1", tsv_pessoas)
        for intervalo in ("G2:G31", "J2:J31", "L2:L31"):
            inserir_checkbox(driver, intervalo)
        configurar_percentuais(driver)
        time.sleep(8)
    finally:
        driver.quit()

    exportado = PASTA_BACKUP / f"controle_mestre_pos_ui_{carimbo}.xlsx"
    baixar_xlsx(args.sheet_id, exportado)
    validar_exportacao(exportado)
    print(f"Backup anterior: {backup}")
    print(f"Exportação validada: {exportado}")


if __name__ == "__main__":
    main()
