---
name: unreal-editor-pcg
description: Espalha conteúdo por regra no Unreal Editor 5 com o PCG, em grafos que geram florestas, pedras, cercas e detalhes que respeitam caminhos e áreas de jogo. Use quando falarem em PCG, Procedural Content Generation, PCG Graph, Surface Sampler, espalhar árvores, gerar cidade, floresta procedural ou spline com cerca na Unreal. Não use para esculpir relevo (unreal-editor-paisagem), gerar masmorra por algoritmo (parceira procedural-gen) nem nós em C++ (parceira ue-procedural-generation).
---

# Conteúdo por regra na Unreal com PCG

**Objetivo único:** preencher espaço seguindo regras do designer, e refazer tudo sozinho quando o mapa muda.

## Antes de mexer, pesquise

1. **Versão** no `.uproject`. O PCG muda muito entre versões: confira nomes de nós na paleta do seu editor.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** escreva as regras em português antes do grafo: "árvores no plano, longe 5 m da trilha, mais juntas perto da água".

## Passos

1. **Ligue o plugin** *Procedural Content Generation Framework*. Para amostrar Static Mesh, ligue também o *Geometry Script Interop* do PCG.
2. **Crie o grafo:** Content Browser, *Procedural > PCG > PCG Graph*.
3. **Ponha no nível** arrastando o grafo ou com um **PCG Volume**, e ligue o grafo no componente PCG.
4. **Monte na ordem: gerar, filtrar, variar, criar.**

   | Etapa | Nós típicos |
   |---|---|
   | Gerar pontos | Surface Sampler no Landscape, Spline Sampler |
   | Filtrar por terreno | Normal To Density e Density Filter para inclinação |
   | Tirar das áreas de jogo | Difference com volumes e splines da trilha |
   | Evitar sobreposição | Self Pruning |
   | Variar | Transform Points (giro, escala, posição) |
   | Criar | Static Mesh Spawner com pesos por malha |

5. **Proteja a jogabilidade primeiro.** Trilha, arena e linha de visão entram como exclusão antes de qualquer enfeite.
6. **Exponha parâmetros** no grafo (densidade, distância da trilha, malhas) para ajustar por instância sem abrir o grafo.
7. **Semente:** mude para variar e anote a escolhida. Mesma semente e mesma entrada dão o mesmo resultado.
8. **Separe em subgrafos:** árvores, pedras, grama. Um grafo gigante ninguém conserta.
9. **Escolha quando gera:** sob demanda no editor é o padrão seguro. Ao carregar ou em tempo de execução só se o jogo precisar.
10. **Mapa grande:** ligue a partição do componente, para gerar por células.

## Conferir

- Depure nó por nó: ative o modo de debug do nó e olhe os pontos. O tom mostra a densidade.
- Mova a trilha e gere de novo: ela continua limpa.
- Nada flutua nem afunda nas encostas.
- O caminho crítico segue livre, inclusive para a navegação da IA.
- Tempo de geração e quadros por segundo medidos com a densidade final.

## Armadilhas

- **Ajuste à mão some** na próxima geração. O que é à mão fica fora do PCG, com exclusão ali.
- **Bounds não são a malha.** A checagem de sobreposição usa caixas, então árvore de copa larga pode sumir demais.
- **Densidade tem dois sentidos:** quantos pontos o amostrador cria e o valor de 0 a 1 de cada ponto, usado nos filtros.
- **Regra perfeita parece falsa.** Deixe clareiras e agrupamentos; a natureza não é uniforme.
- **Ponto de interesse por regra.** Os lugares que contam história se fazem à mão.

## Skills de código para usar junto

`ue-procedural-generation`, `procedural-gen`, `ue-testing-debugging`.
