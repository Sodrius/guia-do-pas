# Pipeline de planejamento SSA por espelho

O perfil atual foi calibrado com `SSA3:2025` como V1 e `SSA3:2026` como V2.
Para reconstruir a planilha, basta indicar os dois espelhos:

```powershell
python pipeline_por_espelho.py --espelho SSA3:2025 --espelho SSA3:2026
```

O pipeline localiza os quatro PDFs oficiais, mede palavras e recursos, monta o
conteúdo, regenera os Apps Scripts e produz `auditoria_pipeline_ssa3.json`.
A hierarquia editorial é fixa:

1. o espelho dita a matéria, a posição e os recursos estruturais;
2. a matriz oficial limita o universo de conteúdos válidos;
3. o raio-x longitudinal prioriza o que mais cai e evita picos conjunturais;
4. o plano editorial escolhe o conteúdo de cada posição dentro desses limites.

O conteúdo do item-espelho não é autoridade. A calibração atual, porém, é
conservadora: 191 dos 202 itens objetivos preservam a distribuição anterior.
Onze posições aliviam concentrações, corrigem conflito com obra indicada ou
acomodam quatro trocas explícitas de Sociologia por História.

Ele interrompe a geração se alguma trava falhar:

- 202 itens objetivos e duas redações;
- média de palavras por alternativa em todos os itens objetivos;
- conteúdos compatíveis com o programa oficial do manual;
- matéria idêntica à do espelho, salvo quatro exceções editoriais registradas;
- limites conservadores para os picos monitorados em cada prova;
- sugestões apenas para diferenciar elaboradores que compartilham conteúdo;
- sugestões regionais específicas, nunca o genérico “ambientar em Pernambuco”;
- um bloco de três itens e, logo depois, um bloco de dois por prova;
- identificação numérica de todo item com três ou mais imagens;
- dez vagas disponíveis para revisores no bloco de pagamentos.

As sugestões separam pautas repetidas entre elaboradores sem ocupar todas as
linhas: um elaborador fica como referência livre e apenas os demais recebem
recortes diferenciais. Conteúdos de ocorrência única só recebem sugestão quando
é preciso garantir obra, abordagem, recorte regional ou estrutura de bloco.

Para conferir a saída sem regenerá-la:

```powershell
python pipeline_por_espelho.py --espelho SSA3:2025 --espelho SSA3:2026 --auditar-apenas
```

Um novo par ou outra fase entra como novo perfil: preserva o mesmo contrato de
auditoria e troca apenas os adaptadores de segmentação, manual, raio-x e obras.
