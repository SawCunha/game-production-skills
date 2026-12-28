---
name: unity-editor-terreno
description: Cria e esculpe terreno no Editor da Unity 6 com o sistema Terrain e o pacote Terrain Tools, com heightmap, camadas, erosão, árvores e grama a serviço da jogabilidade. Use quando falarem em Terrain, heightmap, montanha, vale, pintar textura no chão, grama, árvores, erosão ou Terrain Toolbox. Não use para prédios e interiores (unity-editor-blockout) nem para editar terreno por script (skill edit-terrain, dentro de using-unity).
---

# Terreno na Unity

**Objetivo único:** fazer um terreno que conduz o jogador e aguenta a produção, do bloco ao detalhe.

## Antes de mexer, pesquise

1. **Versão:** da Unity e de `com.unity.terrain-tools` em `Packages/manifest.json`.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** leia a planta em `docs/design/niveis/` e junte 3 fotos ou mapas de relevo do lugar.

Decida se precisa mesmo de Terrain. Jogo de mapa pequeno, visto de cima ou estilizado costuma ficar mais simples com malhas de `unity-editor-blockout`.

## Passos

1. **Defina antes de esculpir:** tamanho em metros, altura máxima e resolução do heightmap. Trocar depois reamostra ou perde o relevo.
2. **Crie:** *GameObject > 3D Object > Terrain*. Para vários blocos ou para importar heightmap, use o assistente **Create New Terrain** da **Terrain Toolbox**.
3. **Esculpa do grande para o pequeno**, no Inspector do Terrain, em *Paint Terrain*:
   1. Massas: Raise or Lower e Set Height para platôs jogáveis.
   2. Caminhos: *Sculpt > Bridge* liga dois pontos; *Sculpt > Terrace* cria degraus.
   3. Naturalidade: *Erosion > Hydraulic*, *Thermal* ou *Wind*.
   4. Limpeza: Smooth Height onde o jogador anda.
4. **Jogue a cada etapa.** Confira inclinação com o personagem real. Onde ele não deve subir, faça ficar claro pela forma.
5. **Pinte camadas:** poucas (4 é um bom começo), cada uma com uma mensagem: trilha, grama, rocha. Use **Brush Mask Filters** de *Slope* e *Height* para rocha cair na encosta sozinha.
6. **Abra cavernas** com Paint Holes e feche com malha.
7. **Vegetação por último:** árvores e detalhes com densidade alta fora do caminho e baixa nele. A clareira guia o olho.
8. **Divida mapas grandes** em Terrains vizinhos e mantenha as bordas ligadas.

## Conferir

- O caminho é legível em cinza, sem textura.
- O personagem não escorrega nem trava no caminho crítico.
- Não há emenda visível entre blocos.
- Desempenho medido no pior ponto de vista, com o Profiler, na máquina-alvo.
- O `TerrainData` está no controle de versão (é um asset separado da cena).

## Armadilhas

- **Duplicar o Terrain na cena** faz as duas cópias usarem o mesmo `TerrainData`: esculpir uma muda a outra. Duplique o asset também.
- **Erosão depois de acertar o caminho** desfaz o trabalho. Erosão antes, caminho depois.
- **Montanha como parede invisível.** Se parece dar para subir, o jogador vai tentar.
- **Grama densa** costuma ser o maior custo da cena. Reduza distância e densidade antes de culpar o relevo.

## Skills de código para usar junto

`using-unity` (edit-terrain: executa no Editor aberto), `unity-navmesh`, `procedural-gen`, `performance-optimization`.
