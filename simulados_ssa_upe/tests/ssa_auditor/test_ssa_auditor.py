"""Testes inteiramente fictícios; nenhum item é tratado como corpus oficial real."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

from tools.ssa_auditor.core import (  # noqa: E402
    AuditError,
    audit,
    blind_item,
    duplicate_evidence,
    enrich_from_answer_key,
    import_docx,
    import_pdf,
    load_corpus,
    match_items,
    normalize_item,
    parse_question_text,
    validate_controls,
)


TEXT_ITEM = """Questão 1. TEXTO FICTÍCIO PARA TESTE.
Qual alternativa representa o resultado fictício?
A) Resultado alfa.
B) Resultado beta.
C) Resultado gama.
D) Resultado delta.
E) Resultado épsilon.
Gabarito: C
"""


def make_docx(path: Path, text: str = TEXT_ITEM, with_media: bool = False) -> None:
    ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    paragraphs = "".join(f'<w:p><w:r><w:t>{line}</w:t></w:r></w:p>' for line in text.splitlines())
    xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{ns}"><w:body>{paragraphs}</w:body></w:document>'
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)
        if with_media:
            archive.writestr("word/media/image1.png", b"\x89PNG\r\n\x1a\nFICTICIO")


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def fixture_item(item_id: str = "FICTICIO_1", origin: str = "oficial", phase: str = "SSA1", discipline: str = "Biologia") -> dict:
    item = parse_question_text(TEXT_ITEM, fase=phase, disciplina=discipline, origem=origin)[0]
    item["item_id"] = item_id
    item["origem"] = origin
    item["ano"] = 2001
    item["prova_id"] = "PROVA_FICTICIA_A"
    return item


class SSAAuditorTests(unittest.TestCase):
    def test_01_extracao_docx(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "ficticio.docx"
            make_docx(path)
            items = import_docx(path)
            self.assertEqual(len(items), 1)
            self.assertEqual(len(items[0]["alternativas"]), 5)

    def test_02_extracao_pdf(self) -> None:
        try:
            import fitz
        except ImportError:
            self.fail("PyMuPDF é dependência de teste obrigatória")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "ficticio.pdf"
            doc = fitz.open()
            page = doc.new_page()
            page.insert_textbox(fitz.Rect(40, 40, 550, 800), TEXT_ITEM, fontsize=10)
            doc.save(path)
            doc.close()
            items = import_pdf(path)
            self.assertEqual(len(items), 1)
            self.assertIn("alternativa", items[0]["comando"].lower())

    def test_03_separacao_gabarito(self) -> None:
        item = parse_question_text(TEXT_ITEM)[0]
        blind, _ = blind_item(item, 123)
        self.assertEqual(item["gabarito"], "C")
        self.assertNotIn("gabarito", json.dumps(blind, ensure_ascii=False).lower())
        self.assertNotIn("C", [x.get("gabarito") for x in [blind]])

    def test_marcacao_editorial_da_correta_nao_vaza(self) -> None:
        item = fixture_item()
        item["alternativas"][0]["texto"] += " - c"
        item["alternativas"][1]["texto"] += " (C)"
        item["alternativas"][2]["texto"] += " (Correta)"
        blind, _ = blind_item(item, 123, shuffle_alts=False)
        payload = json.dumps(blind, ensure_ascii=False).lower()
        self.assertNotIn("correta", payload)
        self.assertNotIn("gabarito", payload)
        self.assertNotIn("(c)", payload)
        self.assertNotIn("- c", payload)

    def test_comentario_pos_alternativa_fica_fora_do_lote_docx(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "revisao_ficticia.docx"
            make_docx(path, TEXT_ITEM.replace("Gabarito: C", "Comentário fictício: trocar o distrator."))
            item = import_docx(path)[0]
            self.assertEqual(item["alternativas"][-1]["texto"], "Resultado épsilon.")
            self.assertIn("trocar o distrator", item["comentarios_revisao"][0])
            blind, _ = blind_item(item, 123)
            self.assertNotIn("trocar o distrator", json.dumps(blind, ensure_ascii=False))

    def test_gabarito_externo_enriquece_variantes_sem_colisao(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            key = Path(td) / "gabarito_ficticio.json"
            write_json(key, {"Q20 (Inglês 1)": "A", "Q20 (Espanhol 1)": "B"})
            first = fixture_item("Q20", "desconhecida")
            second = fixture_item("Q20", "desconhecida")
            enriched = enrich_from_answer_key([first, second], key)
            self.assertEqual([x["gabarito"] for x in enriched], ["A", "B"])
            self.assertEqual(len({x["item_id"] for x in enriched}), 2)

    def test_04_remocao_metadados(self) -> None:
        item = fixture_item()
        item["comando"] = "No Simulado do Guia do Paz, Questão oficial SSA 1 2025."
        blind, _ = blind_item(item, 10, aggressive=True)
        payload = json.dumps(blind, ensure_ascii=False).lower()
        self.assertNotIn("guia do paz", payload)
        self.assertNotIn("2025", payload)
        self.assertNotIn("arquivo_origem", blind)
        self.assertNotIn("origem", blind)

    def test_05_embaralhamento_reversivel(self) -> None:
        item = fixture_item()
        blind, mapping = blind_item(item, 99)
        restored = {mapping["inverse"][a["letra"]]: a["texto"] for a in blind["alternativas"]}
        original = {a["letra"]: a["texto"] for a in item["alternativas"]}
        self.assertEqual(restored, original)

    def test_ids_cegos_nao_colidem_entre_itens(self) -> None:
        first = fixture_item("ITEM_A")
        second = fixture_item("ITEM_B")
        blind_a, _ = blind_item(first, 99)
        blind_b, _ = blind_item(second, 99)
        self.assertNotEqual(blind_a["item_id"], blind_b["item_id"])

    def test_06_isolamento_rotulos(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            input_path = base / "entrada.json"
            write_json(input_path, fixture_item(origin="desconhecida"))
            out = audit(input_path, mode="item", project_root=base, corpus_root=base / "corpus", reports_root=base / "reports")
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            allowed = manifest["access_control"]["fase_a_pode_acessar"]
            self.assertEqual(len(allowed), 5)
            self.assertFalse(any("_private" in path or "labels" in path for path in allowed))
            self.assertTrue((out / "_private" / "labels" / "labels.json").exists())

    def test_07_pareamento_fase_disciplina(self) -> None:
        target = fixture_item("ALVO", "desconhecida", "SSA1", "Biologia")
        corpus = [
            fixture_item("BIO1", "oficial", "SSA1", "Biologia"),
            fixture_item("HIS1", "oficial", "SSA1", "História"),
            fixture_item("BIO2", "oficial", "SSA2", "Biologia"),
        ]
        analogs, warnings = match_items(target, corpus)
        self.assertEqual(analogs[0]["id"], "BIO1")
        self.assertEqual(warnings, [])

    def test_08_validacao_json_schema(self) -> None:
        try:
            import jsonschema
        except ImportError:
            self.fail("jsonschema é dependência de teste obrigatória")
        schema_path = PROJECT / "skills" / "ssa-auditor" / "schemas" / "item.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.validate(fixture_item(), schema)

    def test_09_geracao_relatorios_item(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            input_path = base / "entrada.json"
            write_json(input_path, fixture_item(origin="desconhecida"))
            out = audit(input_path, mode="item", project_root=base, corpus_root=base / "corpus", reports_root=base / "reports")
            for name in ("relatorio_item.md", "relatorio_item.html", "relatorio_item.json", "manifest.json"):
                self.assertTrue((out / name).exists(), name)

    def test_10_deteccao_duplicata(self) -> None:
        item = fixture_item("ALVO", "desconhecida")
        official = fixture_item("OFICIAL", "oficial")
        result = duplicate_evidence(item, [official])
        self.assertTrue(result[0]["duplicata_exata"])
        self.assertTrue(result[0]["contaminado"])

    def test_11_execucao_modo_item(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            source = base / "item.txt"
            source.write_text(TEXT_ITEM, encoding="utf-8")
            out = audit(source, mode="item", project_root=base, corpus_root=base / "corpus")
            report = json.loads((out / "relatorio_item.json").read_text(encoding="utf-8"))
            self.assertIn(report["distinguibilidade"], {"baixa", "moderada", "alta"})
            self.assertLessEqual(len(report["lacunas_prioritarias"]), 3)

    def test_12_execucao_modo_prova(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            source = base / "prova.json"
            a = fixture_item("Q01", "desconhecida")
            b = fixture_item("Q02", "desconhecida")
            b["comando"] = "Qual alternativa representa outro resultado fictício?"
            write_json(source, [a, b])
            out = audit(source, mode="prova", project_root=base, corpus_root=base / "corpus")
            for name in ("relatorio_prova.md", "relatorio_prova.html", "resultados_itens.csv", "resultados_itens.json", "prioridades_revisao.csv", "metricas_estatisticas.json"):
                self.assertTrue((out / name).exists(), name)

    def test_13_corpus_insuficiente(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            status = load_corpus(Path(td) / "inexistente")
            self.assertEqual(status.items, [])
            self.assertTrue(status.warnings)

    def test_14_sem_suporte_visual(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            source = base / "visual.docx"
            make_docx(source, with_media=True)
            items = import_docx(source, base / "visuais")
            self.assertTrue(items[0]["imagens"])
            blind, _ = blind_item(items[0], 4)
            self.assertFalse(blind["analise_visual_disponivel"])
            self.assertNotIn("descrição", json.dumps(blind, ensure_ascii=False).lower())

    def test_15_controles_falhos_invalidam(self) -> None:
        controls = [
            {"tipo": "oficial_intacta", "probabilidade_oficial_ssa": 0.8},
            {"tipo": "fortemente_descaracterizada", "probabilidade_oficial_ssa": 0.8},
        ]
        result = validate_controls(controls)
        self.assertFalse(result["valido"])
        self.assertEqual(result["status"], "falhou")

    def test_minimo_cinco_rodadas(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            source = base / "item.txt"
            source.write_text(TEXT_ITEM, encoding="utf-8")
            with self.assertRaises(AuditError):
                audit(source, mode="item", project_root=base, rounds=4)

    def test_dados_sao_marcados_ficticios(self) -> None:
        self.assertIn("FICTÍCIO", TEXT_ITEM)


if __name__ == "__main__":
    unittest.main()
