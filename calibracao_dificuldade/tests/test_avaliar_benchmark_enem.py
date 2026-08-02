import csv
import sys
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.avaliar_benchmark_enem import (  # noqa: E402
    avaliar,
    carregar_itens,
    carregar_previsoes,
    spearman,
    spearman_dentro_da_area,
)


class SpearmanTest(unittest.TestCase):
    def test_ordem_inversa_da_correlacao_menos_um(self):
        self.assertAlmostEqual(spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)

    def test_empates_usam_posto_medio(self):
        # Sem tratamento de empate, esta comparação daria valores diferentes.
        self.assertAlmostEqual(spearman([1, 1, 2, 3], [1, 1, 2, 3]), 1.0)

    def test_amostra_pequena_demais_nao_produz_valor(self):
        self.assertIsNone(spearman([1, 2], [2, 1]))


class BenchmarkTest(unittest.TestCase):
    def _csv(self, caminho, cabecalho, linhas):
        with caminho.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(cabecalho)
            escritor.writerows(linhas)

    def _cenario(self, pasta, previstos, observados):
        itens = pasta / "itens.csv"
        previsoes = pasta / "previsoes.csv"
        self._csv(
            itens,
            ["edicao", "area", "item_id", "taxa_acerto", "n_respostas"],
            [["2024", "matematica", f"I{i}", valor, 1000] for i, valor in enumerate(observados)],
        )
        self._csv(
            previsoes,
            ["edicao", "area", "item_id", "acerto_previsto", "versao_modelo"],
            [["2024", "matematica", f"I{i}", valor, "v0"] for i, valor in enumerate(previstos)],
        )
        return carregar_previsoes(previsoes), carregar_itens(itens)

    def test_modelo_perfeito_supera_baseline_e_acerta_a_ordem(self):
        with tempfile.TemporaryDirectory() as temporario:
            observados = [0.2, 0.4, 0.6, 0.8]
            previsoes, itens = self._cenario(Path(temporario), observados, observados)
            resultado = avaliar(previsoes, itens)
            self.assertEqual(resultado["n_pareadas"], 4)
            self.assertAlmostEqual(resultado["geral"]["modelo"]["spearman"], 1.0)
            self.assertEqual(resultado["geral"]["modelo"]["rmse"], 0.0)
            self.assertTrue(resultado["geral"]["superou_baseline"])

    def test_modelo_que_so_repete_a_media_nao_supera_o_baseline(self):
        with tempfile.TemporaryDirectory() as temporario:
            observados = [0.2, 0.4, 0.6, 0.8]
            previsoes, itens = self._cenario(Path(temporario), [0.5] * 4, observados)
            resultado = avaliar(previsoes, itens)
            self.assertFalse(resultado["geral"]["superou_baseline"])
            self.assertEqual(resultado["geral"]["ganho_rmse_pp"], 0.0)

    def test_vies_aparece_com_sinal(self):
        with tempfile.TemporaryDirectory() as temporario:
            observados = [0.2, 0.4, 0.6, 0.8]
            previstos = [valor + 0.1 for valor in observados]
            previsoes, itens = self._cenario(Path(temporario), previstos, observados)
            resultado = avaliar(previsoes, itens)
            self.assertAlmostEqual(resultado["geral"]["modelo"]["vies"], 0.1)
            self.assertAlmostEqual(resultado["geral"]["modelo"]["spearman"], 1.0)

    def test_item_sem_observacao_e_relatado_e_nao_entra_na_metrica(self):
        with tempfile.TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            observados = [0.2, 0.4, 0.6, 0.8]
            previsoes, itens = self._cenario(pasta, observados, observados)
            extra = pasta / "extra.csv"
            self._csv(
                extra,
                ["edicao", "area", "item_id", "acerto_previsto"],
                [["2024", "matematica", "INEXISTENTE", 0.5]],
            )
            previsoes = previsoes + carregar_previsoes(extra)
            resultado = avaliar(previsoes, itens)
            self.assertEqual(resultado["n_pareadas"], 4)
            self.assertEqual(resultado["n_sem_observacao"], 1)

    def test_item_anulado_sai_do_conjunto_por_padrao(self):
        with tempfile.TemporaryDirectory() as temporario:
            itens = Path(temporario) / "itens.csv"
            self._csv(
                itens,
                ["edicao", "area", "item_id", "taxa_acerto", "n_respostas", "aplicacao"],
                [
                    ["2024", "matematica", "I0", 0.5, 1000, "regular"],
                    ["2024", "matematica", "I1", 0.2, 1000, "anulado"],
                ],
            )
            self.assertEqual(len(carregar_itens(itens)), 1)
            self.assertEqual(len(carregar_itens(itens, incluir_anulados=True)), 2)

    def test_n_minimo_descarta_item_com_poucas_respostas(self):
        with tempfile.TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            itens = pasta / "itens.csv"
            self._csv(
                itens,
                ["edicao", "area", "item_id", "taxa_acerto", "n_respostas"],
                [["2024", "matematica", "I0", 0.5, 10], ["2024", "matematica", "I1", 0.6, 5000]],
            )
            self.assertEqual(len(carregar_itens(itens, n_minimo=100)), 1)


class DentroDaAreaTest(unittest.TestCase):
    def _pareados(self, previstos_por_area, observados_por_area):
        pareados = []
        for area in previstos_por_area:
            for previsto, observado in zip(previstos_por_area[area], observados_por_area[area]):
                pareados.append(
                    {"area": area, "acerto_previsto": previsto, "acerto_observado": observado}
                )
        return pareados

    def test_acertar_so_a_ordem_entre_areas_nao_conta_como_acerto(self):
        # Este modelo é o pior possível dentro de cada área: inverte a ordem por
        # completo. Mesmo assim a correlação global fica em torno de 0,5, que
        # passaria por sinal aproveitável num relatório. A métrica principal
        # mostra o que de fato aconteceu, que é -1.
        observados = {
            "matematica": [0.16, 0.18, 0.20, 0.22, 0.24],
            "linguagens": [0.76, 0.78, 0.80, 0.82, 0.84],
        }
        previstos = {area: list(reversed(valores)) for area, valores in observados.items()}
        pareados = self._pareados(previstos, observados)
        global_ = spearman(
            [item["acerto_previsto"] for item in pareados],
            [item["acerto_observado"] for item in pareados],
        )
        self.assertGreater(global_, 0.5)
        # Não dá exatamente -1 porque os desvios das duas áreas coincidem e
        # empatam entre si, o que os postos médios resolvem sem chegar ao extremo.
        self.assertLess(spearman_dentro_da_area(pareados), -0.95)

    def test_ordem_perfeita_dentro_da_area_da_um(self):
        observados = {
            "matematica": [0.2, 0.3, 0.4],
            "linguagens": [0.6, 0.7, 0.8],
        }
        pareados = self._pareados(observados, observados)
        self.assertAlmostEqual(spearman_dentro_da_area(pareados), 1.0)

    def test_metrica_principal_entra_no_relatorio(self):
        with tempfile.TemporaryDirectory() as temporario:
            observados = [0.2, 0.4, 0.6, 0.8]
            previsoes, itens = self._cenario_simples(Path(temporario), observados, observados)
            resultado = avaliar(previsoes, itens)
            self.assertIn("spearman_dentro_da_area", resultado["metrica_principal"])

    def _cenario_simples(self, pasta, previstos, observados):
        return BenchmarkTest._cenario(BenchmarkTest(), pasta, previstos, observados)


if __name__ == "__main__":
    unittest.main()
