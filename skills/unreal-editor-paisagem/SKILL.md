---
name: unreal-editor-paisagem
description: Cria e esculpe terreno no Unreal Editor 5 com Landscape, incluindo tamanhos válidos, camadas de edição não destrutivas, splines, patches, pintura e importação de heightmap. Use quando falarem em Landscape, terreno na Unreal, heightmap, Edit Layers, Landscape Spline, estrada no terreno, pintar grama e rocha ou Mesh Terrain. Não use para espalhar objetos por regra (unreal-editor-pcg) nem para streaming do mapa (unreal-editor-mundo).
---

# Terreno na Unreal com Landscape

**Objetivo único:** fazer um terreno que conduz o jogador e continua editável até o fim da produção.

## Antes de mexer, pesquise

1. **Versão** no `.uproject`. Leia as páginas de Landscape dessa versão.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`, com a tabela de tamanhos.
3. **O que se espera:** planta em `docs/design/niveis/` e referências de relevo real.

## Passos

1. **Escolha o tamanho antes.** Só algumas dimensões são válidas. Na escala padrão, cada quadrado tem 1 m, então 1009 dá cerca de 1 km. Comece pelo menor que atende.
2. **Crie:** modo **Landscape**, aba **Manage**, **New**. Preencha seções, componentes e escala pela tabela.
3. **Monte as camadas de edição** (já vêm ligadas em Landscape novo). Uma por tipo de decisão:
   - `Base`: massas grandes.
   - `Detalhe`: relevo fino.
   - `Pintura`: texturas.
   - Camada de **Splines**: estradas e rios.
   - Camada de **Patches**: platôs de construção.

   Tranque a que não está usando.
4. **Esculpa do grande para o pequeno** e **jogue a cada etapa** com o personagem real.
5. **Estradas por spline**, não à mão: ao mover a estrada, o terreno se ajusta sozinho.
6. **Pinte com poucas camadas**, cada uma com uma mensagem. Deixe inclinação e altura decidirem rocha e neve dentro do material.
7. **Vegetação por último:** à mão com o modo Foliage nos lugares que contam, por regra com `unreal-editor-pcg` no resto.

## Conferir

- *Lit > Visualizers > Layer Contribution* mostra que cada camada só tem o que devia.
- Esconder a camada `Detalhe` ainda deixa um terreno jogável.
- O personagem não escorrega nem trava no caminho crítico.
- O próximo objetivo é visível dos pontos altos.
- Desempenho medido no pior ponto de vista.

## Armadilhas

- **Limite padrão de 8 camadas** por Landscape, ajustável em Project Settings, Landscape. Planeje o uso.
- **Collapse All Layers é destrutivo** e remove os Blueprint Brushes. Copie o nível antes.
- **Apagar a camada apaga o que está nela**, inclusive brushes. Prefira esconder.
- **Camadas de Splines e Patches não aceitam pincel.** Se o pincel não funciona, veja a camada ativa.
- **Mesh Terrain é experimental.** Permite formas que Landscape não faz, mas não aposte a produção nele sem teste.
- **Heightmap com tamanho inválido** é ajustado e perde alinhamento. Exporte no tamanho da tabela, em 16 bits.

## Skills de código para usar junto

`ue-procedural-generation`, `ue-materials-rendering`, `ue-world-level-streaming`.
