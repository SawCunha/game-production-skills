# Pesquisa: organização de mundo

Verificado em 28/12/2026 na documentação da UE 5.9.

## Como funciona
World Partition guarda o mundo em um nível só, dividido em células. Cada célula carrega quando uma **fonte de streaming** (por padrão, o jogador) chega ao alcance.

| Ajuste | Padrão | Efeito |
|---|---|---|
| Cell Size | 12.800 cm | Menor: mais células e carga mais fina |
| Loading Range | 25.600 cm | Maior: menos surpresa e mais memória |
| Is 2D | Ligado | Desligue para mundo vertical |

A Epic sugere começar com uma única partição: várias podem piorar o desempenho.

**Um arquivo por ator (OFPA)** salva cada ator separado, e por isso duas pessoas editam o mesmo nível.

**Quando um ator carrega**

| Is Spatially Loaded | Depende de |
|---|---|
| Ligado | Distância e Data Layer |
| Desligado | Só Data Layer |

**Level Instance e Packed Level Actor**

| | Level Instance | Packed Level Actor |
|---|---|---|
| Conteúdo | Qualquer ator | Só Static Mesh |
| Uso | Pontos de interesse, encontros | Prédios e decoração visual |
| Variação por cópia | Actor Filters, Property Overrides | Não |
| Carga | Conforme a célula | Como um ator só: mantenha menor que uma célula |

Edição: Alt + duplo clique na instância pelo Outliner, ou *Level > Edit*. Só uma por vez. Shift + L solta a restrição de seleção.

Dica da documentação: monte cada instância em um nível só de editor, com a luz do projeto.

## Comandos úteis
- `wp.Runtime.ToggleDrawRuntimeHash2D` e `3D`: células
- `wp.Runtime.ToggleDrawStreamingSources`: fontes
- `wp.Runtime.ToggleDrawStreamingPerfs`: desempenho
- `wp.Runtime.HLOD 0`: esconde HLOD

## Como é aplicado
A Epic usou Level Instances em casas e pontos de interesse e Packed Level Actors em prédios feitos à mão na demonstração City Sample.

## O que se espera
- Abrir o mapa leva segundos, porque só a sua região carrega.
- O jogador nunca vê o mundo se montando.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/level-instancing-in-unreal-engine
