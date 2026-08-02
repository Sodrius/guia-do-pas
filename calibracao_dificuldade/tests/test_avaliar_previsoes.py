import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.avaliar_previsoes import avaliar  # noqa: E402


class AvaliacaoPrevisoesTest(unittest.TestCase):
    def test_promove_somente_com_todos_os_criterios(self):
        previsoes = [
            {
                "aplicacao_id": "A1",
                "item_id": "Q1",
                "area": "matematica",
                "acerto_previsto": 0.52,
                "baseline_area": 0.80,
                "versao_modelo": "v1",
                "congelada_em": "2026-08-01",
            },
            {
                "aplicacao_id": "A1",
                "item_id": "Q2",
                "area": "linguagens",
                "acerto_previsto": 0.68,
                "baseline_area": 0.40,
                "versao_modelo": "v1",
                "congelada_em": "2026-08-01",
            },
        ]
        observado = {
            "n_usuarios_anonimos": 201,
            "itens": [
                {"aplicacao_id": "A1", "item_id": "Q1", "taxa_acerto": 0.50},
                {"aplicacao_id": "A1", "item_id": "Q2", "taxa_acerto": 0.70},
            ],
        }
        resultado = avaliar(previsoes, observado)
        self.assertEqual(resultado["selo_resultante"], "calibrado no Guia do PAS")
        self.assertAlmostEqual(resultado["mae_geral"], 0.02)
        self.assertTrue(resultado["criterios"]["superou_baselines_em_todas_as_areas"])

    def test_mantem_proxy_com_200_respondentes(self):
        previsoes = [
            {
                "aplicacao_id": "A1",
                "item_id": "Q1",
                "area": "matematica",
                "acerto_previsto": 0.50,
                "baseline_area": 0.80,
                "versao_modelo": "v1",
                "congelada_em": "2026-08-01",
            }
        ]
        observado = {
            "n_usuarios_anonimos": 200,
            "itens": [{"aplicacao_id": "A1", "item_id": "Q1", "taxa_acerto": 0.50}],
        }
        self.assertEqual(avaliar(previsoes, observado)["selo_resultante"], "proxy SSA")


if __name__ == "__main__":
    unittest.main()
