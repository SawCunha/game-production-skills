---
name: gd-tutorial
description: Projeta o ensino de um jogo e os primeiros minutos, fazendo o jogador aprender jogando, com poucas palavras e uma novidade por vez. Use quando falarem em tutorial, onboarding, primeira fase, primeiros 5 minutos, "ninguém entende como joga", "pulam o tutorial" ou ensinar uma mecânica nova. Não use para a curva de desafio do jogo inteiro (gd-dificuldade) nem para o desenho dos menus (parceira game-ui-ux).
---

# Tutorial e primeiros minutos

**Objetivo único:** fazer o jogador saber o que fazer, sem perceber que está sendo ensinado.

## Antes de escrever, pesquise

Leia `loop.md` e `references/pesquisa.md`. Procure:

1. **Como funciona:** o que o público já sabe de outros jogos do gênero? Isso não precisa ser ensinado.
2. **Como é aplicado:** assista aos 5 primeiros minutos de um jogo vizinho e anote o segundo em que cada coisa é ensinada.
3. **O que se espera:** em quanto tempo o jogador deve usar o verbo principal sozinho?

## Passos

1. **Liste tudo o que precisa ser sabido** e corte o que o público já sabe ou descobre sozinho.
2. **Ordene por necessidade:** ensine na hora do uso. Explicação dada 3 minutos antes já foi esquecida.
3. **Para cada item, siga quatro tempos:**
   1. *Encontra*, em lugar onde errar não custa nada.
   2. *Faz uma vez*, porque só dá para avançar fazendo.
   3. *Usa* sob pressão leve.
   4. *Combina* com algo que já sabia.
4. **Escolha o meio mais discreto que funcione**, nesta ordem: espaço (uma porta, uma luz), objeto que convida, animação, ícone, texto curto, janela que para o jogo.
5. **Limite o texto:** mire em até 8 palavras na tela. Se não couber, a mecânica pode estar complicada.
6. **Ajude só quem precisa.** A dica aparece depois de um tempo parado ou de erros repetidos, e some para quem já fez.
7. **Dê algo bom cedo.** O primeiro minuto deve ter o verbo principal e uma resposta gostosa, não história.
8. **Permita rever.** Quem volta depois de um mês precisa achar os controles.

## Entrega: `docs/design/tutorial.md`

```markdown
# Primeiros minutos
Meta: aos ___ s o jogador faz ___ sem ajuda
## Roteiro
| Tempo | O jogador vê | Faz | Aprende | Meio usado | Se travar por ___ s |
## O que não será ensinado (e por quê)
## Dicas adaptáveis
| Dica (até 8 palavras) | Aparece quando | Some quando |
```

### Exemplo

- Fraco: janela com "Bem-vindo! Use o botão esquerdo do mouse para selecionar torres e depois clique no espaço onde deseja construí-la."
- Forte: um só espaço pisca, a única torre disponível brilha, o inimigo já vem vindo devagar. Texto: "Arraste a torre até a base."

## Conferir

- Dá para passar sem ler nada? Teste com o texto desligado.
- Há só uma novidade por vez.
- Todo item essencial é *feito*, não só mostrado.
- Quem já sabe jogar passa em menos da metade do tempo.

## Armadilhas

- **Tutorial feito por último.** Ele muda o desenho das primeiras fases, então deve nascer com elas.
- **Tirar o controle do jogador** para mostrar algo. Uma vez pode; três vezes irrita.
- **Testar com quem já jogou.** Para tutorial, cada pessoa só serve uma vez. Guarde gente nova.

## Depois

`gd-level-design` monta o espaço e `gd-playtest` mede. Parceiras: `game-ui-ux`, `using-unity` (create-ui), `ue-ui-umg-slate`.
