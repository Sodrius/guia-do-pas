#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
RAIZ_REPOSITORIO = RAIZ.parent
OBRIGATORIOS = (
    "README.md",
    "manifestos/fontes.csv",
    "manifestos/versoes.csv",
    "modelos/proxy_ssa_v0.1.0.json",
    "esquemas/item_entrada.schema.json",
    "esquemas/respostas_anonimas.schema.json",
    "esquemas/resultado_item.schema.json",
    "skills/calibrar-dificuldade-provas/SKILL.md",
    "skills/calibrar-dificuldade-provas/agents/openai.yaml",
)
COLUNAS_FONTE = {
    "instituicao",
    "edicao",
    "fase",
    "aplicacao",
    "area",
    "fonte_url",
    "referencia_local",
    "data_acesso",
    "formula_pontuacao",
    "confiabilidade",
    "status",
}


def validar() -> list[str]:
    erros = []
    for relativo in OBRIGATORIOS:
        if not (RAIZ / relativo).exists():
            erros.append(f"Arquivo obrigatório ausente: {relativo}")

    with (RAIZ / "manifestos" / "fontes.csv").open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        campos = set(leitor.fieldnames or [])
        if COLUNAS_FONTE - campos:
            erros.append(f"Manifesto sem colunas: {', '.join(sorted(COLUNAS_FONTE - campos))}")
        for numero, linha in enumerate(leitor, start=2):
            for campo in ("instituicao", "edicao", "fase", "aplicacao", "area", "data_acesso", "formula_pontuacao", "confiabilidade"):
                if not linha.get(campo, "").strip():
                    erros.append(f"Manifesto linha {numero}: {campo} vazio")
            referencia = linha.get("referencia_local", "").strip()
            if referencia and not (RAIZ / referencia).resolve().exists():
                erros.append(f"Manifesto linha {numero}: referência local ausente: {referencia}")
            if not referencia and not linha.get("fonte_url", "").strip():
                erros.append(f"Manifesto linha {numero}: sem URL nem referência local")

    for esquema in (RAIZ / "esquemas").glob("*.json"):
        try:
            json.loads(esquema.read_text(encoding="utf-8"))
        except json.JSONDecodeError as erro:
            erros.append(f"JSON inválido em {esquema.name}: {erro}")

    try:
        modelo = json.loads((RAIZ / "modelos" / "proxy_ssa_v0.1.0.json").read_text(encoding="utf-8"))
        for area, curva in modelo["areas"].items():
            pontos = curva["points"]
            xs = [ponto[0] for ponto in pontos]
            ys = [ponto[1] for ponto in pontos]
            if xs != sorted(xs) or xs[0] != 0 or xs[-1] != 10:
                erros.append(f"Curva {area}: notas devem cobrir 0 a 10 em ordem")
            if any(anterior < seguinte for anterior, seguinte in zip(ys, ys[1:])):
                erros.append(f"Curva {area}: acerto deve ser monotônico decrescente")
            if any(not 0 <= valor <= 1 for valor in ys):
                erros.append(f"Curva {area}: acerto fora de 0 a 1")
    except (KeyError, json.JSONDecodeError) as erro:
        erros.append(f"Modelo padrão inválido: {erro}")

    skill = (RAIZ / "skills" / "calibrar-dificuldade-provas" / "SKILL.md").read_text(encoding="utf-8")
    if "TODO" in skill:
        erros.append("SKILL.md ainda contém TODO")
    openai = (RAIZ / "skills" / "calibrar-dificuldade-provas" / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if "$calibrar-dificuldade-provas" not in openai:
        erros.append("agents/openai.yaml não menciona $calibrar-dificuldade-provas no prompt")
    return erros


def main() -> int:
    erros = validar()
    if erros:
        for erro in erros:
            print(f"ERRO: {erro}")
        return 1
    print("Projeto de calibração válido.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
