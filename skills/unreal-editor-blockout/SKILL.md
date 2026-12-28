---
name: unreal-editor-blockout
description: Constrói o blockout de uma fase no Unreal Editor 5 com CubeGrid e Modeling Mode, com grade, medidas em centímetros, cores por função e colisão pronta para jogar. Use quando falarem em CubeGrid, Modeling Mode, blockout, greybox, whitebox, BSP, protótipo de fase ou modelar parede e escada na Unreal. Não use para decidir o layout (gd-level-design), terreno (unreal-editor-paisagem) nem organizar o mapa grande (unreal-editor-mundo).
---

# Blockout na Unreal

**Objetivo único:** transformar a planta de `gd-level-design` em uma fase cinza jogável, com medidas certas.

## Antes de mexer, pesquise

1. **Versão:** campo `EngineAssociation` do `.uproject`. Abra a documentação dessa versão em `dev.epicgames.com/documentation/unreal-engine/`.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** métricas e lista de peças em `docs/design/niveis/`. **A unidade da Unreal é o centímetro:** 2 m na planta são 200 no editor.

## Como agir

Se o editor está ligado ao Claude pelo plugin oficial da Epic (`unreal-mcp`), execute e confira com captura. Se não, entregue o passo a passo. Salve e faça commit antes de sessões longas.

## Preparar

1. Projeto a partir do modelo mais próximo (Third Person, First Person ou Top Down), para já ter personagem e câmera.
2. Ligue o encaixe de grade no viewport. Use 100 para massas e 25 ou 10 para ajuste.
3. Deixe um manequim na cena como régua.

## Construir com CubeGrid

1. Seletor de modos, **Modeling**, categoria **Create**, **CubeGrid**.
2. Escolha a saída no painel: **Static Mesh** (padrão), **Dynamic Mesh** ou **Volume**.
3. Selecione e puxe:

   | Ação | Comando |
   |---|---|
   | Selecionar área | Clique e arraste, ou Shift + clique |
   | Puxar | **E** |
   | Empurrar | **Q** |
   | Puxar ou empurrar arrastando | Ctrl + arrastar |
   | Aumentar ou diminuir a célula | Ctrl + E, Ctrl + Q |
   | Mover a seleção uma célula | Shift + E, Shift + Q |
   | Modo de cantos (rampas) | **Z**, escolher cantos, puxar, **Z** de novo |
   | Mostrar o gizmo da grade | **R** |

4. **Accept** para criar. Uma malha por ambiente ou por conjunto, não a fase inteira em uma peça: você vai querer mover salas.
5. **Jogue já**, com o caminho crítico pronto.
6. **Refine** com PolyEdit e com as formas prontas da mesma categoria Create (Box, Stairs e outras).

## Cores por função

Crie um material mestre com cor em parâmetro e uma Material Instance por função. Use as mesmas cores em todo o projeto: cinza estático, azul interativo, vermelho quebra ou machuca, verde caminho crítico, amarelo objetivo. Some um sinal além da cor. **Text Render Actor** serve para anotar a intenção na cena.

## Entregar para a arte

1. Congele depois do playtest.
2. Exporte as malhas para FBX pelo Content Browser (*Asset Actions > Export*).
3. Troque peça por peça, mantendo pivô e medida.
4. Para conjuntos repetidos, passe a **Level Instance** (`unreal-editor-mundo`).

## Conferir

- Caminho crítico jogado do início ao fim em Play In Editor.
- Medidas iguais à tabela de métricas, em centímetros.
- Colisão visível no viewport (*Show > Collision*): nada invisível no caminho.
- A câmera não entra em parede nos lugares apertados.
- Uma pessoa de fora achou a saída sem ajuda.

## Armadilhas

- **Assets espalhados.** Cada Accept cria uma Static Mesh. Defina a pasta de destino no começo e nomeie na hora.
- **Colisão simples em malha com buraco.** Porta aberta em uma malha só pode ficar tampada. Use a colisão complexa como simples no blockout e refaça na arte.
- **BSP (Geometry Brushes) é o caminho antigo.** Prefira CubeGrid e Modeling Mode.
- **Célula pequena desde o início.** Comece grande; detalhe cedo trava a mudança.

## Skills de código para usar junto

`unreal-blueprints`, `ue-physics-collision`, `ue-ai-navigation`, `level-design`.
