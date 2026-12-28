---
name: gd-narrativa
description: Liga a história de um jogo ao que o jogador faz, com premissa, estrutura, canais, narrativa ambiental e escolhas com consequência. Use quando falarem em história do jogo, lore, enredo, missão, narrativa ambiental, escolhas e finais, falas ou "a história não combina com o jogo". Não use para criar o enredo do zero (gd-historia), programar diálogos ramificados (parceira dialogue-systems) nem para roteiro de anime ou filme.
---

# Narrativa do jogo

**Objetivo único:** contar a história pelo que o jogador faz e vê, sem brigar com o loop.

## Antes de escrever, pesquise

Leia `conceito.md`, `loop.md` e `references/pesquisa.md`. Procure:

1. **Como funciona:** como o gênero costuma contar história e quanto dela o jogador tolera sem jogar?
2. **Como é aplicado:** 1 exemplo em que a mecânica conta a história. O que o jogador faz ali?
3. **O que se espera:** o que ele deve saber, sentir e decidir no fim?

Se a história usa época, lugar ou povo real, pesquise com fonte antes de inventar.

## Passos

1. **Escreva a premissa ligada ao verbo:** "Como o jogador [verbo do loop], ele descobre que ___." Se dá para trocar o verbo sem mudar a frase, a história está solta.
2. **Procure a contradição.** Uma história de compaixão com loop de matar centenas se desmente. Mude a história, o loop, ou use o choque de propósito.
3. **Defina três fatos do mundo que mudam a jogabilidade.** O resto do lore só existe se aparecer no jogo.
4. **Escolha a estrutura:** linear, ramos que se reencontram, eixo com desvios, aberta. Ramos que não se juntam multiplicam o custo de conteúdo: faça a conta com `gd-escopo-producao`.
5. **Escolha o canal de cada informação**, do mais barato para o jogador ao mais caro: ambiente, ação, fala durante o jogo, objeto opcional, cutscene.
6. **Monte vinhetas ambientais:** quem esteve aqui, o que aconteceu, que pista ficou. O jogador junta as peças.
7. **Dê a cada personagem:** o que quer, o que esconde, como fala e que função tem na jogabilidade.
8. **Para escolhas:** mostre que há escolha, mantenha as opções defensáveis e devolva uma consequência que o jogador perceba.

## Entrega: `docs/design/narrativa.md`

```markdown
# Narrativa
Premissa: / Tema em uma pergunta: / Estrutura:
## Fatos do mundo que mudam o jogo
## Personagens
| Nome | Quer | Esconde | Jeito de falar | Função no jogo |
## Batidas da história
| Batida | Onde no jogo | O que o jogador faz | O que descobre | Canal |
## Vinhetas ambientais
| Lugar | O que aconteceu | Pistas visíveis | Leitura esperada |
## Escolhas
| Escolha | Opções | Consequência imediata | Consequência tardia |
```

## Falas

- Leia em voz alta. Corte a primeira e a última frase e veja se ainda funciona.
- Fala durante a ação: até umas 10 palavras, e nunca com informação essencial, porque o jogador está ocupado.
- Personagem não explica o que ambos já sabem.
- Escreva pensando na tradução: evite montar frase com pedaços.

## Conferir

- Dá para entender o essencial pulando todas as cutscenes.
- Cada batida diz o que o jogador *faz*.
- Nenhum fato essencial está só em item opcional.
- Todo ramo tem custo estimado.

## Armadilhas

- **Lore antes do jogo.** Vinte páginas de mundo não consertam um loop fraco.
- **Escolha falsa.** Se os dois lados levam à mesma cena, pelo menos reconheça a escolha na fala seguinte.

## Depois

Cenas: `unity-editor-timeline` ou `unreal-editor-sequencer`. Parceiras: `dialogue-systems`, `visual-novel`.
