import csv
import sys
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.processar_enem_normalizado import processar  # noqa: E402


class ProcessamentoEnemTest(unittest.TestCase):
    def _csv(self, caminho, cabecalho, linhas):
        with caminho.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(cabecalho)
            escritor.writerows(linhas)

    def test_mapeia_caderno_posicao_resposta_gabarito_em_todas_as_areas(self):
        with tempfile.TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            mapa = pasta / "mapa.csv"
            respostas = pasta / "respostas.csv"
            amostras = pasta / "amostras.csv"
            metadados = pasta / "metadados.csv"
            areas = ("linguagens", "humanas", "natureza", "matematica")
            linhas_mapa = [
                ["2025", area, f"C{indice}", 1, f"I{indice}", "A"]
                for indice, area in enumerate(areas, start=1)
            ]
            self._csv(mapa, ["edicao", "area", "caderno", "posicao", "item_id", "gabarito"], linhas_mapa)
            self._csv(amostras, ["edicao", "area", "caderno", "posicao", "item_id", "gabarito"], linhas_mapa)
            self._csv(
                respostas,
                ["participante_id", "edicao", "area", "caderno", "respostas", "status"],
                [
                    [f"P{indice}", "2025", area, f"C{indice}", "A", "presente"]
                    for indice, area in enumerate(areas, start=1)
                ],
            )
            self._csv(
                metadados,
                ["edicao", "item_id", "comparavel_ssa1", "rubric_score"],
                [["2025", f"I{indice}", "sim", indice] for indice in range(1, 5)],
            )
            itens, auditoria = processar(
                respostas,
                mapa,
                metadados,
                amostras,
                "fonte oficial",
                "2026-07-23",
            )
            self.assertEqual(len(itens), 4)
            self.assertEqual(auditoria["amostras_mapeamento_verificadas"], 4)
            self.assertEqual(set(auditoria["areas"]), set(areas))
            self.assertTrue(all(item["taxa_acerto"] == 1.0 for item in itens))
            self.assertTrue(all(item["confiabilidade"] == "mapeamento_verificado" for item in itens))


if __name__ == "__main__":
    unittest.main()
