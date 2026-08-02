#!/usr/bin/env python3
"""Encaminha para o motor versionado do subprojeto, sem duplicar a implementação."""

from pathlib import Path
import runpy
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
runpy.run_path(str(PROJECT_ROOT / "scripts" / "calibrar.py"), run_name="__main__")
