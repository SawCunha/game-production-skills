# Pesquisa: Landscape

Verificado em 28/12/2026 na documentação da UE 5.9.

## Como funciona
O Landscape é dividido em **componentes** quadrados do mesmo tamanho, a unidade de desenho, visibilidade e colisão. Cada componente tem 1 ou 4 (2×2) seções. Menos componentes maiores custam menos CPU; mais componentes menores trocam de detalhe mais depressa. A Epic recomenda no máximo 1024 componentes.

    vértices = componentes × quadrados por componente + 1
    exemplo: 8 × 126 + 1 = 1009

Tamanhos recomendados:

| Vértices | Quadrados por seção | Seções | Componentes |
|---|---|---|---|
| 8129 | 127 | 2×2 | 1024 (32×32) |
| 4033 | 63 | 2×2 | 1024 (32×32) |
| 2017 | 63 | 2×2 | 256 (16×16) |
| 1009 | 63 | 2×2 | 64 (8×8) |
| 505 | 63 | 2×2 | 16 (4×4) |
| 253 | 63 | 2×2 | 4 (2×2) |
| 127 | 63 | 2×2 | 1 |

**Altura**: com escala Z 100, vai de −256 m a 256 m. Para outra altura total:

    escala Z = altura total em cm ÷ 512
    exemplo: 1000 m = 100.000 cm → 195,3125

**Importação**: PNG 16 bits em cinza, r16 e r8. O formato .raw precisa de um JSON com o mesmo nome dizendo largura, altura e bits. Prefira 16 bits: em 8 o relevo fica em degraus.

**Edit Layers**: pilha não destrutiva. Cada camada tem opacidade própria para altura e para pintura. Opacidade negativa na altura subtrai. A ordem pode mudar arrastando.

## Como é aplicado
- Massas na base, detalhe separado, estrada e platôs em camadas próprias. É a hierarquia que a documentação sugere como exemplo.
- Mudar o mapa tarde fica barato, porque a estrada não está "queimada" no relevo.

## O que se espera
- Mover uma estrada leva minutos.
- Uma pessoa mexe no relevo e outra na pintura sem se atrapalhar.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/landscape-edit-layers-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/landscape-technical-guide-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/mesh-terrain-in-unreal-engine
