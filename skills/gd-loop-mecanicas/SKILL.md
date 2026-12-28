---
name: gd-loop-mecanicas
description: Projeta o core loop de um jogo e as mecânicas que o sustentam, com verbos, objetivos, recompensas, decisões interessantes e a menor versão testável. Use quando falarem em core loop, gameplay loop, mecânica principal, "o que o jogador faz", "meu jogo está repetitivo", "falta profundidade" ou pedirem para especificar uma mecânica. Não use para ajustar números (gd-balanceamento), moedas (gd-economia) ou curva de desafio (gd-dificuldade).
---

# Loop e mecânicas

**Objetivo único:** definir o que o jogador faz repetidamente, por que ele repete e quais regras fazem isso acontecer.

## Antes de escrever, pesquise

Leia `docs/design/conceito.md`, se existir, e `references/pesquisa.md`. Depois procure:

1. **Como funciona:** o loop de 2 jogos vizinhos, medido em vídeo de gameplay ou guia: quantos segundos dura cada volta?
2. **Como é aplicado:** que variação eles colocam para a décima volta não ser igual à primeira?
3. **O que se espera:** em que momento o jogador decide continuar ou parar?

## Passos

1. **Escolha o verbo principal** e no máximo dois de apoio. Teste: o verbo sozinho, em cubo cinza, sustenta 5 minutos?
2. **Escreva o loop em três escalas:**
   - Segundos: ação, resposta do jogo, nova ação.
   - Minutos: objetivo, desafio, recompensa.
   - Sessões: o que muda para a próxima vez.
3. **Ligue cada volta à próxima.** A recompensa precisa abrir uma ação ou decisão nova. Recompensa que só aumenta um contador desliga o loop.
4. **Procure a decisão.** Uma escolha é interessante quando o jogador entende as opções, nenhuma é sempre a melhor e o resultado importa. Se há resposta certa óbvia, é tarefa. Se não há informação, é sorteio.
5. **Especifique cada mecânica** com a ficha abaixo, incluindo os casos estranhos.
6. **Preveja a dinâmica, inclusive a feia.** Pergunte: "se eu quisesse só ganhar, sem me divertir, o que faria?" A resposta é a estratégia chata que os jogadores vão achar.
7. **Corte até a menor versão testável:** o que dá para tirar e ainda responder à dúvida mortal?

## Entrega: `docs/design/loop.md`

Na trilha rápida da `jogo-maestro`, use a seção Loop de `docs/design/jogo.md`: a frase, as mecânicas com números e a menor versão testável.

```markdown
# Loop
**Em uma frase:** O jogador ___ para ___, o que permite ___.
## Três escalas
| Escala | Duração | Ação | Resposta | O que abre |
## Mecânicas
### [Nome]
- **Serve a:** [pilar e estética]
- **Entrada do jogador:**
- **Regra:** [com unidade: segundos, metros, pontos]
- **Resposta visível e audível:**
- **Falha:** [o que acontece e como se recupera]
- **Combina com:** [outra mecânica e o que surge]
- **Casos estranhos:** [duas ações ao mesmo tempo, alvo some no meio, recurso em zero, pausa]
- **Abuso previsto e resposta:**
## Menor versão testável
Inclui: / Não inclui: / Responde à pergunta:
```

## Diagnóstico: "está repetitivo"

| Sintoma | Causa provável | Mexa em |
|---|---|---|
| Cansa em 5 min | Verbo sem variação | Terreno, inimigo ou regra que mude o uso do verbo |
| Cansa em 1 h | Loop de minutos sem novidade | Ritmo de coisas novas, combinação entre mecânicas |
| Joga uma vez só | Nada muda entre sessões | Loop de sessão |
| Todo mundo joga igual | Opção dominante | `gd-balanceamento` |

Acrescentar mecânica é o último recurso. Uma combinação nova entre duas que já existem custa menos e aprofunda mais.

## Conferir

- O loop fecha: a última etapa alimenta a primeira.
- Toda mecânica serve a um pilar.
- Cada ficha tem falha e casos estranhos.
- Um programador implementaria sem perguntar o que acontece no caso X.

## Armadilhas

- **Degradar não é anular.** Quando um sistema perde capacidade, diga se ele piora ou para. São jogos diferentes, e a ficha precisa deixar isso explícito.
- **Mecânica por moda.** Se nenhum pilar pede, fica fora.

## Depois

Protótipo com `unity-editor-visual-scripting` ou a parceira `unreal-blueprints`, depois `gd-playtest`. Parceiras: `prototype-fast`, `game-feel` e a skill do gênero (por exemplo, `tower-defense`).
