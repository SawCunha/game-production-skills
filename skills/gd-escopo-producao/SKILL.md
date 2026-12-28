---
name: gd-escopo-producao
description: Planeja o escopo e os marcos de produção de um jogo, com o que entra, o que sai, a ordem de corte e as metas de protótipo, fatia vertical, alpha e beta. Use quando falarem em escopo, cronograma, roadmap, milestones, MVP, vertical slice, "quanto tempo leva", "dá para fazer sozinho" ou "estamos atrasados, o que cortar". Não use para jam de prazo fixo (parceira game-jam) nem para quebrar em tarefas (jogo-entregas).
---

# Escopo e produção

**Objetivo único:** fazer o jogo caber no tempo e nas pessoas que existem, com a ordem de corte decidida antes do aperto.

## Antes de escrever, pesquise

1. **Como funciona:** leia `conceito.md`, `loop.md` e `references/pesquisa.md`.
2. **Como é aplicado:** procure 2 relatos de projeto (postmortem) de jogos parecidos e com equipe parecida. Quanto levou e o que cortaram?
3. **O que se espera:** o que o público do gênero considera completo: horas, fases, idiomas, plataformas?

Pergunte só o que não dá para descobrir: quantas pessoas, quantas horas por semana de verdade, e se existe data que não se move. Quem faz jogo fora do expediente tem outra conta: use as horas reais, não as desejadas.

## Passos

1. **Liste tudo o que o jogo pede**, por tipo: sistemas, conteúdo, interface, som, ferramentas, build, loja. O esquecido mais comum fica em menu, opções, salvamento, tradução e página da loja.
2. **Separe sistema de conteúdo.** Sistema custa uma vez, conteúdo custa por unidade. O tamanho de um jogo quase sempre explode no conteúdo.
3. **Meça antes de multiplicar.** Faça uma unidade completa (uma fase, um inimigo), anote as horas e só então estime as outras. Sem medida, escreva a estimativa como faixa e diga que é chute.
4. **Classifique:** *Essencial* (sem isso não é este jogo), *Importante*, *Bom ter*. Se tudo ficou essencial, refaça pelos pilares.
5. **Escreva a ordem de corte agora**, do primeiro ao último item. Decidir com calma evita cortar o que é fácil no lugar do que é fraco.
6. **Distribua nos marcos**, cada um com critério de pronto que se verifica jogando.
7. **Reserve folga.** Separe tempo para polimento e correção como item do plano, não como sobra.

## Entrega: `docs/design/escopo.md`

Na trilha rápida da `jogo-maestro`, bastam as linhas de "Cabe no tempo" em `docs/design/jogo.md`: horas, o que entra, o que fica fora e o primeiro corte.

```markdown
# Escopo
Capacidade real: [pessoas] × [h/semana] = ___ h até [data ou "sem data"]
## Inventário
| Item | Tipo | Classe | Quantidade | h por unidade | Medido ou estimado | Total |
## Marcos
| Marco | Critério de pronto | Data ou horas |
## Ordem de corte
1. [primeiro a sair] economiza ___ h, o jogo perde ___
## Riscos
| Risco | Sinal de que está acontecendo | Resposta |
```

Se o usuário quiser acompanhar o inventário com contas e filtros, ofereça uma planilha.

## Marcos

| Marco | Pronto quando |
|---|---|
| Protótipo | Responde à dúvida mortal. O código pode ir para o lixo |
| Fatia vertical | Um trecho curto com arte, som e interface de qualidade final |
| Alpha | Dá para ir do início ao fim, mesmo feio e com furos |
| Beta | Todo o conteúdo está dentro, só entram correções |
| Lançamento | Build da loja aprovado e testado em máquina limpa |

## Conferir

- A soma cabe na capacidade com folga. Refaça a conta com um script, não de cabeça.
- Toda linha diz se foi medida ou estimada.
- Os três primeiros cortes deixam o jogo ainda sendo este jogo.
- Ninguém transformou "importante" em "essencial" para não ter de escolher.

## Armadilhas

- **Prazo como desejo.** Se a conta dá 3 anos, diga 3 anos e mostre a versão que cabe em 1.
- **Protótipo que vira produto.** Decida por escrito se o código fica.
- **Mais conteúdo para esconder loop fraco.** Volte para `gd-loop-mecanicas`.

## Depois

`jogo-arquitetura` e `jogo-entregas`, que quebra o plano em tarefas. Parceiras: `game-docs`, `game-jam`.
