import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.treinar_modelo import treinar_modelo  # noqa: E402


class TreinoTest(unittest.TestCase):
    def test_holdout_inteiro_e_criterios(self):
        registros = []
        for edicao in ("2022", "2023", "2024", "2025"):
            for nota in range(11):
                registros.append(
                    {
                        "edicao": edicao,
                        "area": "matematica",
                        "score": nota,
                        "accuracy": 0.90 - 0.08 * nota,
                    }
                )
        modelo = treinar_modelo(registros, "2025", "teste", "fontes-teste")
        validacao = modelo["validation"]
        self.assertEqual(validacao["n_train"], 33)
        self.assertEqual(validacao["n_holdout"], 11)
        self.assertEqual(validacao["status"], "validada")
        self.assertLessEqual(validacao["mae"], 0.15)
        self.assertGreaterEqual(validacao["spearman"], 0.50)
        pontos = modelo["areas"]["matematica"]["points"]
        self.assertTrue(all(a[1] >= b[1] for a, b in zip(pontos, pontos[1:])))

    def test_nao_valida_sem_edicao_retida(self):
        registros = [
            {"edicao": "2022", "area": "ciencias", "score": nota, "accuracy": 0.9 - 0.08 * nota}
            for nota in range(11)
        ]
        modelo = treinar_modelo(registros, "2025", "teste", "fontes-teste")
        self.assertEqual(modelo["validation"]["status"], "nao_validada")
        self.assertEqual(modelo["validation"]["n_holdout"], 0)


if __name__ == "__main__":
    unittest.main()
