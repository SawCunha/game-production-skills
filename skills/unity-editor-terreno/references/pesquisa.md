# Pesquisa: Terrain e Terrain Tools

Verificado em 28/12/2026 na documentação do pacote Terrain Tools 5.3.4.

## Como funciona
O Terrain guarda alturas em um heightmap, texturas em mapas de peso por camada, e árvores e detalhes em listas próprias, tudo em um asset `TerrainData`. O pacote Terrain Tools acrescenta ferramentas ao que já vem na Unity:

| Grupo | Ferramentas | Serve para |
|---|---|---|
| Sculpt | Bridge, Clone, Noise, Terrace | Ligações, repetição, variação, degraus |
| Effects | Contrast, Sharpen Peaks, Slope Flatten | Realçar ou amansar relevo |
| Erosion | Hydraulic, Thermal, Wind | Aparência natural |
| Transform | Pinch, Smudge, Twist | Ajuste de forma |

**Brush Mask Filters** decidem onde o pincel age. Os que leem o terreno: Aspect, Concavity, Height, Slope, Layer. Há também filtros de conta.

**Terrain Toolbox**: criar vários blocos, importar RAW, mudar ajustes em lote, exportar heightmap e splatmap, e ver o mapa de altitude em cores.

Bridge: segure Control e clique no início; solte e clique no fim.

## Como é aplicado
- Bloco, jogar, natureza, caminho, textura, vegetação.
- O e-book da Unity recomenda procedural para ambientes grandes e trabalho manual nos pontos em que o jogador para.

## O que se espera
- De um ponto alto, dá para apontar o próximo objetivo.
- A trilha se lê pela forma e pela falta de vegetação, não só pela textura.

## Fontes
- https://docs.unity3d.com/Packages/com.unity.terrain-tools@5.3/manual/index.html
- Skill oficial `edit-terrain`: https://github.com/Unity-Technologies/unity-agent-plugin (lista as páginas do manual por assunto)
- https://unity.com/pt/blog/games/e-book-for-level-designers
