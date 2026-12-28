---
name: gd-historia
description: Constrói a história de um jogo do zero, com ideia, tema, protagonista, conflito, virada, final, cenas por fase e falas curtas, no tamanho de jogo 2D pequeno. Use quando falarem em criar história, enredo, trama, personagem, vilão, roteiro do jogo, diálogo, final, ou "tenho a mecânica mas não a história". Não use para ligar história pronta a mecânica, escolhas e ambiente (gd-narrativa), nem para desenhar a fase (gd-fases-2d).
---

# Construir a história

**Objetivo único:** uma história com começo, virada e fim, dividida em cenas que cabem no jogo.

## Antes de escrever, pesquise

1. **Como funciona:** `conceito.md` e `loop.md`. O que se faz a cada minuto é a linguagem da história.
2. **Como é aplicado:** 2 jogos 2D pequenos com história lembrada. Quanto texto têm? Conte as falas de uma hora.
3. **O que se espera:** duração do jogo, e quanto tempo você tem para escrever, desenhar e traduzir.

Época, lugar ou povo real: pesquise com fonte antes de inventar.

## Quanto cabe

| Duração | História | Personagens com fala | Texto |
|---|---|---|---|
| 10 a 20 min | Uma situação e uma virada | 1 a 2 | até 300 palavras |
| 1 a 2 h | 3 atos | 3 a 5 | 1.500 a 3.000 |
| 4 a 6 h | 3 atos com histórias menores | 5 a 8 | 6.000 a 12.000 |

São pontos de partida. Cada fala será desenhada, testada e traduzida: escreva a metade do que cabe.

## Passos

1. **Uma frase:** *[Quem], que [falta ou defeito], precisa [objetivo concreto] antes que [perda], mas [o que atrapalha].* Escreva cinco e escolha.
2. **Quer e precisa.** O protagonista **quer** algo de fora e **precisa** mudar algo de dentro. A história é a distância entre os dois.
3. **Tema em pergunta**, sem resposta pronta: "vale mentir para proteger alguém?". Cada personagem responde de um jeito.
4. **Quem se opõe tem razão.** Do ponto de vista dele, ele é o herói. Se não dá para defendê-lo em uma frase, falta trabalho.
5. **O final primeiro.** Decida a última imagem e volte. Ela responde à pergunta do tema.
6. **As sete viradas:**

   | # | Virada | Pergunta |
   |---|---|---|
   | 1 | Mundo normal | O que falta, sem ninguém dizer? |
   | 2 | Quebra | O que torna impossível ficar parado? |
   | 3 | Entrada | O que se faz pela primeira vez, sem volta? |
   | 4 | Meio | Que verdade muda o objetivo? |
   | 5 | Fundo do poço | O que se perde por culpa do próprio defeito? |
   | 6 | Escolha | O que se faz agora que no começo não faria? |
   | 7 | Imagem final | O que mudou em relação à primeira? |

7. **Virada vira fase.** Cada uma acontece **jogando**. Preencha a tabela da entrega: o que se faz, vê e entende. Cena em que só se lê é candidata a corte.
8. **Falas por último**, quando as fases já existem em bloco cinza.

**Humor:** a mesma estrutura, com um personagem que leva a sério uma coisa absurda e uma situação que piora do jeito mais lógico possível. A piada boa sai da regra do jogo, não do texto.

## Contar sem parar o jogo, em 2D

- **O fundo conta:** a cidade ao longe acesa na fase 1 e apagada na 5.
- **O mesmo lugar, mudado.** Voltar ao início com outra luz diz mais que um diálogo, e custa pouca arte.
- **Pose e silhueta:** o personagem curvado depois da perda, na animação de parado.
- **Mecânica que falta:** tirar um pulo ou um amigo que ajudava.
- **Balão curto** andando, sem travar o controle.

## Falas

- Até 12 palavras por balão e 3 balões por conversa. Passou, é cena.
- Cada um fala diferente. Tape os nomes: ainda se sabe quem é?
- Ninguém explica o que ambos sabem. Ninguém diz o que sente com todas as letras.
- Leia em voz alta. Corte a primeira frase.
- Botão de avançar e de pular sempre.

## Entrega: `docs/design/historia.md`

```markdown
# História
Frase: / Pergunta do tema: / Primeira imagem: / Última imagem:
## Personagens
| Nome | Quer | Precisa | Defeito | Como fala | Função no jogo | Resposta ao tema |
## Viradas por fase
| Virada | Fase | O que se faz | O que se vê | O que se entende | Texto (palavras) |
## Cenas
### 3. [nome], fase 2
Entra sabendo: / Muda: / Sai sabendo: / Falas:
```

## Conferir

- Dá para contar a história em 30 segundos, e a pessoa pergunta "e aí?".
- Em toda cena algo muda. Se nada muda, corte.
- Quem pula todo texto ainda entende o objetivo.
- O final vem de uma escolha do protagonista, não de sorte.
- Uma pessoa que jogou conta de volta. O que ela errou é o que está confuso.

## Armadilhas

- **Começar pelo mapa e pela árvore genealógica.** Comece por uma pessoa com um problema.
- **Reviravolta que ninguém podia prever.** Plante duas pistas antes.
- **Guardar o melhor para a continuação.** Ponha neste jogo.

## Depois

`gd-narrativa` (escolhas e ambiente), `gd-fases-2d`. Parceiras: `dialogue-systems`, `visual-novel`.

Fontes em `references/pesquisa.md`.
