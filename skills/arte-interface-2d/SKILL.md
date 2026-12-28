---
name: arte-interface-2d
description: Desenha a arte da interface de um jogo 2D, com ícones, botões, painéis que esticam sem deformar (nine-slice), barras, cursor, fonte e botões de controle. Use quando falarem em arte de HUD, ícone, botão, moldura, painel, nine-slice, 9 fatias, fonte do jogo ou cursor. Não use para decidir telas e navegação (parceira game-ui-ux) nem para programar a interface (create-ui, ue-ui-umg-slate).
---

# Arte da interface

**Objetivo único:** peças de interface legíveis, que esticam e que são do mesmo mundo do jogo.

## Antes de desenhar, pesquise

1. **Como funciona:** a lista de telas e estados já existe? Sem ela, use `game-ui-ux`.
2. **Como é aplicado:** 3 jogos do gênero. O que fica na tela o tempo todo?
3. **O que se espera:** menor tela e maior distância: celular na mão, console no sofá.

## Passos

1. **Ícones** em uma grade só (16, 24 ou 32), com o mesmo peso de linha e a mesma luz. Uma ideia por ícone. Teste a 1× e em cinza.
2. **Painel em nove fatias:** canto fixo, lado que repete, meio que preenche. Desenhe pequeno: um painel de 24×24 com cantos de 8 vira qualquer tamanho. Nada de detalhe no lado que estica.
3. **Botão com todos os estados:** normal, em foco, apertado, desligado. Foco é o mais esquecido, e no controle é o que mais importa.
4. **Barras:** moldura, fundo e preenchimento em peças separadas. Mude forma ou número junto com a cor.
5. **Fonte:** com `ã ç é õ Ü` e pontuação. Texto corrido em fonte de pixel cansa: use-a em título. Confira a licença para **jogos**.
6. **Botões de controle:** um conjunto por aparelho (teclado, Xbox, PlayStation, Switch). O pacote de Kenney é CC0. As lojas exigem mostrar o certo.
7. **Texto fica fora da imagem.** Texto desenhado não se traduz.

## Tamanhos de partida

| Onde | Texto | Alvo de toque |
|---|---|---|
| PC, 1080p | 18 px ou mais | |
| TV | 28 px ou mais | |
| Celular | 14 pt ou mais | 9 mm |
| Steam Deck | 12 px a 1280×800, no mínimo | |

O alemão ocupa perto de 30% mais: deixe folga.

## Conferir

- [ ] Painel esticado em 3 tamanhos, sem deformar canto
- [ ] Legível sobre a cena mais clara e a mais escura
- [ ] Vida, perigo e item entendidos em cinza
- [ ] Dá para saber onde está o foco sem ler
- [ ] Margem de 5% nas bordas, para TV

## Armadilhas

- **Moldura mais bonita que o jogo.** Interface fica quieta até precisar.
- **Um ícone novo para cada coisa.** Se precisa de legenda, use a palavra.

## Skills para usar junto

`game-ui-ux`, `create-ui` (Unity), `ue-ui-umg-slate` (Unreal), `arte-importar-2d`.

Os tamanhos de texto e alvo são ponto de partida comum da área. Confira as diretrizes da loja onde vai publicar.
