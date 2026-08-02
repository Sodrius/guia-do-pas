import copy
import json
import statistics
import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.calibrar import (  # noqa: E402
    ajustar_media_monotonicamente,
    calibrar_item,
    calibrar_prova,
    faixa_por_acerto,
)


class CalibracaoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modelo = json.loads((RAIZ / "modelos" / "proxy_ssa_v0.1.0.json").read_text(encoding="utf-8"))

    def item(self, nota_por_dimensao=(1, 1, 1, 1, 1)):
        return {
            "item_id": "SIM1-Q01",
            "localizacao": "dia 1, posição 1",
            "fase": "SSA1",
            "area": "linguagens",
            "valido": True,
            "dimensoes": dict(
                zip(
                    (
                        "dominio_conteudo",
                        "operacao_cognitiva",
                        "etapas_dependentes",
                        "informacao_representacao",
                        "discriminacao_distratores",
                    ),
                    nota_por_dimensao,
                )
            ),
            "ruidos": [],
            "comparadores": [],
            "espelho": None,
            "justificativa": "Solução independente registrada.",
        }

    def test_faixas_limites(self):
        self.assertEqual(faixa_por_acerto(0.80), "muito facil")
        self.assertEqual(faixa_por_acerto(0.65), "facil")
        self.assertEqual(faixa_por_acerto(0.40), "media")
        self.assertEqual(faixa_por_acerto(0.20), "dificil")
        self.assertEqual(faixa_por_acerto(0.1999), "muito dificil")

    def test_item_invalido_nao_classificavel(self):
        item = self.item()
        item["valido"] = False
        item["motivos_invalidade"] = ["duas alternativas corretas"]
        resultado = calibrar_item(item, self.modelo)
        self.assertEqual(resultado["validade"], "nao_classificavel")
        self.assertIsNone(resultado["nota_editorial"])
        self.assertIsNone(resultado["acerto_previsto"])

    def test_saida_provisoria_e_deterministica(self):
        item = self.item()
        resultados = [calibrar_item(copy.deepcopy(item), self.modelo) for _ in range(3)]
        self.assertEqual(resultados[0], resultados[1])
        self.assertEqual(resultados[1], resultados[2])
        self.assertEqual(resultados[0]["rotulo_acerto"], "estimativa provisória")
        self.assertEqual(resultados[0]["selo"], "proxy SSA")
        self.assertEqual(resultados[0]["nota_editorial"], 5)

    def test_ajuste_preserva_ordem_e_media(self):
        probabilidades = [0.82, 0.61, 0.33, 0.12]
        ajustadas = ajustar_media_monotonicamente(probabilidades, 0.47)
        self.assertEqual(sorted(ajustadas, reverse=True), ajustadas)
        self.assertAlmostEqual(statistics.fmean(ajustadas), 0.47, places=7)

    def test_prova_aplica_restricao_por_area_e_reduz_confianca(self):
        modelo = copy.deepcopy(self.modelo)
        modelo["validation"]["status"] = "validada"
        modelo["areas"]["linguagens"] = copy.deepcopy(modelo["areas"]["_default"])
        modelo["areas"]["linguagens"]["origin"] = "isotonica_enem_comparavel_ssa1"
        itens = []
        for indice, dims in enumerate(((0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (2, 2, 2, 2, 2)), start=1):
            item = self.item(dims)
            item["item_id"] = f"Q{indice}"
            item["comparadores"] = [
                {"id": f"C{n}", "nota_editorial": 5, "fonte": "oficial", "motivo_semelhanca": "mesma operação"}
                for n in range(3)
            ]
            item["espelho"] = {"id": "E", "nota_editorial": 5, "fonte": "oficial"}
            itens.append(item)
        resultado = calibrar_prova(
            {
                "prova_id": "P1",
                "itens": itens,
                "resultados_ssa": {"geral": None, "por_area": {"linguagens": 0.20}},
            },
            modelo,
        )
        self.assertAlmostEqual(resultado["perfil_geral"]["media_acerto_previsto"], 0.20, places=5)
        self.assertTrue(resultado["ajustes_ssa"][0]["reduziu_confianca"])
        self.assertTrue(all(item["confianca"] == "media" for item in resultado["itens"]))


if __name__ == "__main__":
    unittest.main()
