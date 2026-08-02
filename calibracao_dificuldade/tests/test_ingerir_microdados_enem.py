import csv
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts.ingerir_microdados_enem import (  # noqa: E402
    escrever_respostas,
    ler_itens,
    montar_gabaritos_por_caderno,
)
from scripts.processar_enem_normalizado import processar  # noqa: E402


# posicao;area;item;gabarito;prova;lingua;anulado;adaptado;a;b;c
# Linguagens ocupa 1..2 e matemática 136..138, como no arquivo oficial, onde a
# posição é contada ao longo da prova inteira e não da área.
ITENS = [
    ("1", "LC", "9001", "A", "1000", "0", "0", "0", "1.5", "1.0", "0.2"),
    ("1", "LC", "9002", "B", "1000", "1", "0", "0", "1.4", "1.1", "0.2"),
    ("2", "LC", "9003", "C", "1000", "", "0", "0", "1.3", "0.5", "0.2"),
    ("136", "MT", "9004", "D", "2000", "", "0", "0", "2.0", "-0.5", "0.1"),
    ("137", "MT", "9005", "E", "2000", "", "1", "0", "", "", ""),
    ("138", "MT", "9006", "A", "2000", "", "0", "0", "1.8", "1.5", "0.1"),
    ("136", "MT", "9007", "D", "2900", "", "0", "1", "2.0", "-0.5", "0.1"),
]

# sequencial;lingua;presenca LC/MT;prova LC/MT;respostas LC/MT;nota LC/MT
PARTICIPANTES = [
    ("100", "0", "1", "1", "1000", "2000", "AC", "DAA", "600", "700"),
    ("101", "1", "1", "1", "1000", "2000", "BC", "DBA", "500", "400"),
    ("102", "0", "1", "1", "1000", "2000", "ZC", "EAA", "300", "300"),
    ("103", "0", "0", "1", "", "2000", "", "DAA", "", "900"),
]
# O gabarito oficial de linguagens é um vetor único: primeiro os itens de inglês
# (TP_LINGUA 0), depois os de espanhol (TP_LINGUA 1), depois os comuns. O caderno
# do participante tem só a língua dele, então é mais curto que este vetor.
GABARITO_LC = "ABC"
GABARITO_MT = "DXA"  # o oficial marca a posição anulada com X


def _montar_zip(caminho: Path, gabarito_mt: str = GABARITO_MT, gabarito_lc: str = GABARITO_LC) -> None:
    itens = [
        "CO_POSICAO;SG_AREA;CO_ITEM;TX_GABARITO;CO_PROVA;TP_LINGUA;IN_ITEM_ABAN;"
        "IN_ITEM_ADAPTADO;NU_PARAM_A;NU_PARAM_B;NU_PARAM_C"
    ]
    itens += [";".join(linha) for linha in ITENS]
    micro = [
        "NU_SEQUENCIAL;TP_LINGUA;TP_PRESENCA_LC;TP_PRESENCA_MT;CO_PROVA_LC;CO_PROVA_MT;"
        "TX_RESPOSTAS_LC;TX_RESPOSTAS_MT;NU_NOTA_LC;NU_NOTA_MT;TX_GABARITO_LC;TX_GABARITO_MT;"
        "TP_PRESENCA_CN;TP_PRESENCA_CH;CO_PROVA_CN;CO_PROVA_CH;TX_RESPOSTAS_CN;TX_RESPOSTAS_CH;"
        "NU_NOTA_CN;NU_NOTA_CH"
    ]
    for linha in PARTICIPANTES:
        micro.append(";".join(linha) + f";{gabarito_lc};{gabarito_mt};0;0;;;;;;")
    with zipfile.ZipFile(caminho, "w") as zf:
        zf.writestr("DADOS/ITENS_PROVA_2099.csv", "\n".join(itens).encode("latin-1"))
        zf.writestr("DADOS/RESULTADOS_2099.csv", "\n".join(micro).encode("latin-1"))


