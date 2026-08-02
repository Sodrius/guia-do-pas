"""Entrada estável da Skill para o pipeline mantido no subprojeto SSA/UPE."""

from __future__ import annotations

import sys
from pathlib import Path

WORKSPACE = next(
    (parent for parent in Path(__file__).resolve().parents if (parent / "guia_do_pas" / "simulados_ssa_upe").is_dir()),
    Path.cwd(),
)
PROJECT = WORKSPACE / "guia_do_pas" / "simulados_ssa_upe"
sys.path.insert(0, str(PROJECT))

from tools.ssa_auditor.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
