import csv
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "analysis/ssa1_2022_2026_metricas.csv"
with p.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for row in rows:
    if row["ano_processo"] == "2026" and row["dia"] == "1":
        row["nulas_gabarito_definitivo"] = "2"
        row["mudancas_nao_nulas_confirmadas"] = "questão 16: E para C"
    if row["ano_processo"] == "2026" and row["dia"] == "2":
        row["nulas_gabarito_definitivo"] = "4"
        row["mudancas_nao_nulas_confirmadas"] = "0"
with p.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
