# Estado do DirectX 12 em 28/12/2026

## Agility SDK

É o pacote que leva o D3D12 novo junto do jogo, sem esperar atualização do Windows. A placa e o driver ainda precisam aceitar.

| Versão | Data | Novidade |
|---|---|---|
| **1.621.0** | 02/12/2026 | Shader Model 6.10; escrita direta em textura de profundidade; PSDB explícito por dispositivo |
| 1.620.1 | 28/10/2026 | Batched Async Commands; Fence Barriers Tier 1; DX Dump Files; Partial Graphics Programs |
| 1.619.0 | 26/02/2026 | Shader Model 6.9; DXR 1.2 (Shader Execution Reordering e Opacity Micromaps); long vectors |
| 1.618.1 | 25/09/2025 | Advanced Shader Delivery; State Object Database |
| 1.613.0 | 11/03/2024 | Work Graphs |

**Ainda em preview:** 1.722 (geometria em clusters e TLAS particionada para DXR, CopyDescriptors na linha do tempo da GPU, APIs de matriz de álgebra linear) e mesh nodes em work graphs. A página não diz quando a álgebra linear chega à versão final.

## Advanced Shader Delivery

A loja entrega os shaders já compilados para a placa do jogador. Em outubro de 2026 a Microsoft anunciou disponibilidade no Windows em AMD, Intel, NVIDIA e Qualcomm, pelo app Xbox, com outras lojas a caminho.

## Unity

- DirectX 12 é o padrão em projetos novos desde a 6.1.
- Só no DX12, não no DX11: ray tracing, coleção de estados gráficos, native render pass, native e split graphics jobs.
- A Unity descreve seu ray tracing no nível do DXR 1.1. Não conte com os recursos do 1.2 sem confirmar na sua versão.
- `GraphicsStateCollection` funciona em DX12, Vulkan, Metal e WebGPU. Na 6.3 ainda era experimental.

## Unreal

A documentação compara três jeitos de evitar engasgo:

| | Precaching | Bundled Cache | Advanced Shader Delivery |
|---|---|---|---|
| Trabalho | Quase nenhum | Gravar jogando | Preparar para a loja |
| Onde | RHIs compatíveis | D3D12, Vulkan, Metal, GLES | Windows, D3D12, SM6 |

Com o precaching ligado, o cache gravado muitas vezes não é necessário.

## Ferramentas
- **PIX**: captura de GPU e de tempo. Em 2026 ganhou o Shader Explorer.
- **DRED** e **DX Dump Files**: o que a GPU fazia quando caiu.

## Fontes
- https://devblogs.microsoft.com/directx/directx12agility/
- https://devblogs.microsoft.com/directx/agilitysdk-1-620-retail-and-1-722-preview/
- https://devblogs.microsoft.com/directx/category/directx/
- https://unity.com/blog/directx-12-improvements-in-unity-6
- https://docs.unity3d.com/Manual/shader-pso-introduction.html
- https://dev.epicgames.com/documentation/unreal-engine/avoiding-runtime-shader-compilation-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/pso-precaching-for-unreal-engine
- A coluna "vale a pena", os níveis e o diagnóstico são orientação deste conjunto, não texto dos fabricantes.
