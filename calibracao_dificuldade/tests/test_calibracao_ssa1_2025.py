import csv
import json
import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.construir_calibracao_ssa1_2025 import (  # noqa: E402
    GABARITO_D2,
    J,
    RELATORIOS,
)


class CalibracaoSSA12025Test(unittest.TestCase):
    def carregar(self, nome):
        return json.loads((RELATORIOS / nome).read_text(encoding="utf-8"))

    def test_reconcilia_variantes_e_rotas(self):
        self.assertEqual(len(J), 94)
        ingles = self.carregar("resultado_dia1_ingles.json")
        espanhol = self.carregar("resultado_dia1_espanhol.json")
        dia2 = self.carregar("resultado_dia2.json")
        self.assertEqual(len(ingles["itens"]), 45)
        self.assertEqual(len(espanhol["itens"]), 45)
        self.assertEqual(len(dia2["itens"]), 45)
        self.assertEqual(
            [item["questao"] for item in dia2["itens"]],
            list(range(1, 46)),
        )

    def test_anulacoes_e_invalidade_editorial(self):
        self.assertEqual(
            {questao for questao, resposta in GABARITO_D2.items() if resposta == "NULA"},
            {3, 14, 18, 19},
        )
        dia2 = self.carregar("resultado_dia2.json")
        invalidos = {
            item["questao"]
            for item in dia2["itens"]
            if item["validade"] == "nao_classificavel"
        }
        self.assertEqual(invalidos, {3, 14, 18, 19, 26})
        dia1 = self.carregar("resultado_dia1_ingles.json")
        self.assertEqual(
            [item["questao"] for item in dia1["itens"] if item["validade"] == "nao_classificavel"],
            [43],
        )

    def test_rotulo_proxy_intervalos_e_comparadores(self):
        for nome in (
            "resultado_dia1_ingles.json",
            "resultado_dia1_espanhol.json",
            "resultado_dia2.json",
        ):
            resultado = self.carregar(nome)
            self.assertEqual(resultado["selo"], "proxy SSA")
            self.assertEqual(resultado["rotulo_acerto"], "estimativa provisória")
            for item in resultado["itens"]:
                if item["validade"] == "valido":
                    self.assertEqual(item["confianca"], "baixa")
                    self.assertEqual(len(item["comparadores"]), 3)
                    self.assertLessEqual(item["intervalo_acerto"][0], item["acerto_previsto"])
                    self.assertGreaterEqual(item["intervalo_acerto"][1], item["acerto_previsto"])
                else:
                    self.assertIsNone(item["acerto_previsto"])

    def test_csv_contem_94_variantes_sem_duplicatas(self):
        with (RELATORIOS / "itens.csv").open(encoding="utf-8-sig", newline="") as arquivo:
            linhas = list(csv.DictReader(arquivo))
        self.assertEqual(len(linhas), 94)
        self.assertEqual(len({linha["item_id"] for linha in linhas}), 94)


if __name__ == "__main__":
    unittest.main()
