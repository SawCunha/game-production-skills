---
name: gd-dificuldade
description: Desenha a curva de dificuldade e a progressão de um jogo, com picos e descansos, ondas, chefes, opções de dificuldade e ajuste dinâmico. Use quando falarem em difícil demais, fácil demais, curva de dificuldade, flow, ondas de inimigos, chefe, progressão de níveis, "todo mundo trava na fase 3" ou modos fácil e difícil. Não use para ensinar controles (gd-tutorial), layout do mapa (gd-level-design) ou preço de itens (gd-balanceamento).
---

# Dificuldade e progressão

**Objetivo único:** fazer o desafio crescer junto com a habilidade do jogador, com descansos, de modo que perder ensine e vencer satisfaça.

## Antes de escrever, pesquise

Leia `loop.md`, os CSV de balanceamento e `references/pesquisa.md`. Procure:

1. **Como funciona:** que tipo de dificuldade o gênero usa (reflexo, planejamento, memória, gestão)?
2. **Como é aplicado:** como um jogo vizinho apresenta e combina ameaças nas primeiras fases?
3. **O que se espera:** quantas tentativas o público aceita antes de desistir? Defina a meta por trecho.

## Passos

1. **Separe as duas forças:** poder do personagem (números que sobem) e habilidade do jogador (o que ele aprendeu). Se só o número sobe dos dois lados, a dificuldade não mudou.
2. **Liste as alavancas** do seu jogo: quantidade, velocidade, variedade, combinação, tempo para pensar, custo do erro, informação disponível. Mexer em vida e dano é a alavanca mais pobre: alonga sem mudar a decisão.
3. **Desenhe a curva em serra:** sobe, chega ao pico, cai para um descanso que fica acima do vale anterior. Linha reta cansa.
4. **Introduza uma ameaça por vez:** sozinha e segura, depois sob pressão, depois combinada com outra.
5. **Escreva a tabela** por fase ou onda, com uma medida de ameaça e a de poder do jogador.
6. **Projete a derrota.** Em 5 segundos o jogador precisa saber por que perdeu e voltar a jogar. Tempo de recomeço longo faz parecer mais difícil do que é.
7. **Decida as opções de dificuldade.** Diga o que cada modo muda. Prefira opções separadas (velocidade, dano recebido, tempo) a um rótulo só, porque atendem mais gente, inclusive por acessibilidade.
8. **Ajuste dinâmico só com cuidado.** Se usar, limite a faixa e não o deixe premiar quem joga mal de propósito.

## Entrega: `docs/design/dificuldade.md`

```markdown
# Dificuldade
Tipo principal: ___ | Meta: [tentativas ou % que passa] por trecho
## Curva
| Trecho | Novidade | Combinação | Ameaça | Poder do jogador | Razão | Descanso? |
## Chefes ou picos
| Pico | O que cobra | Onde foi ensinado |
## Modos
| Opção | O que muda | Faixa |
## Derrota
Como o jogador sabe a causa: / Tempo até jogar de novo:
```

**Razão** é ameaça dividida por poder. Use a mesma unidade nos dois, por exemplo vida total da onda ÷ dano que as torres causam durante a travessia. Acima de 1, o jogador perde se só repetir o que já faz. É isso que você quer nos picos, não em todo trecho.

## Diagnóstico

| O que se vê | Leitura | Tente |
|---|---|---|
| Muitos param no mesmo ponto | Parede: cobra algo não ensinado | Ensinar antes ou baixar só aquele pico |
| Perdem e não sabem por quê | Falta informação, não habilidade | Sinal antes do golpe, resumo da derrota |
| Ganham e acham chato | Falta decisão, não dano | Combinar ameaças |
| Difícil no início e fácil no fim | O poder cresce mais que a ameaça | Rever a razão por trecho |

## Conferir

- Cada pico cobra algo que já apareceu em lugar seguro.
- Nunca há duas novidades no mesmo trecho.
- A razão foi calculada, não estimada de olho.
- A meta por trecho pode ser medida em playtest.

## Armadilhas

- **O autor é o pior juiz.** Quem fez o jogo joga melhor do que qualquer comprador. Se está bom para você, está difícil para os outros.
- **Dificuldade que é falha de câmera, controle ou leitura.** Conserte isso antes de mexer em número.

## Depois

`gd-playtest` para medir. Parceira: `instrument-game-telemetry`, dentro de `using-unity`.
