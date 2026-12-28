# Estado do Vulkan em 28/12/2026

## O que há de novo

| Novidade | Quando | O que é |
|---|---|---|
| `VK_EXT_descriptor_heap` | 1.4.340, jan/2026 | Substitui o modelo antigo de descriptor sets. Ajuda também a tradução de DirectX 12 no Proton |
| Roadmap 2026 | jan/2026 | Lista de recursos obrigatórios para aparelhos médios e altos: variable rate shading, host image copies, derivadas em computação e outros |
| `VK_KHR_opacity_micromap` | 1.4.351, mai/2026 | Folhagem e recorte mais baratos em ray tracing |
| `VK_EXT_ray_tracing_invocation_reorder` | 2026 | Reordenação de raios deixou de ser só da NVIDIA |
| KosmicKrisp | conforme com a 1.4 em set/2026 | Driver Vulkan para Apple silicon, feito sobre a Mesa |

A Khronos publica o Vulkan SDK (LunarG) com suporte ao descriptor heap desde a 1.4.341.

## Na Unity
- Suporta Vulkan em Android, Linux, Embedded Linux e Windows. No Android é o padrão em projeto novo.
- XR com Vulkan em Windows e Android.
- `GraphicsStateCollection` funciona em Vulkan.

## Na Unreal
- Linux usa Vulkan. Ray tracing pede SM6: sem ele, o log mostra que foi desligado.
- Ray tracing em Vulkan entrou como experimental na 5.4. Confira o estado na sua versão.
- Cache de PSO não é compartilhado entre DirectX 12 e Vulkan.
- Há relatos no fórum de queda com `VK_ERROR_DEVICE_LOST` na 5.8 em Linux com NVIDIA. Procure pela sua combinação antes de atualizar a engine.

## Equivalência com DirectX 12

| Ideia | DirectX 12 | Vulkan |
|---|---|---|
| Estado pronto | PSO | Pipeline |
| Shader compilado | DXIL | SPIR-V |
| Reordenar raios | Shader Execution Reordering | Invocation reorder |
| Folhagem em raios | Opacity Micromaps | Opacity micromap |
| Descritores diretos | Descriptor heap | `VK_EXT_descriptor_heap` |
| Depurador principal | PIX | RenderDoc |

## Fontes
- https://phoronix.com/news/vulkan-1.4.340-descriptor-heap
- https://phoronix.com/news/vulkan-roadmap-2026
- https://www.igorslab.de/en/vulkan-1-4-351-opacity-micromaps-ray-tracing/
- https://www.vulkan.org/
- https://docs.unity3d.com/Manual/vulkan.html
- https://dev.epicgames.com/documentation/unreal-engine/manually-creating-bundled-pso-caches-in-unreal-engine
- https://forums.unrealengine.com/t/ue-5-8-release-instant-vulkan-crash-vk-error-device-lost-on-linux-with-rtx-3090-ti-nvidia-driver/2729632/9
- A comparação entre nativo e Proton, as dicas de Android e os testes de Linux são orientação geral: meça no seu jogo.
