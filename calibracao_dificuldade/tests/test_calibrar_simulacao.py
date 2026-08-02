import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.calibrar_simulacao import ajustar, ajustar_reta, aplicar  # noqa: E402


def _itens(area, pares, edicao="2022"):
    return [
        {"area": area, "edicao": edicao, "acerto_simulado": simulado, "acerto_observado": real}
        for simulado, real in pares
    ]


class RetaTest(unittest.TestCase):
    def test_recupera_uma_relacao_linear_exata(self):
        pares = [(0.2, 0.35), (0.4, 0.55), (0.6, 0.75)]
        inclinacao, intercepto = ajustar_reta(pares)
        self.assertAlmostEqual(inclinacao, 1.0)
        self.assertAlmostEqual(intercepto, 0.15)

    def test_simulado_constante_vira_a_media(self):
        # Sem variação no simulado não há o que calibrar: sobra prever a média.
        inclinacao, intercepto = ajustar_reta([(0.5, 0.2), (0.5, 0.4), (0.5, 0.6)])
        self.assertEqual(inclinacao, 0.0)
        self.assertAlmostEqual(intercepto, 0.4)


class CalibracaoTest(unittest.TestCase):
    def test_cada_area_recebe_a_propria_curva(self):
        treino = _itens("matematica", [(0.5, 0.2), (0.7, 0.3)]) + _itens(
            "linguagens", [(0.5, 0.6), (0.7, 0.8)]
        )
        curvas = ajustar(treino)
        self.assertNotEqual(
            curvas["por_area"]["matematica"]["intercepto"],
            curvas["por_area"]["linguagens"]["intercepto"],
        )
        # A mesma taxa simulada precisa virar previsões diferentes por área.
        self.assertLess(
            aplicar(curvas, "matematica", 0.6), aplicar(curvas, "linguagens", 0.6)
        )

    def test_previsao_fica_dentro_de_zero_e_um(self):
        curvas = ajustar(_itens("matematica", [(0.1, 0.05), (0.9, 0.95)]))
        self.assertGreaterEqual(aplicar(curvas, "matematica", -5.0), 0.0)
        self.assertLessEqual(aplicar(curvas, "matematica", 5.0), 1.0)

    def test_area_desconhecida_cai_na_curva_geral(self):
        curvas = ajustar(_itens("matematica", [(0.2, 0.3), (0.8, 0.7)]))
        self.assertIsInstance(aplicar(curvas, "area_que_nao_existe", 0.5), float)

    def test_calibracao_preserva_a_ordem_quando_a_inclinacao_e_positiva(self):
        curvas = ajustar(_itens("matematica", [(0.2, 0.3), (0.5, 0.45), (0.8, 0.7)]))
        previstos = [aplicar(curvas, "matematica", valor) for valor in (0.2, 0.5, 0.8)]
        self.assertEqual(previstos, sorted(previstos))


if __name__ == "__main__":
    unittest.main()
