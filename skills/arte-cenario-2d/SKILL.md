---
name: arte-cenario-2d
description: Cria tiles, autotiles, fundos em camadas com parallax e objetos de cenário 2D que se repetem sem emenda e não atrapalham a leitura do jogo. Use quando falarem em tileset, tile, autotile, terreno 2D, parallax, fundo, cenário 2D, "aparece uma linha entre os tiles" ou "o cenário está repetitivo". Não use para desenhar a fase (gd-fases-2d) nem personagem (arte-pixel, arte-pintura-2d).
---

# Cenário 2D

**Objetivo único:** um mundo que se monta com poucas peças, sem emenda, e que deixa o personagem aparecer.

## Antes de desenhar, pesquise

1. **Como funciona:** tamanho do tile, igual ao da grade da fase (`gd-fases-2d`). Mudou depois, refaz tudo.
2. **Como é aplicado:** tilesets de 2 jogos. Conte quantas peças diferentes há de verdade.
3. **O que se espera:** o que é chão, o que é parede, o que mata e o que é enfeite. Precisa dar para ver em 1 segundo.

## Comece com pouco

| Conjunto | Peças | Dá para |
|---|---|---|
| Mínimo | 1 cheio, 1 topo | Provar a fase |
| Nove pedaços | 3×3: cantos, lados, meio | Plataformas e salas |
| Mais cantos internos | 13 | Terreno com reentrância |
| 16 (por lados) | 16 | Caminhos e canos |
| 47 (por lados e cantos) | 47 | Terreno orgânico completo |

Monte uma fase com o de 13 antes de encarar o de 47.

## Passos

1. **Topo que se pisa** tem linha clara e contínua. É a peça mais importante do jogo.
2. **Miolo** quieto, com pouco contraste. Detalhe chamativo aqui vira papel de parede.
3. **Bordas** emendando: desenhe com o tile deslocado pela metade, para a emenda ficar no centro da tela.
4. **Variações** do miolo e do topo: 2 ou 3, usadas em 1 a cada 5. Quebram a grade.
5. **Enfeites soltos** por cima: tufo, pedra, rachadura, placa. Rendem mais do que tile novo.
6. **Perigo** com forma pontuda e a cor reservada, nunca só cor.
7. **Plataforma que se atravessa** tem desenho diferente da sólida.

## Fundo em camadas

| Camada | Velocidade em relação à câmera | Desenho |
|---|---|---|
| Céu | 0 a 0,1 | Quase liso |
| Longe | 0,2 a 0,3 | Silhueta clara, sem detalhe |
| Meio | 0,5 a 0,6 | Formas grandes |
| **Jogo** | 1 | Maior contraste e saturação |
| Frente | 1,2 a 1,4 | Escuro, pouco, só nas bordas |

- Quanto mais longe, mais perto da cor do céu.
- Cada camada repete na horizontal, com largura maior que a tela.
- Movimento de fundo incomoda algumas pessoas: opção de desligar.
- Em pixel art, a camada anda em pixels inteiros, senão treme.

## Conferir a emenda

```bash
uv run ../arte-importar-2d/scripts/folha.py costura tiles/grama.png --tile 32
```

O script compara a borda com o miolo de cada tile e aponta salto. É suspeita, não sentença: monte 3×3 e olhe.

**Linha fina entre tiles no jogo** quase nunca é do desenho: é filtro, espaço no atlas ou câmera em posição quebrada. Veja `arte-importar-2d`.

## Conferir

- [ ] Fase inteira montada, vista em tela cheia: a repetição some?
- [ ] Em cinza, personagem e perigos saltam
- [ ] Alguém de fora aponta onde pode pisar, sem jogar
- [ ] Colisão combina com o desenho

## Armadilhas

- **Desenhar o tileset completo antes da fase.** Metade não será usada.
- **Enfeite que parece chão.** Se não se pisa, apague um pouco.

## Skills para usar junto

`tileset` (Pixelorama), `create-tile-palette-or-rule-tiles` e `unity-tilemap-2d` (Unity).
