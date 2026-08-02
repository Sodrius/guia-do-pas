# Guia rápido de recrutamento de elaboradores

Este roteiro transforma candidatos em elaboradores aptos a receber demandas de uma prova definida sem atrasar a produção. Use-o junto aos modelos existentes; ele não substitui a definição, pelo contratante, de remuneração, cessão/licença de uso, confidencialidade e forma de pagamento.

## 1. Antes de divulgar

Defina em uma mensagem curta:

- disciplinas e conteúdos prioritários;
- produção estimada por pessoa e janela de entrega;
- valor e regra de pagamento do item-teste e dos itens aprovados;
- obrigação de entregar item autoral, gabarito, resolução, fontes e arquivos editáveis;
- disponibilidade esperada para uma rodada de correções;
- proibição de copiar ou apenas parafrasear a questão-espelho.

Não prometa uma quantidade fixa de itens antes de avaliar o teste e a capacidade declarada.

## 2. Triagem rápida

Envie `../templates/formulario_recrutamento_elaborador.md` e registre a resposta. Priorize quem:

- domina conteúdos necessários da disciplina, e não apenas a disciplina em geral;
- consegue justificar gabarito e construir distratores plausíveis;
- aceita revisão e devolução;
- consegue pesquisar, citar fontes e produzir recursos visuais de uso regular;
- informa uma capacidade semanal realista.

Experiência prévia com a banca-alvo é útil, mas não substitui correção científica, autoria e capacidade de seguir a ficha de espelho.

## 3. Item-teste

Para cada candidato pré-selecionado, monte uma demanda realista usando:

1. `../templates/ficha_espelho.md`;
2. o recorte da questão oficial correspondente;
3. `../templates/solicitacao_elaborador.md`.

O teste deve ter conteúdo compatível com o domínio declarado e prazo combinado. Exija exatamente o mesmo pacote da produção real: enunciado, alternativas, gabarito, resolução completa, fontes, créditos/arquivos de imagens e declaração de autoria.

Evite testes vagos como “faça uma questão de Matemática”. O teste precisa informar o que preservar, o que mudar, a habilidade e a dificuldade desejadas.

## 4. Avaliação padronizada

Faça primeiro as verificações eliminatórias:

- há uma única resposta correta;
- conteúdo e resolução estão corretos;
- o item pertence ao programa da fase;
- não há cópia, paráfrase ou adaptação superficial do espelho;
- fontes e direitos de textos/imagens são aceitáveis;
- a entrega contém todos os componentes obrigatórios.

Se passar, atribua de 0 a 2 pontos em cada dimensão:

| Dimensão | 0 | 1 | 2 |
|---|---|---|---|
| Correção científica | erro grave | ajuste localizado | correta e verificável |
| Validade | ambígua/inviável | corrigível | resposta única e bons distratores |
| Fidelidade à prova-alvo | inadequada | parcial | estrutura, linguagem e dificuldade compatíveis |
| Originalidade | cópia superficial | distância insuficiente | item independente |
| Entrega profissional | incompleta/atrasada | pequenos problemas | completa, clara e pontual |

Registre a avaliação no campo **Avaliação interna** do formulário e use `CHECKLIST_DE_REVISAO.md` para detalhar problemas.

Decisão sugerida:

- **9–10 pontos:** apto para atribuição normal;
- **7–8 pontos:** apto inicialmente para poucos itens e revisão próxima;
- **5–6 pontos:** novo teste ou banco de reserva, somente se o defeito for corrigível;
- **0–4 pontos ou falha eliminatória:** não atribuir neste ciclo.

A pontuação organiza a decisão; um erro científico grave, ambiguidade estrutural ou cópia não deve ser compensado por boa apresentação.

## 5. Primeira atribuição

Para o primeiro lote, atribua poucos itens por elaborador. Preencha uma linha por questão em `../templates/matriz_simulado.csv` e gere para cada uma:

- código único da demanda;
- ficha de espelho completa;
- solicitação de elaboração;
- recorte correto do item oficial;
- prazo e canal de entrega inequívocos.

Confira se código, disciplina, dia, número e espelho coincidem nos três registros. Altere o status da matriz de `planejada` para `atribuida`; ao receber confirmação do elaborador, use `em_elaboracao`.

Não distribua ao mesmo elaborador mais itens do que sua capacidade declarada nem concentre conteúdos críticos em uma única pessoa sem reserva.

## 6. Acompanhamento

Mantenha na matriz a única visão consolidada de responsável, prazo, status e pendências. Faça um contato curto antes do prazo para demandas com imagem, fonte externa ou cálculo complexo.

Ao receber:

1. registre arquivo e versão;
2. mude para `recebida` e depois `em_revisao`;
3. aplique o checklist individual;
4. aprove ou devolva com problema, gravidade e correção solicitada;
5. não distribua um lote maior antes de observar a qualidade e a resposta à primeira revisão.

## 7. Quadro mínimo de seleção

Mantenha uma planilha simples, separada da matriz das questões, com:

`nome, contato, disciplina, conteudos_fortes, capacidade_semanal, teste_codigo, nota, decisao, itens_iniciais, disponibilidade_correcao, observacoes`

Os estados recomendados são: `contatado`, `formulario_recebido`, `teste_enviado`, `teste_recebido`, `apto`, `reserva` e `nao_selecionado`.

## Checagem antes do envio de qualquer demanda

- [ ] candidato aprovado para aquela disciplina e conteúdo;
- [ ] condição de pagamento e uso acordada;
- [ ] linha criada na matriz;
- [ ] ficha de espelho preenchida;
- [ ] recorte do item correto anexado;
- [ ] solicitação informa entrega obrigatória e prazo;
- [ ] código é idêntico em todos os arquivos;
- [ ] há capacidade de revisão e, para itens críticos, alternativa de substituição.
