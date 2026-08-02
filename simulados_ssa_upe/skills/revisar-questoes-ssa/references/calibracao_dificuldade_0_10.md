# Delegação da calibração de dificuldade

A fonte única para dificuldade é a skill `../../../../calibracao_dificuldade/skills/calibrar-dificuldade-provas/`. Este arquivo existe apenas para manter compatibilidade com o fluxo do revisor SSA.

## Como delegar

1. Concluir solução independente, validade, risco de recurso e leitura real dos comparadores.
2. Invocar a skill `calibrar-dificuldade-provas` com item, lote ou prova completa.
3. Fornecer fase, área, posição, cinco dimensões sustentadas por evidência, três a seis comparadores oficiais e espelho.
4. Copiar para o parecer o resultado versionado: validade, dimensões, nota editorial, dificuldade legítima, ruídos, acerto previsto e intervalo, faixa, confiança, comparadores, diferença do espelho, selo e versões.
5. Manter o rótulo `estimativa provisória` e o selo `proxy SSA` enquanto a saída assim indicar.

Não recalcular percentuais por regra própria, não aumentar dificuldade por defeito e não promover selos manualmente. Item inválido permanece `não classificável`.

Para prova completa, repassar os resultados SSA somente como restrição agregada e usar o perfil retornado por posição, área e dia. A revisão editorial pode comentar as implicações, mas não alterar silenciosamente a calibração.