class IngestaoTest(unittest.TestCase):
    def setUp(self):
        self._temporario = tempfile.TemporaryDirectory()
        self.pasta = Path(self._temporario.name)
        self.zip = self.pasta / "microdados_enem_2099.zip"
        _montar_zip(self.zip)

    def tearDown(self):
        self._temporario.cleanup()

    def _ingerir(self, **kwargs):
        caminho_zip = kwargs.pop("zip", self.zip)
        with zipfile.ZipFile(caminho_zip) as zf:
            mapa, metadados, auditoria_itens = ler_itens(
                zf, "2099", kwargs.pop("incluir_adaptados", False)
            )
            auditoria_respostas = escrever_respostas(
                zf,
                self.pasta / "respostas.csv",
                "2099",
                montar_gabaritos_por_caderno(mapa),
                kwargs.pop("faixa_nota", None),
                kwargs.pop("fracao", 1),
                kwargs.pop("limite_linhas", None),
            )
        return mapa, metadados, auditoria_itens, auditoria_respostas

    def test_posicao_e_renumerada_para_comecar_em_um_na_area(self):
        mapa, _, auditoria, _ = self._ingerir()
        posicoes_mt = sorted(linha["posicao"] for linha in mapa if linha["area"] == "matematica")
        self.assertEqual(posicoes_mt, [1, 2, 3])
        self.assertEqual(auditoria["deslocamento_de_posicao_por_area"], {"linguagens": 0, "matematica": 135})

    def test_tp_lingua_zero_e_ingles(self):
        # Inverter estes dois rótulos não quebra nenhuma taxa de acerto, porque o
        # item continua casando com quem o respondeu, mas troca em silêncio o
        # enunciado ligado a cada item na hora de juntar com o PDF da prova.
        mapa, _, _, _ = self._ingerir()
        por_item = {linha["item_id"]: linha["caderno"] for linha in mapa}
        self.assertEqual(por_item["9001"], "1000-EN")  # TP_LINGUA 0
        self.assertEqual(por_item["9002"], "1000-ES")  # TP_LINGUA 1

    def test_lingua_estrangeira_vira_caderno_separado(self):
        mapa, _, _, _ = self._ingerir()
        cadernos_lc = {linha["caderno"] for linha in mapa if linha["area"] == "linguagens"}
        self.assertEqual(cadernos_lc, {"1000-ES", "1000-EN"})
        # A posição 2 é comum às duas línguas e precisa existir nos dois cadernos.
        posicao2 = {
            linha["caderno"]: linha["item_id"]
            for linha in mapa
            if linha["posicao"] == 2 and linha["area"] == "linguagens"
        }
        self.assertEqual(posicao2, {"1000-ES": "9003", "1000-EN": "9003"})

    def test_prova_adaptada_sai_por_padrao_e_pode_voltar(self):
        mapa, _, auditoria, _ = self._ingerir()
        self.assertEqual(auditoria["itens_de_provas_adaptadas"], 1)
        self.assertNotIn("9007", {linha["item_id"] for linha in mapa})
        mapa_com, _, _, _ = self._ingerir(incluir_adaptados=True)
        self.assertIn("9007", {linha["item_id"] for linha in mapa_com})

    def test_item_anulado_fica_no_mapa_para_nao_deslocar_posicoes(self):
        mapa, metadados, auditoria, _ = self._ingerir()
        self.assertEqual(auditoria["itens_anulados"], 1)
        self.assertIn("9005", {linha["item_id"] for linha in mapa})
        por_item = {linha["item_id"]: linha for linha in metadados}
        self.assertEqual(por_item["9005"]["aplicacao"], "anulado")
        self.assertEqual(por_item["9004"]["aplicacao"], "regular")

    def test_parametros_tri_sao_preservados(self):
        _, metadados, auditoria, _ = self._ingerir()
        self.assertTrue(auditoria["parametros_tri_disponiveis"])
        por_item = {linha["item_id"]: linha for linha in metadados}
        self.assertEqual(por_item["9004"]["tri_b"], "-0.5")

    def test_gabarito_reconstruido_bate_com_o_oficial(self):
        _, _, _, auditoria = self._ingerir()
        conferencia = auditoria["conferencia_de_gabarito"]
        self.assertEqual(conferencia["divergencias"], 0)
        self.assertGreater(conferencia["posicoes_conferidas"], 0)
        # Um caderno por língua, mais o de matemática.
        self.assertEqual(conferencia["comparados"], 3)

    def test_gabarito_deslocado_e_denunciado(self):
        # Simula exatamente o erro que a conferência existe para pegar.
        deslocado = self.pasta / "deslocado.zip"
        _montar_zip(deslocado, gabarito_mt="ADA")
        _, _, _, auditoria = self._ingerir(zip=deslocado)
        self.assertGreater(auditoria["conferencia_de_gabarito"]["divergencias"], 0)

    def test_linguagens_alinha_o_vetor_oficial_mais_longo(self):
        # Trocar a língua de um bloco tem de acusar divergência: se o alinhamento
        # fosse ingênuo, inglês seria comparado contra o gabarito de espanhol.
        trocado = self.pasta / "trocado.zip"
        _montar_zip(trocado, gabarito_lc="BAC")
        _, _, _, auditoria = self._ingerir(zip=trocado)
        self.assertGreater(auditoria["conferencia_de_gabarito"]["divergencias"], 0)

    def test_ausente_nao_entra_nas_respostas(self):
        _, _, _, auditoria = self._ingerir()
        # 4 participantes ausentes em CN e CH, mais o 103 ausente em LC.
        self.assertEqual(auditoria["descartes"]["ausente_ou_eliminado"], 9)
        self.assertEqual(auditoria["linhas_por_area"], {"linguagens": 3, "matematica": 4})

    def test_identificador_sequencial_e_aceito(self):
        _, _, _, auditoria = self._ingerir()
        self.assertEqual(auditoria["coluna_identificadora"], "NU_SEQUENCIAL")

    def test_faixa_de_nota_filtra_por_area_e_nao_por_participante(self):
        _, _, _, auditoria = self._ingerir(faixa_nota=(500.0, 1000.0))
        # 103 tem MT=900 e entra; 102 fica fora nas duas; 101 entra só em LC.
        self.assertEqual(auditoria["linhas_por_area"], {"linguagens": 2, "matematica": 2})

    def test_saida_alimenta_o_processador_e_gera_taxa_correta(self):
        mapa, _, _, _ = self._ingerir()
        caminho_mapa = self.pasta / "mapa.csv"
        with caminho_mapa.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.DictWriter(
                arquivo, fieldnames=["edicao", "area", "caderno", "posicao", "item_id", "gabarito"]
            )
            escritor.writeheader()
            escritor.writerows(mapa)
        itens, auditoria = processar(
            self.pasta / "respostas.csv",
            caminho_mapa,
            None,
            None,
            "teste",
            "2099-01-01",
        )
        por_item = {item["item_id"]: item for item in itens}
        # Item 9001 (espanhol, gabarito A): responderam 100 -> A e 102 -> Z.
        self.assertEqual(por_item["9001"]["n_respostas"], 2)
        self.assertEqual(por_item["9001"]["taxa_acerto"], 0.5)
        # Item 9004 (matemática, gabarito D): 100, 101 e 103 acertam; 102 erra.
        self.assertEqual(por_item["9004"]["n_respostas"], 4)
        self.assertEqual(por_item["9004"]["taxa_acerto"], 0.75)
        self.assertEqual(auditoria["areas"], ["linguagens", "matematica"])


if __name__ == "__main__":
    unittest.main()
