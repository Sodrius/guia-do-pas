# Processo: de áudio de correção a banco de erros recorrentes

## Contexto

Ao revisar um item enviado por um elaborador, o coordenador grava um áudio corrigindo o item em voz alta (o que está errado, por quê, o que deveria ser). Este documento define como transformar esse áudio em tópicos de erro registrados no banco geral, para que, quando um elaborador cometer um erro do mesmo tipo, o coordenador consiga localizar e reenviar o tópico correspondente em vez de reexplicar do zero.

Isto formaliza, para o par áudio → banco de erros, o passo "produzir retrospectiva com defeitos recorrentes" de `FLUXO_DE_PRODUCAO.md` (seção 6). Cada projeto mantém o seu próprio banco de ocorrências, pois exemplos, elaboradores e critérios de fidelidade pertencem à prova-alvo.

## Entrada esperada

Antes de aplicar este processo, obtenha uma transcrição verificável por uma ferramenta disponível ou forneça uma das opções abaixo:

- a transcrição em texto do áudio (colada na conversa ou em arquivo `.txt`/`.md`);
- um áudio já transcrito por outra ferramenta.

Se só houver o arquivo de áudio e o ambiente não tiver transcrição, obtenha o texto antes de continuar.

## Passo a passo

1. Ler a transcrição completa e identificar cada problema apontado pelo coordenador (um áudio pode gerar vários tópicos).
2. Para cada problema, extrair:
   - **categoria** — usar as categorias de `CHECKLIST_DE_REVISAO.md` (correção científica, validade, qualidade pedagógica, fidelidade à prova-alvo, originalidade, texto e apresentação);
   - **descrição do erro** — o que estava errado, em termos genéricos (não amarrado à questão específica), para que o tópico sirva para qualquer item futuro do mesmo tipo;
   - **por que é um erro / correção esperada** — a explicação que o coordenador daria ao elaborador;
   - **origem** — item, simulado e elaborador de onde veio o áudio (guardado como metadado, mesmo o banco sendo organizado por categoria — serve para auditoria, não para separar o banco por pessoa).
3. Verificar se um tópico equivalente já existe no banco de erros do projeto antes de criar um novo:
   - se existir, apenas acrescentar a nova ocorrência (data + origem) ao tópico existente;
   - se não existir, criar um tópico novo na categoria correspondente.
4. Escrever ou atualizar o banco de erros específico do projeto seguindo o formato de entrada definido nele.
5. Não apagar nem reescrever tópicos antigos silenciosamente — histórico de ocorrências é o que permite ver se um elaborador está repetindo o mesmo erro.

## Quando reenviar a um elaborador

Ao identificar que um elaborador cometeu um erro que já tem tópico no banco, localizar o tópico pela categoria/descrição e reenviar diretamente o texto do tópico (descrição + correção esperada), em vez de gravar um novo áudio explicando o mesmo problema outra vez.
