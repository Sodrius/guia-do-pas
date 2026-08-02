# -*- coding: utf-8 -*-
"""
Calibra a dificuldade (Nível 0-10) do esqueleto do SIM2 usando o modelo oficial
do subprojeto calibracao_dificuldade (selo 'proxy SSA', rótulo 'estimativa provisória').

Nível 0-10 = nota_editorial = soma das 5 dimensões (0-2 cada):
  dominio_conteudo, operacao_cognitiva, etapas_dependentes,
  informacao_representacao, discriminacao_distratores.

As dimensões de cada item são um ALVO de planejamento (o item ainda não existe),
atribuídas ancorando nos itens REAIS do SSA 1 2025 já calibrados
(calibracao_dificuldade/relatorios/ssa1_2025/itens.csv) para o mesmo conteúdo/operação,
buscando um espalhamento realista (entrada fácil, miolo médio, poucas difíceis).
Deve ser recalibrado no item real quando ele existir.

Uso: python gerar_calibracao_sim2.py
Saídas:
  - entrada em calibracao_dificuldade/dados/processados/simulados/simulado_02_ssa1/entrada_calibracao.json
  - resultado em calibracao_dificuldade/relatorios/simulado_02_ssa1/resultado_calibracao.json
  - imprime a coluna Nível (J) pronta pra colar e a distribuição de faixas.
"""
import sys, json, csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ_GUIA = AQUI.parents[3]  # guia_do_pas
CALIB = RAIZ_GUIA / "calibracao_dificuldade"
sys.path.insert(0, str(CALIB / "scripts"))
import calibrar  # noqa: E402

# matéria (col E do esqueleto) -> area no padrão do calibrador
AREA = {
    "Arte": "arte", "Português": "lingua_portuguesa", "Educação Física": "educacao_fisica",
    "Língua estrangeira": "lingua_estrangeira", "Geografia": "geografia", "História": "historia",
    "Filosofia": "filosofia", "Sociologia": "sociologia", "Matemática": "matematica",
    "Física": "fisica", "Biologia": "biologia", "Química": "quimica",
}

# num -> (dominio_conteudo, operacao_cognitiva, etapas_dependentes,
#         informacao_representacao, discriminacao_distratores)
DIMS = {
    # ----- DIA 1 -----
    1:(1,1,0,1,1), 2:(0,1,1,1,1), 3:(1,2,1,1,2), 4:(0,1,0,1,1), 5:(0,1,0,0,1),
    6:(0,1,1,1,1), 7:(0,1,0,1,1), 8:(1,1,0,1,1), 9:(1,1,1,1,1), 10:(1,1,0,1,2),
    11:(1,0,0,1,1), 12:(1,1,1,2,1), 13:(1,2,1,1,1), 14:(1,1,0,1,1), 15:(2,2,1,2,2),
    16:(1,1,0,1,1), 17:(1,1,0,1,1), 18:(1,1,1,1,2), 19:(1,1,1,1,1), 20:(0,1,1,1,1),
    21:(0,1,0,1,1), 22:(1,1,1,1,1), 23:(0,1,0,1,1), 24:(1,1,0,1,1), 25:(0,1,0,1,1),
    26:(1,1,0,1,2), 27:(1,1,0,1,1), 28:(1,1,1,1,1), 29:(1,1,0,1,1), 30:(1,1,0,1,1),
    31:(2,1,1,1,2), 32:(1,1,0,1,1), 33:(1,1,0,1,1), 34:(1,1,1,2,1), 35:(1,1,1,1,2),
    36:(1,2,1,1,1), 37:(1,1,0,1,1), 38:(1,1,1,1,1), 39:(1,1,0,1,1), 40:(1,2,1,1,2),
    41:(1,1,1,1,2), 42:(1,1,0,1,1), 43:(1,1,1,1,1), 44:(1,2,1,1,1), 45:(1,1,0,1,1),
    # ----- DIA 2 -----
    46:(1,1,1,0,1), 47:(0,1,1,0,1), 48:(1,1,1,1,1), 49:(1,1,1,0,1), 50:(1,1,2,1,1),
    51:(1,1,1,0,1), 52:(1,1,1,0,1), 53:(1,1,1,1,1), 54:(1,1,1,1,1), 55:(1,1,1,1,1),
    56:(1,1,1,1,1), 57:(1,1,1,0,1), 58:(1,1,2,0,1), 59:(1,1,2,1,1), 60:(1,1,1,1,1),
    61:(1,1,1,1,1), 62:(1,1,1,0,1), 63:(1,1,2,1,1), 64:(0,1,1,1,1), 65:(2,1,2,1,1),
    66:(1,2,1,1,1), 67:(1,2,2,1,1), 68:(1,1,1,1,1), 69:(1,1,0,1,1), 70:(1,1,0,1,1),
    71:(1,1,0,1,1), 72:(1,1,1,1,1), 73:(1,1,2,1,1), 74:(1,2,2,1,1), 75:(1,2,1,1,1),
    76:(1,1,0,1,1), 77:(1,2,2,1,1), 78:(1,1,0,1,1), 79:(1,1,1,1,1), 80:(1,1,2,1,1),
    81:(1,1,0,1,1), 82:(1,1,0,1,1), 83:(1,1,2,0,1), 84:(1,1,2,1,1), 85:(2,1,1,1,1),
    86:(1,1,0,2,2), 87:(1,1,1,1,1), 88:(1,1,1,1,1), 89:(1,2,2,1,1), 90:(1,1,0,1,1),
}

