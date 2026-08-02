import csv
import sys
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.montar_corpus_enem import carregar_metricas, montar  # noqa: E402


def _texto(item_id, **extras):
    base = {
        "item_id": item_id,
        "lingua": None,
        "posicao_na_area": 1,
        "provavel_dependencia_de_imagem": False,
        "n_caracteres_enunciado": 500,
        "enunciado": "enunciado",
        "alternativas": "A x B y C z D w E v",
    }
    base.update(extras)
    return base


class CorpusTest(unittest.TestCase):
    def _metricas(self, pasta, linhas):
        caminho = pasta / "itens.csv"
        with caminho.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(
                [
                    "edicao", "area", "item_id", "gabarito", "taxa_acerto", "taxa_omissao",
                    "n_respostas", "distribuicao_alternativas", "tri_a", "tri_b", "tri_c", "aplicacao",
                ]
            )
            escritor.writerows(linhas)
        return caminho

    def test_junta_texto_com_dificuldade(self):
        with tempfile.TemporaryDirectory() as temporario:
            caminho = self._metricas(
                Path(temporario),
                [["2024", "matematica", "I1", "C", 0.42, 0.03, 5000, '{"C":0.42}', 1.9, 0.8, 0.15, "regular"]],
            )
            corpus, auditoria = montar(carregar_metricas(caminho, 1000, False), [_texto("I1")])
            self.assertEqual(len(corpus), 1)
            self.assertEqual(corpus[0]["taxa_acerto"], 0.42)
            self.assertEqual(corpus[0]["tri_b"], 0.8)
            self.assertEqual(corpus[0]["enunciado"], "enunciado")
            self.assertEqual(auditoria["com_parametro_tri"], 1)

    def test_item_sem_texto_e_relatado_em_vez_de_entrar_vazio(self):
        with tempfile.TemporaryDirectory() as temporario:
            caminho = self._metricas(
                Path(temporario),
                [
                    ["2024", "matematica", "I1", "C", 0.42, 0.03, 5000, "{}", "", "", "", "regular"],
                    ["2024", "matematica", "I2", "D", 0.31, 0.04, 5000, "{}", "", "", "", "regular"],
                ],
            )
            corpus, auditoria = montar(carregar_metricas(caminho, 1000, False), [_texto("I1")])
            self.assertEqual([item["item_id"] for item in corpus], ["I1"])
            self.assertEqual(auditoria["com_metrica_sem_texto"], [{"item_id": "I2", "area": "matematica"}])
            self.assertEqual(auditoria["com_parametro_tri"], 0)

    def test_dependencia_de_imagem_e_contada(self):
        with tempfile.TemporaryDirectory() as temporario:
            caminho = self._metricas(
                Path(temporario),
                [
                    ["2024", "matematica", "I1", "C", 0.42, 0.03, 5000, "{}", "", "", "", "regular"],
                    ["2024", "matematica", "I2", "D", 0.31, 0.04, 5000, "{}", "", "", "", "regular"],
                ],
            )
            corpus, auditoria = montar(
                carregar_metricas(caminho, 1000, False),
                [_texto("I1"), _texto("I2", provavel_dependencia_de_imagem=True)],
            )
            self.assertEqual(len(corpus), 2)
            self.assertEqual(auditoria["provavel_dependencia_de_imagem"], 1)

    def test_item_com_poucas_respostas_fica_fora(self):
        with tempfile.TemporaryDirectory() as temporario:
            caminho = self._metricas(
                Path(temporario),
                [["2024", "matematica", "I1", "C", 0.42, 0.03, 50, "{}", "", "", "", "regular"]],
            )
            self.assertEqual(carregar_metricas(caminho, 1000, False), {})

    def test_texto_repetido_em_cadernos_nao_duplica_o_item(self):
        with tempfile.TemporaryDirectory() as temporario:
            caminho = self._metricas(
                Path(temporario),
                [["2024", "linguagens", "I1", "C", 0.42, 0.03, 5000, "{}", "", "", "", "regular"]],
            )
            corpus, _ = montar(carregar_metricas(caminho, 1000, False), [_texto("I1"), _texto("I1")])
            self.assertEqual(len(corpus), 1)


if __name__ == "__main__":
    unittest.main()
