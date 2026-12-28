---
name: unity-editor-blockout
description: Constrói o blockout de uma fase no Editor da Unity 6 com ProBuilder, grade, cores por função e peças com medida, pronto para jogar e entregar à arte. Use quando falarem em ProBuilder, blockout, greybox, whitebox, graybox, protótipo de fase, modelar parede ou escada na Unity ou exportar para FBX. Não use para decidir o layout (gd-level-design), terreno (unity-editor-terreno) nem fases 2D em tiles (parceira unity-tilemap-2d).
---

# Blockout na Unity com ProBuilder

**Objetivo único:** transformar a planta de `gd-level-design` em uma fase cinza jogável, com medidas certas.

## Antes de mexer, pesquise

1. **Versão:** veja `com.unity.probuilder` em `Packages/manifest.json`. **Na versão 6 a janela do ProBuilder não existe mais.** Tutoriais da 5, inclusive o e-book da Unity, mostram botões que mudaram de lugar.
2. **Como funciona e como é aplicado:** `references/pesquisa.md` tem os caminhos da versão 6.
3. **O que se espera:** leia as métricas e a lista de peças em `docs/design/niveis/`. Sem métricas, meça o personagem primeiro, porque um corredor bonito com a largura errada vai para o lixo.

## Preparar

1. *Window > Package Manager*: instale ProBuilder.
2. Na página do pacote, em **Samples**, importe o suporte à **URP** ou **HDRP**. Sem ele, as cores de vértice não aparecem.
3. Ligue a grade: overlay **Grid and Snap** com **Grid Snapping**, e em **Tool Settings** a rotação em **Global**. Use a unidade do kit (por exemplo, 1 m, com 0,25 m para detalhe).
4. Ponha na cena um boneco com o tamanho do personagem. Ele fica em todas as telas como régua.

## Construir

1. **Volumes grandes primeiro:** chão e massas. Overlay **Tools > New Shape** (clique longo escolhe a forma: Cube, Stairs, Arch, Door e outras). Digite as medidas em **Shape Settings** antes de desenhar.
2. **Salas irregulares:** **New PolyShape**, desenhe o contorno e extrude.
3. **Edite:** selecione o objeto, ative o contexto **ProBuilder** no overlay Tools e alterne vértice, aresta e face com **G**. **Esc** volta ao contexto GameObject. As ações ficam no botão direito.
   - *Shift + arrastar* uma face ou aresta: extruda.
   - *Alt + U*: Insert Edge Loop, para dividir uma parede e abrir porta.
4. **Jogue já.** Com chão e caminho crítico prontos, entre em Play antes de fazer os desvios.
5. **Cores por função**, sempre as mesmas no projeto: *Tools > ProBuilder > Editors > Open Vertex Color Editor*.

   | Cor | Função |
   |---|---|
   | Cinza | Estático |
   | Azul | Interativo |
   | Vermelho | Quebra ou machuca |
   | Verde | Caminho crítico |
   | Amarelo | Objetivo ou recompensa |

   Some um sinal além da cor (forma ou texto) para quem não distingue cores.
6. **Gatilhos:** *Tools > ProBuilder > Object > Set Trigger* cria o colisor de gatilho e some no Play.
7. **Vire prefab** toda peça usada três vezes ou mais (`unity-editor-cena-prefabs`).
8. **Anote na cena:** textos flutuantes com a intenção ("aqui o jogador vê a torre").

## Entregar para a arte

1. Congele o layout depois do playtest, não antes.
2. Exporte: botão direito na Hierarchy, **Export To FBX** (pacote FBX Exporter), ou *Tools > ProBuilder > Export* para OBJ, STL, PLY e Asset.
3. Mande junto captura com medidas e a tabela de cores.
4. Mantenha o blockout desligado na cena, como referência de colisão.

## Conferir

- O caminho crítico foi jogado do início ao fim em Play.
- Portas, vãos e coberturas batem com a tabela de métricas. Meça, não olhe.
- A câmera não atravessa parede nos lugares apertados.
- Não há frestas onde o personagem cai ou prende.
- Uma pessoa de fora achou a saída sem ajuda.

## Armadilhas

- **Detalhar cedo.** Bisel e textura no blockout fazem a pessoa defender a sala em vez de mudá-la.
- **Boolean, Bezier Shape e meshes como asset são experimentais** e vêm desligados (*Preferences > ProBuilder*). Podem gerar geometria ruim. Prefira dividir a face.
- **Edge Loop para em triângulos.** Mantenha faces de quatro lados.
- **Malha reimportada** não é mais ProBuilder. Use **ProBuilderize** se precisar editar.

## Skills de código para usar junto

`using-unity` (fix-3d-physics-collisions), `unity-navmesh`, `level-design` (checagem de trava).