def main():
    esqueleto = list(csv.DictReader(open(AQUI/"esqueleto_sim2_ssa1.csv", encoding="utf-8-sig")))
    assert len(esqueleto) == 90
    itens = []
    for row in esqueleto:
        n = int(row["Nº"]); dia = int(row["Dia"])
        materia = row["Matéria"]; conteudo = row["Conteúdo planejado"]
        d = DIMS[n]
        no_dia = n if dia == 1 else n - 45
        itens.append({
            "item_id": f"SIM2-D{dia}-Q{no_dia:02d}",
            "localizacao": f"SIM2 dia {dia} questão {no_dia}",
            "fase": "SSA 1",
            "area": AREA[materia],
            "valido": True,
            "dimensoes": {
                "dominio_conteudo": d[0], "operacao_cognitiva": d[1],
                "etapas_dependentes": d[2], "informacao_representacao": d[3],
                "discriminacao_distratores": d[4],
            },
            "justificativa": f"{materia}: {conteudo} (alvo de planejamento; recalibrar no item real).",
        })
    prova = {"prova_id": "SIM2-SSA1", "itens": itens}

    modelo = calibrar.ler_json(calibrar.MODELO_PADRAO)
    resultado = calibrar.calibrar_prova(prova, modelo)

    ent_dir = CALIB/"dados"/"processados"/"simulados"/"simulado_02_ssa1"
    rel_dir = CALIB/"relatorios"/"simulado_02_ssa1"
    calibrar.gravar_json(ent_dir/"entrada_calibracao.json", prova)
    calibrar.gravar_json(rel_dir/"resultado_calibracao.json", resultado)

    # coluna Nível (J) pronta p/ colar, na ordem Q01->Q90
    niveis = [str(it["nota_editorial"]) for it in resultado["itens"]]
    (AQUI/"sim2_nivel_J.tsv").write_text("\n".join(niveis)+"\n", encoding="utf-8")

    faixas = resultado["perfil_geral"]["distribuicao_faixas"]
    print("Selo:", resultado["selo"], "| modelo:", resultado["versao_modelo"])
    print("Nível médio:", resultado["perfil_geral"]["media_nota_editorial"],
          "| mediana:", resultado["perfil_geral"]["mediana_nota_editorial"])
    print("Distribuição de faixas:", faixas)
    print("Sequências de 3+ na mesma faixa:", len(resultado["sequencias_de_tres_ou_mais"]))
    from collections import Counter
    print("Distribuição de Nível 0-10:", dict(sorted(Counter(int(x) for x in niveis).items())))

if __name__ == "__main__":
    main()
