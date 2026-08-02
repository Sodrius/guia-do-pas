from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import AuditError, audit, build_complete_corpus, import_existing_reference_corpus, prepare_corpus_layout


def parser() -> argparse.ArgumentParser:
    project_default = Path(__file__).resolve().parents[2]
    p = argparse.ArgumentParser(prog="ssa-auditor", description="Auditoria cega e comparativa de itens/provas SSA-UPE.")
    p.add_argument("entrada", nargs="?", type=Path)
    p.add_argument("--modo", choices=("auto", "item", "prova"), default="auto")
    p.add_argument("--fase")
    p.add_argument("--disciplina")
    p.add_argument("--rodadas", type=int, default=5)
    p.add_argument("--semente", type=int, default=20260728)
    p.add_argument("--propor-revisao", action="store_true")
    p.add_argument("--gabarito", type=Path)
    p.add_argument("--raiz-projeto", type=Path, default=project_default)
    p.add_argument("--corpus", type=Path)
    p.add_argument("--reports", type=Path)
    p.add_argument("--preparar-corpus", action="store_true")
    p.add_argument("--importar-corpus-existente", action="store_true")
    p.add_argument("--construir-corpus-completo", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    root = args.raiz_projeto.resolve()
    corpus = (args.corpus or root / "corpus").resolve()
    if args.preparar_corpus:
        prepare_corpus_layout(corpus)
        print(json.dumps({"status": "ok", "corpus": str(corpus)}, ensure_ascii=False))
        return 0
    if args.importar_corpus_existente:
        try:
            result = import_existing_reference_corpus(root, corpus)
        except AuditError as exc:
            print(json.dumps({"status": "erro", "erro": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
        print(json.dumps({"status": "ok", **result}, ensure_ascii=False))
        return 0
    if args.construir_corpus_completo:
        try:
            result = build_complete_corpus(root, corpus)
        except AuditError as exc:
            print(json.dumps({"status": "erro", "erro": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
        print(json.dumps({"status": "ok", **result}, ensure_ascii=False))
        return 0
    if not args.entrada:
        parser().error("informe a entrada ou use --preparar-corpus")
    try:
        output = audit(
            args.entrada.resolve(),
            mode=args.modo,
            project_root=root,
            reports_root=args.reports.resolve() if args.reports else None,
            corpus_root=corpus,
            phase=args.fase,
            discipline=args.disciplina,
            rounds=args.rodadas,
            seed=args.semente,
            propose_revision=args.propor_revisao,
            answer_key=args.gabarito.resolve() if args.gabarito else None,
        )
    except AuditError as exc:
        print(json.dumps({"status": "erro", "erro": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps({"status": "ok", "relatorio": str(output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
