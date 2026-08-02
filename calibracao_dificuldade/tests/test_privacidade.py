import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.agregar_respostas_anonimas import agregar, carregar_gabarito, carregar_respostas  # noqa: E402
from scripts.agregar_resultados_ssa import agregar as agregar_ssa  # noqa: E402


class PrivacidadeTest(unittest.TestCase):
    def _csv(self, caminho, cabecalho, linhas):
        with caminho.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(cabecalho)
            escritor.writerows(linhas)

    def test_rejeita_identificador_pessoal(self):
        with tempfile.TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            gabarito = pasta / "gabarito.csv"
            respostas = pasta / "respostas.csv"
            self._csv(gabarito, ["item_id", "gabarito"], [["Q1", "A"]])
            self._csv(
                respostas,
                ["aplicacao_id", "usuario_anonimo_id", "item_id", "resposta", "status", "email"],
                [["A1", "u001", "Q1", "A", "respondida", "pessoa@example.com"]],
            )
            with self.assertRaisesRegex(ValueError, "identificação pessoal"):
                carregar_respostas(respostas, carregar_gabarito(gabarito))

    def test_agregado_nao_contem_ids_individuais(self):
        with tempfile.TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            gabarito = pasta / "gabarito.csv"
            respostas = pasta / "respostas.csv"
            self._csv(gabarito, ["item_id", "gabarito"], [["Q1", "A"], ["Q2", "B"]])
            self._csv(
                respostas,
                ["aplicacao_id", "usuario_anonimo_id", "item_id", "resposta", "status"],
                [
                    ["A1", "u001", "Q1", "A", "respondida"],
                    ["A1", "u001", "Q2", "B", "respondida"],
                    ["A1", "u002", "Q1", "C", "respondida"],
                    ["A1", "u002", "Q2", "", "omitida"],
                    ["A2", "u001", "Q1", "A", "respondida"],
                ],
            )
            chave = carregar_gabarito(gabarito)
            resultado = agregar(carregar_respostas(respostas, chave), chave)
            serializado = json.dumps(resultado, ensure_ascii=False)
            self.assertNotIn("u001", serializado)
            self.assertNotIn("u002", serializado)
            self.assertEqual(resultado["n_usuarios_em_mais_de_uma_aplicacao"], 1)
            self.assertEqual(resultado["sobreposicao_para_equalizacao"][0]["participantes_comuns"], 1)
            self.assertEqual(resultado["sobreposicao_para_equalizacao"][0]["diferenca_b_menos_a"], 0.0)

    def test_listao_publica_apenas_estatisticas(self):
        with tempfile.TemporaryDirectory() as temporario:
            entrada = Path(temporario) / "listao.csv"
            self._csv(
                entrada,
                ["nome", "nota", "status"],
                [["Ana", "10,0", "presente"], ["Bruno", "0", "presente"], ["Carla", "", "ausente"]],
            )
            resultado = agregar_ssa(entrada, "nota", "status", {"ausente"}, excluir_zero=False)
            self.assertEqual(resultado["n_validos"], 2)
            self.assertEqual(resultado["n_ausentes"], 1)
            self.assertEqual(resultado["media"], 5.0)
            self.assertNotIn("Ana", json.dumps(resultado))


if __name__ == "__main__":
    unittest.main()
