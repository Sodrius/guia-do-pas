import sys
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.vincular_texto_dos_itens import (  # noqa: E402
    extrair_questoes,
    identificar_cadernos,
    ler_gabarito_pdf,
    limpar_ruido_de_pagina,
    separar_enunciado,
    vincular,
)


GABARITO_PDF = """QUESTÃO GABARITO
46 D
47 A
QUESTÃO
GABARITO
INGLÊS ESPANHOL
1 A D
2 C B
3 E E
6 D
7 A
"""


class GabaritoPdfTest(unittest.TestCase):
    def test_le_colunas_de_lingua_e_posicoes_comuns(self):
        lido = ler_gabarito_pdf(GABARITO_PDF)
        self.assertEqual(lido[1], {"EN": "A", "ES": "D"})
        self.assertEqual(lido[6], {"comum": "D"})
        self.assertEqual(lido[46], {"comum": "D"})

    def test_pdf_sem_tabela_e_recusado(self):
        with self.assertRaises(ValueError):
            ler_gabarito_pdf("texto qualquer sem gabarito nenhum")


class SegmentacaoTest(unittest.TestCase):
    def test_blocos_de_lingua_reiniciam_a_numeracao(self):
        texto = (
            "Questões de 01 a 05 (opção inglês)\n"
            "QUESTÃO 01\nprimeira de inglês\n"
            "Questões de 01 a 05 (opção espanhol)\n"
            "QUESTÃO 01\nprimeira de espanhol\n"
            "Questões de 06 a 45\n"
            "QUESTÃO 06\ncomum a todos\n"
        )
        questoes = extrair_questoes(texto)
        self.assertEqual(
            [(q["posicao_impressa"], q["lingua"]) for q in questoes],
            [(1, "EN"), (1, "ES"), (6, None)],
        )

    def test_cabecalho_com_dois_pontos_tambem_e_reconhecido(self):
        # 2022 escreve "(opção: inglês)"; 2024 escreve "(opção inglês)".
        texto = (
            "Questões de 01 a 05 (opção: inglês)\nQUESTÃO 01\nx\n"
            "Questões de 01 a 05 (opção: espanhol)\nQUESTÃO 01\ny\n"
        )
        self.assertEqual([q["lingua"] for q in extrair_questoes(texto)], ["EN", "ES"])

    def test_texto_da_questao_vai_ate_a_proxima(self):
        questoes = extrair_questoes("QUESTÃO 07\nenunciado sete\nQUESTÃO 08\nenunciado oito\n")
        self.assertIn("enunciado sete", questoes[0]["texto"])
        self.assertNotIn("enunciado oito", questoes[0]["texto"])


class EnunciadoTest(unittest.TestCase):
    def test_artigo_a_no_inicio_de_linha_nao_e_confundido_com_alternativa(self):
        texto = (
            "QUESTÃO 12\n"
            "A cidade cresceu depressa naquele período.\n"
            "A seguir, o autor descreve o efeito disso.\n"
            "O texto defende que\n"
            "A\n a população diminuiu.\n"
            "B\n a economia estagnou.\n"
            "C\n o clima mudou.\n"
            "D\n a renda subiu.\n"
            "E\n o emprego caiu.\n"
        )
        enunciado, alternativas = separar_enunciado(texto)
        self.assertIn("A cidade cresceu", enunciado)
        self.assertIn("O texto defende que", enunciado)
        self.assertTrue(alternativas.startswith("A"))
        self.assertIn("o emprego caiu", alternativas)

    def test_alternativa_com_texto_na_mesma_linha(self):
        texto = (
            "QUESTÃO 01\n"
            "O texto estabelece uma relação para\n"
            "A\n alertar as pessoas.\n"
            "B conscientizar os indivíduos\nsobre o tempo.\n"
            "C\n apresentar avanços.\n"
            "D\n orientar os usuários.\n"
            "E\n informar os interessados.\n"
        )
        enunciado, alternativas = separar_enunciado(texto)
        self.assertEqual(enunciado, "O texto estabelece uma relação para")
        self.assertIn("conscientizar", alternativas)

    def test_questao_sem_as_cinco_alternativas_nao_separa(self):
        self.assertIsNone(separar_enunciado("QUESTÃO 03\nenunciado solto\nA\n só uma opção.\n"))

    def test_ruido_de_pagina_sai(self):
        sujo = "texto real ENEM2024ENEM2024ENEM2024 e *020225CI25* fim"
        self.assertEqual(limpar_ruido_de_pagina(sujo), "texto real e fim")


