---
name: arte-direcao-2d
description: Define a direção de arte de um jogo 2D em uma página, com estilo, paleta, tamanho de sprite, contorno, luz, vista e lista de peças com prazo, e registra a licença de cada uma. Use quando falarem em estilo visual, direção de arte, paleta, guia de estilo, resolução do jogo, "cada desenho parece de um jogo", lista de assets ou placeholder. Não use para desenhar (arte-pixel, arte-pintura-2d) nem para escolher programa (arte-ferramentas-2d).
---

# Direção de arte 2D

**Objetivo único:** decidir, antes de desenhar, as regras que fazem todas as peças parecerem do mesmo jogo.

## Antes de decidir, pesquise

1. **Como funciona:** leia `conceito.md` ou `jogo.md`. A arte serve à experiência, não o contrário.
2. **Como é aplicado:** 5 jogos com a sensação desejada, fora do óbvio. O que se repete: contorno, cor, proporção?
3. **O que se espera:** quem desenha, com que prática e quantas horas por semana?

## Escolha o estilo pelo que dá para terminar

| Estilo | Custo por quadro | Melhor para | Cuidado |
|---|---|---|---|
| Pixel art 16×16 | Baixo | Protótipo, muitos bichos e itens | Pouco detalhe: a silhueta faz tudo |
| Pixel art 32×32 | Médio | A maioria dos jogos de uma pessoa | Animação já pesa |
| Pixel art 64×64 ou mais | Alto | Poucos personagens com muita expressão | Cada quadro vira uma pintura |
| Formas simples, vetor | Baixo | Humor, quebra-cabeça, interface | Sem cuidado, parece aplicativo |
| Pintura à mão | Alto | Clima, cenário parado | Animar é caro: use recorte com ossos |

Faça o **teste de um dia**: um personagem, um inimigo e um pedaço de cenário **no estilo**, dentro da engine, com o jogo rodando. Gostou e coube no dia? Multiplique pela lista e veja se cabe no prazo. Só então decida.

## As regras a travar

1. **Resolução interna** do jogo e tamanho do personagem. Em pixel art, a tela é múltiplo inteiro: 320×180 cabe exato em 720p, 1080p, 1440p e 4K. 640×360 também.
2. **Pixels por unidade:** um valor só para tudo. Sprite de uma escala com sprite de outra é o defeito que mais entrega amadorismo.
3. **Vista:** lado, cima, três quartos ou isométrica. Mudar depois é refazer tudo.
4. **Paleta:** de 16 a 32 cores para o jogo. Escolha uma pronta (Lospec tem centenas) e ajuste. Reserve uma cor **só** para perigo e outra **só** para o que se pega.
5. **Contorno:** nenhum, preto, ou da cor mais escura da peça. Um só para personagens.
6. **Luz:** de onde vem, sempre a mesma.
7. **Separação:** personagem mais contrastado que o cenário. Fundo mais claro ou mais apagado.

## Os três testes

- **Silhueta:** pinte tudo de preto. Ainda dá para saber quem é quem?
- **Cinza:** tire a cor. O personagem salta do fundo?
- **Tamanho real:** a 1 metro da tela, ou no celular, dá para ler?

Cor nunca é o único aviso: some forma ou ícone, para quem não distingue cores.

## Lista de peças

Conte **quadros**, não peças. Um inimigo com parado (4), andar (6), ataque (6) e morte (5) são 21 desenhos.

```markdown
| Peça | Tamanho | Animações e quadros | Prioridade | Estado | Autor e licença | Horas |
```

Comece com **retângulo colorido no tamanho certo**. O jogo se prova sem arte. Desenhar antes do protótipo é jogar desenho fora.

## Origem e licença

Toda peça que não é sua entra na lista com autor, endereço, licença e data. CC0 pode tudo; CC-BY exige crédito; NC **não** serve para jogo vendido; "grátis" sem licença escrita não serve. Fonte e som também.

**IA generativa:** este conjunto desenha com programas, não com gerador de imagem. Se você decidir usar um, isso é decisão sua, muda a direção de arte e precisa ser declarado na loja (`loja-steam`). Pergunte antes, nunca no meio.

## Entrega: `docs/design/arte.md`

```markdown
# Arte
Sensação em três palavras: / Referências e o que tirar de cada:
Vista: / Resolução interna: / Pixels por unidade: / Personagem:
Paleta: [arquivo .gpl ou .hex] / Cor de perigo: / Cor de item:
Contorno: / Luz: / Fundo contra personagem:
Nunca:
## Peças
## Origem e licença
```

## Conferir

- Duas peças feitas em dias diferentes parecem do mesmo jogo.
- As horas da lista cabem no `escopo.md`. Não couberam? Corte quadro, depois peça, e só por último troque o estilo.

## Armadilhas

- **Escolher o estilo que se admira**, e não o que se consegue repetir cem vezes.
- **Misturar pacotes prontos** sem repintar para a mesma paleta.

## Depois

`arte-ferramentas-2d`, `arte-pixel` ou `arte-pintura-2d`.
