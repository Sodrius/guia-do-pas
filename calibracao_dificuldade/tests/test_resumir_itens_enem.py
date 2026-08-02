import csv
import sys
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.resumir_itens_enem import carregar, resumir  # noqa: E402


class ResumoTest(unittest.TestCase):
    def _itens(self, pasta, linhas):
        caminho = pasta / "itens.csv"
        with caminho.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(
                ["edicao", "area", "item_id", "taxa_acerto", "taxa_omissao", "n_respostas", "tri_b", "aplicacao"]
            )
            escritor.writerows(linhas)
        return caminho

    def test_coerencia_alta_quando_acerto_cai_com_o_b(self):
        with tempfile.TemporaryDirectory() as temporario:
            linhas = [
                ["2024", "matematica", f"I{i}", round(0.9 - 0.08 * i, 4), 0.05, 5000, round(-2 + 0.4 * i, 4), "regular"]
                for i in range(10)
            ]
            resumo = resumir(carregar(self._itens(Path(temporario), linhas), 1000, False))
            coerencia = resumo["coerencia_com_tri_oficial"]
            self.assertEqual(coerencia["spearman_taxa_acerto_x_tri_b"], -1.0)
            self.assertTrue(coerencia["coerente"])

    def test_desalinhamento_derruba_a_coerencia(self):
        with tempfile.TemporaryDirectory() as temporario:
            # Taxa de acerto embaralhada em relação ao b: é o sintoma de mapa errado.
            acertos = [0.5, 0.9, 0.2, 0.7, 0.4, 0.8, 0.3, 0.6, 0.85, 0.45]
            linhas = [
                ["2024", "matematica", f"I{i}", acertos[i], 0.05, 5000, round(-2 + 0.4 * i, 4), "regular"]
                for i in range(10)
            ]
            resumo = resumir(carregar(self._itens(Path(temporario), linhas), 1000, False))
            self.assertFalse(resumo["coerencia_com_tri_oficial"]["coerente"])

    def test_baseline_da_media_e_calculado_por_area(self):
        with tempfile.TemporaryDirectory() as temporario:
            linhas = [
                ["2024", "matematica", "I1", 0.2, 0.05, 5000, "", "regular"],
                ["2024", "matematica", "I2", 0.8, 0.05, 5000, "", "regular"],
                ["2024", "humanas", "I3", 0.5, 0.05, 5000, "", "regular"],
                ["2024", "humanas", "I4", 0.5, 0.05, 5000, "", "regular"],
            ]
            resumo = resumir(carregar(self._itens(Path(temporario), linhas), 1000, False))
            self.assertEqual(resumo["por_area"]["matematica"]["mae_de_prever_a_media"], 0.3)
            self.assertEqual(resumo["por_area"]["humanas"]["mae_de_prever_a_media"], 0.0)

    def test_item_anulado_e_item_raro_ficam_de_fora(self):
        with tempfile.TemporaryDirectory() as temporario:
            linhas = [
                ["2024", "matematica", "I1", 0.2, 0.05, 5000, "", "regular"],
                ["2024", "matematica", "I2", 0.8, 0.05, 5000, "", "anulado"],
                ["2024", "matematica", "I3", 0.5, 0.05, 10, "", "regular"],
            ]
            itens = carregar(self._itens(Path(temporario), linhas), 1000, False)
            self.assertEqual([item["item_id"] for item in itens], ["I1"])


if __name__ == "__main__":
    unittest.main()
