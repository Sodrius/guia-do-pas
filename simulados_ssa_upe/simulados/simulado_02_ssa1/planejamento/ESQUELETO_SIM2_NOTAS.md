# Esqueleto do Simulado 2 (SSA 1) — espelho do Processo 2026

Gerado por `gerar_esqueleto_sim2.py` → `esqueleto_sim2_ssa1.csv`. Uma linha por item, Q01→Q90.

## O que é e o que não é

Este é o **esqueleto**: matéria, conteúdo planejado, obra e habilidade-alvo por item.
A coluna **Ideia do item** fica em branco de propósito — é a leva do coordenador (o "tempero"
fino, gerado depois, item a item). Elaboradores só entram depois que o esqueleto for fechado.

## Como cada campo foi montado

- **Matéria (fixa):** copiada do espelho do Processo 2026
  (`corpus/processed/ssa_upe/ssa1/processo_2026/metadados_itens.csv`). Distribuição conferida:
  Português 12 · Arte 4 · Ed. Física 3 · Língua estrangeira 4 · Geografia 8 · História 8 ·
  Filosofia 4 · Sociologia 2 · Matemática 22 · Física 8 · Biologia 9 · Química 6 = 90.
  (Difere do SIM1/2025: lá era Port 11, Arte 3, EF 5, Filo 3, Fís 7, Quím 7.)
- **Conteúdo planejado:** **repetir os campeões** de frequência do raio-x SSA 1 (o que mais cai)
  e **cortar a cauda longa** — a prova precisa parecer um SSA de verdade, não um checklist do
  edital. Em cima disso, o **"gostinho diferente"** foi colocado com base em dados: rotacionamos
  parte dos itens exatamente para as **lacunas que a AUDITORIA_ESQUELETO_SIM1 apontou** como
  sub-cobertas pela matriz vigente (marcadas como `gap:` na coluna Nota).
- **Obra:** obras sugeridas do manual do triênio 2025/2027 (mesmo programa do Processo 2027),
  p. 31. Mesma proporção do SIM1 (~4 obras). Ver seção Obras.
- **Habilidades (alvo):** habilidade BNCC que o item **deve** cobrar. É **alvo de planejamento**,
  não classificação de item real — a habilidade definitiva se confirma lendo a questão pronta
  (`skills/revisar-questoes-ssa/references/mapeamento_habilidades_planilha.md`). Um código por
  item, com rótulo operacional curto.

## O "tempero" com base em dados (mudanças em relação ao SIM1)

Campeões mantidos; curingas colocados nas lacunas oficiais:

- **Português:** entram leitura crítica de mídia/fake news (Q3), semântica (Q9), divulgação
  científica com gráfico (Q12) e argumentação/texto legal (Q13) — campos de atuação que o SIM1
  não explicitava.
- **Arte (4 vagas):** função social/patrimônio PE (Q1), danças/músicas pernambucanas (Q11) e
  história da arte moderna/contemporânea PE (Q16) — o SIM1 cobria só visuais/cênicas/musicais.
- **Ed. Física (3 vagas):** ginástica (Q5), luta/capoeira (Q8) e aventura urbana (Q17) — sai a
  repetição de esporte do SIM1; dança fica na Arte.
- **Filosofia (4 vagas):** cobre o arco inteiro — origens/pré-socráticos (Q27), Sócrates-Platão-
  Aristóteles (Q29), moderna: racionalismo/empirismo (Q36) e contemporânea: fake news/ideologia
  (Q43). O SIM1 ficava só na Antiguidade.
- **História:** agência dos povos originários (Q30), romanos na África (Q37), comércio Afro-Ásia
  (Q40) e Império Muçulmano/viajantes (Q44).
- **Matemática:** mantém os campeões (razão/proporção, função quadrática, PA, tendência central,
  gráficos) e fecha os buracos do SIM1: sistemas do 1º grau (Q50), volume do paralelepípedo (Q61),
  dispersão/desvio padrão (Q65) e probabilidade (Q66).
- **Química (6 vagas):** entra balanceamento/estequiometria (Q83) e radioatividade/carbono-14 (Q85).
- **Biologia:** entra ecologia (Q82) e meio ambiente/sustentabilidade (Q86); método científico
  vira operação real na origem da vida (Q75).
- **Física:** entra hidrostática (Q84) e mais matéria & energia (Q80, Q89); cinemática não se
  repete além do necessário.

## Obras — mesma proporção do SIM1 (~4 obras)

No SIM1 caíram **4 obras** em ~5 posições (Gregório de Matos, Cronistas do Descobrimento,
Ana Miranda, Munduruku — esta como texto-base em Matemática). Para dar sabor diferente,
rotacionamos para obras ainda não usadas + uma como texto-base fora de Linguagens:

| Item | Obra | Papel |
|---|---|---|
| Q15 | Gil Vicente — *Autos e farsas de Gil Vicente* | Literatura (teatro/humanismo) — **nova** |
| Q18 | Tomás Antônio Gonzaga — *Marília de Dirceu & Cartas Chilenas* | Literatura (Arcadismo) — **nova** |
| Q19 | Daniel Munduruku — *O Karaíba: uma História do pré-Brasil* | Literatura de matriz indígena |
| Q26 | Olivieri & Villa (orgs.) — *Cronistas do Descobrimento* | Texto-base em **História** (fontes) — interdisciplinar |

Sobram do manual, para um eventual 5º encaixe: Gregório de Matos e Ana Miranda (*Boca do Inferno*).

## Pendências e ressalvas

- **Sociologia (Q42, Q45):** o espelho 2026 traz 2 itens, mas o programa do triênio 2025/2027
  (pp. 25–39) **não tem bloco autônomo de Sociologia** no 1º ano — é uma lacuna conhecida do
  raio-x (RX49). Mantidos por fidelidade ao espelho; validar o recorte.
- **Habilidades são alvo**, a confirmar no item real contra a coluna `Habilidades` da matriz oficial.
- Frequência é evidência de comportamento da prova, não obrigação de repetir conteúdo.
