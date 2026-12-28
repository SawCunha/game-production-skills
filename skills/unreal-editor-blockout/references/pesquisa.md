# Pesquisa: blockout na Unreal

Verificado em 28/12/2026.

## Como funciona
**CubeGrid** divide o espaço em células. Você escolhe faces da grade e puxa ou empurra blocos inteiros, o que mantém tudo alinhado sem esforço. O modo de cantos move só alguns vértices da célula e faz rampas. A grade pode ser girada, reposicionada pelo gizmo ou alinhada a uma malha que já existe, o que permite continuar um trabalho.

**Modeling Mode** é o conjunto de ferramentas de malha dentro do editor.

| Saída | Quando |
|---|---|
| Static Mesh | Padrão: reaproveita, exporta e troca por arte |
| Dynamic Mesh | Fica no ator, boa para experimentar |
| Volume | Gatilho, bloqueio, área |

## Como é aplicado
O processo é o mesmo do e-book da Unity, porque não depende da engine: formas simples, cor por função, nome com medida, anotação no espaço, arte só depois da aprovação.

## O que se espera
- Um ambiente novo em minutos.
- Rampas e escadas que o personagem sobe sem travar.

## Fontes
- CubeGrid: https://dev.epicgames.com/documentation/unreal-engine/cubegrid-tool-in-unreal-engine
- Processo: https://unity.com/pt/blog/games/e-book-for-level-designers
- Os atalhos e as saídas do CubeGrid foram lidos na documentação. O resto (PolyEdit, colisão complexa, exportação) vem de conhecimento geral da UE 5: confirme na versão do projeto.