class IdentificacaoTest(unittest.TestCase):
    def setUp(self):
        self.deslocamentos = {"linguagens": 0, "humanas": 45}
        self.tamanhos = {"linguagens": 3, "humanas": 2}
        # Caderno 900: inglês A,C,E e espanhol D,B,E nas posições de língua.
        self.gabaritos = {
            ("linguagens", "900-EN"): {"gabarito": "ACD", "lingua": "EN", "n_posicoes_de_lingua": 2},
            ("linguagens", "900-ES"): {"gabarito": "DBD", "lingua": "ES", "n_posicoes_de_lingua": 2},
            ("linguagens", "901-EN"): {"gabarito": "BBB", "lingua": "EN", "n_posicoes_de_lingua": 2},
            ("linguagens", "901-ES"): {"gabarito": "BBB", "lingua": "ES", "n_posicoes_de_lingua": 2},
        }
        self.pdf = {1: {"EN": "A", "ES": "D"}, 2: {"EN": "C", "ES": "B"}, 3: {"comum": "D"}}

    def test_identifica_o_caderno_pelo_gabarito(self):
        # Com poucas posições o piso de 20 comparações não é atingido, então o
        # teste usa o caminho realista: sequência longa o bastante.
        gabaritos = {
            ("linguagens", "900-EN"): {
                "gabarito": "AC" + "D" * 30,
                "lingua": "EN",
                "n_posicoes_de_lingua": 2,
            },
            ("linguagens", "901-EN"): {
                "gabarito": "BB" + "E" * 30,
                "lingua": "EN",
                "n_posicoes_de_lingua": 2,
            },
        }
        pdf = {1: {"EN": "A", "ES": "D"}, 2: {"EN": "C", "ES": "B"}}
        pdf.update({posicao: {"comum": "D"} for posicao in range(3, 33)})
        encontrados = identificar_cadernos(pdf, gabaritos, {"linguagens": 0}, {"linguagens": 32})
        self.assertEqual(encontrados, {"linguagens": "900"})

    def test_dois_codigos_para_a_mesma_prova_sao_aceitos(self):
        # 2022 registra a mesma prova sob dois CO_PROVA, um por aplicação.
        gabaritos = {
            ("humanas", "1055"): {"gabarito": "A" * 32, "lingua": None, "n_posicoes_de_lingua": 0},
            ("humanas", "1175"): {"gabarito": "A" * 32, "lingua": None, "n_posicoes_de_lingua": 0},
        }
        pdf = {posicao: {"comum": "A"} for posicao in range(46, 78)}
        sequencias = {
            ("humanas", "1055"): tuple(f"I{n}" for n in range(32)),
            ("humanas", "1175"): tuple(f"I{n}" for n in range(32)),
        }
        encontrados = identificar_cadernos(
            pdf, gabaritos, {"humanas": 45}, {"humanas": 32}, sequencias
        )
        self.assertIn(encontrados["humanas"], {"1055", "1175"})

    def test_dois_codigos_com_itens_diferentes_sao_recusados(self):
        gabaritos = {
            ("humanas", "1055"): {"gabarito": "A" * 32, "lingua": None, "n_posicoes_de_lingua": 0},
            ("humanas", "1175"): {"gabarito": "A" * 32, "lingua": None, "n_posicoes_de_lingua": 0},
        }
        pdf = {posicao: {"comum": "A"} for posicao in range(46, 78)}
        sequencias = {
            ("humanas", "1055"): tuple(f"I{n}" for n in range(32)),
            ("humanas", "1175"): tuple(f"J{n}" for n in range(32)),
        }
        with self.assertRaises(ValueError):
            identificar_cadernos(pdf, gabaritos, {"humanas": 45}, {"humanas": 32}, sequencias)

    def test_recusa_quando_nenhum_caderno_bate(self):
        gabaritos = {
            ("linguagens", "900-EN"): {"gabarito": "A" * 32, "lingua": "EN", "n_posicoes_de_lingua": 2}
        }
        pdf = {posicao: {"comum": "B"} for posicao in range(1, 33)}
        with self.assertRaises(ValueError):
            identificar_cadernos(pdf, gabaritos, {"linguagens": 0}, {"linguagens": 32})


class VinculoTest(unittest.TestCase):
    def test_posicao_comum_de_linguagens_casa_sem_marcacao_de_lingua(self):
        mapa = [
            {"area": "linguagens", "caderno": "900-EN", "posicao": 1, "item_id": "A1"},
            {"area": "linguagens", "caderno": "900-ES", "posicao": 1, "item_id": "A2"},
            {"area": "linguagens", "caderno": "900-EN", "posicao": 2, "item_id": "C1"},
            {"area": "linguagens", "caderno": "900-ES", "posicao": 2, "item_id": "C1"},
        ]
        questoes = [
            {"posicao_impressa": 1, "lingua": "EN", "texto": "QUESTÃO 01\nx"},
            {"posicao_impressa": 1, "lingua": "ES", "texto": "QUESTÃO 01\ny"},
            {"posicao_impressa": 2, "lingua": None, "texto": "QUESTÃO 02\nz"},
        ]
        vinculados, auditoria = vincular(
            questoes, {"linguagens": "900"}, mapa, {"linguagens": 0}, {"linguagens": 2}
        )
        self.assertEqual([item["item_id"] for item in vinculados], ["A1", "A2", "C1"])
        self.assertEqual(auditoria["posicoes_sem_vinculo"], [])

    def test_posicao_fora_do_mapa_e_relatada(self):
        mapa = [{"area": "humanas", "caderno": "800", "posicao": 1, "item_id": "H1"}]
        questoes = [{"posicao_impressa": 99, "lingua": None, "texto": "QUESTÃO 99\nx"}]
        vinculados, auditoria = vincular(questoes, {"humanas": "800"}, mapa, {"humanas": 45}, {"humanas": 1})
        self.assertEqual(vinculados, [])
        self.assertEqual(auditoria["posicoes_sem_vinculo"], [99])


if __name__ == "__main__":
    unittest.main()
