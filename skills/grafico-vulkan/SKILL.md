---
name: grafico-vulkan
description: Usa Vulkan em jogo Unity ou Unreal para Linux, Android, Steam Deck e Windows, com recursos atuais (Vulkan 1.4, descriptor heap, ray tracing), validação, perfis de placa e escolha entre build nativo e Proton. Use quando falarem em Vulkan, Linux, Steam Deck, Proton, Android, SPIR-V, validation layers, VK_ERROR_DEVICE_LOST ou RenderDoc. Não use para DirectX (grafico-directx12), upscalers (grafico-upscaling) nem para gerar o build (parceiras unity-build-pipeline, unreal-packaging).
---

# Vulkan

**Objetivo único:** fazer o jogo rodar bem em Vulkan nas plataformas que você promete, sobretudo Linux e Android.

## Antes de mexer, pesquise

1. **Como funciona:** `references/estado.md` (retrato de 28/12/2026) e as notas da sua versão da engine.
2. **Como é aplicado:** o recurso existe na engine **em Vulkan**? Muitos chegam antes no DirectX.
3. **O que se espera:** quais aparelhos? Steam Deck, Linux de mesa e Android são três jogos diferentes em desempenho.

## Primeira decisão: Linux nativo ou Proton?

| | Build nativo com Vulkan | Build de Windows por Proton |
|---|---|---|
| Trabalho | Um build a mais para testar e manter | Quase nenhum |
| Desempenho | Depende da engine | Costuma ser próximo |
| DLSS, FSR, DirectX 12 | Menos opções | Mais opções, traduzidas |
| Serve para | Quem desenvolve no Linux ou faz disso um diferencial | Equipe pequena com foco no Windows |

Para uma pessoa só, o caminho mais barato costuma ser: **desenvolver onde preferir, vender o build de Windows e testar no Proton**. Nativo entra se houver tempo para testar os dois. Meça no seu jogo antes de decidir.

## Ligar

**Unity**
1. *Project Settings > Player*: na plataforma, desligue **Auto Graphics API** e ponha **Vulkan** no topo. No Android novo, já é o padrão.
2. Aqueça os estados com `GraphicsStateCollection`, gravados **em Vulkan**.
3. No Android, use o filtro de aparelhos para mandar GPU problemática para o OpenGL ES.

**Unreal**
1. *Project Settings > Platforms > Linux*: Vulkan com **SM6**. Sem SM6, o ray tracing em Vulkan é desligado, e o log avisa.
2. PSO Precaching ligado. Cache gravado em DirectX 12 **não** serve aqui: grave outro.
3. Para testar no Windows: abra com `-vulkan`.

## Recursos novos

| Recurso | Para quem |
|---|---|
| Vulkan 1.4 como base | Alvo de PC atual |
| Descriptor heap | Quem escreve renderizador próprio; na engine, espere ela adotar |
| Reordenação de raios e opacity micromap | Ray tracing próprio |
| Host image copy, variable rate shading | Exigidos no Roadmap 2026, que mira aparelhos médios e altos |

Em Unity e Unreal, a engine decide a maior parte. O seu trabalho é versão, validação e teste em aparelho.

## Android

- GPU em blocos (tiles): evite ler de volta o que acabou de desenhar, e junte os passes.
- Teste em **dois** fabricantes de GPU no mínimo (Adreno e Mali). O defeito costuma aparecer só em um.
- Meça depois de 15 minutos. O aparelho esquenta e reduz a velocidade.
- Tenha lista de aparelhos com problema e um plano para eles.

## Diagnóstico

1. **Camadas de validação** (Vulkan SDK) ligadas durante o desenvolvimento. Resolva os erros mesmo quando a imagem parece certa: em outra placa ela não estará.
2. **`vulkaninfo`**: versão, extensões e driver da máquina. Peça a saída a quem relata defeito.
3. **RenderDoc**: captura de um quadro, em Linux e Windows.
4. **`VK_ERROR_DEVICE_LOST`**: a GPU parou. Tire recursos pela metade até achar (ray tracing, computação assíncrona, um efeito), teste outro driver e procure o erro com a versão exata da engine: há relatos ligados a versões específicas da Unreal no Linux.
5. No Linux, anote distribuição, driver (Mesa ou proprietário, com versão) e sessão (X11 ou Wayland).

## Conferir

- Do início ao fim no aparelho real mais fraco que você promete.
- Sem erro nas camadas de validação em uma partida completa.
- Primeira execução sem cache de shader.
- Alt+Tab, troca de resolução e dois monitores, em X11 e Wayland.
- No Steam Deck: 1280×800, texto legível, controle sem mouse, consumo medido.

## Armadilhas

- **"Funciona na minha máquina" com driver novo.** Quem joga usa o da distribuição.
- **Diferença de letra maiúscula em nome de arquivo.** Funciona no Windows e falha no Linux.
- **Prometer Linux nativo sem testar cada atualização.** Um build quebrado gera mais reclamação do que não ter.

## Skills para usar junto

`grafico-upscaling`, `jogo-ferramentas`, `performance-optimization`, `unreal-packaging`.
