# Pesquisa: PCG

Verificado em 28/12/2026 na documentação da UE 5.9.

## Como funciona
Dados do nível (terreno, splines, volumes) entram no grafo e viram **pontos**. Nós filtram e mudam esses pontos, e os que sobram viram malhas ou atores. O resultado aparece no viewport enquanto se edita.

| Termo | É |
|---|---|
| Ponto | Lugar com posição, limites, cor, densidade, inclinação e semente |
| Density | Valor normalmente entre 0 e 1, usado como peso e em filtros |
| Attribute | Valor extra que você cria |
| $Nome | Atributo fixo, como `$Position` |
| @Last | Último atributo escrito pelo nó anterior |
| Tag | Etiqueta de um conjunto de dados |
| Bounds | Espaço ocupado; não é colisão exata |

Dez pontos em um grupo são diferentes de dez grupos de um ponto: alguns nós agem uma vez por grupo.

Categorias da paleta que o designer mais usa: Sampler, Spatial, Density, Filter, Point Ops, Spawner, Subgraph, Debug e Control Flow.

Abas úteis no editor do grafo: Attributes (valores dos pontos), Find, Profiling, Graph Parameters. Em *Window* ficam Log e Determinism.

Um grafo pode virar **modelo** (*Graph Settings > Is Template*) para os próximos começarem dele.

Gatilhos de geração do componente: ao carregar, sob demanda e em tempo de execução.

Há ainda PCG Editor Mode, Shape Grammar (fachadas e estruturas), PCG Biome e o Procedural Vegetation Editor, cada um com página própria na documentação.

## Como é aplicado
- Exclusão da área de jogo primeiro, massa depois, detalhe por fim.
- O e-book da Unity faz a mesma recomendação para ambientes grandes: procedural no preenchimento, mão nos momentos importantes.

## O que se espera
- Mudar o traçado da trilha não gera retrabalho de vegetação.
- O artista ajusta 5 parâmetros, não 5 mil árvores.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-overview-for-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/pcg-development-guides
- Os nomes de nós da tabela de passos vêm de conhecimento geral da UE 5: confirme na paleta da sua versão.
