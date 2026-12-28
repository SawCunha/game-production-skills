# Estado da VR em 28/12/2026

## Pacotes da Unity 6.7
OpenXR 1.18, XR Interaction Toolkit 3.7, XR Hands 1.10, Android XR 1.4. O pacote Oculus é obsoleto desde a 6.5. A Meta recomenda o caminho OpenXR em projeto novo na Unity 6. O manual de Unity dentro das skills da Meta ainda cita o carregador antigo: siga a documentação.

## Unreal
- O VR Template usa OpenXR e lista Quest, Rift S, Index, Vive e Samsung Galaxy XR. OpenXR na Unreal atende só headset.
- O suporte a Android XR foi anunciado pelo Google como prévia, mirando a 5.6.1. Confira na 5.8 e na 5.9.
- O guia de Quest das skills da Meta fala em "UE 5.3+" e em Marketplace: está datado. Use os ajustes, confirme os nomes.

## Lojas

| Loja | O que pesa |
|---|---|
| **Meta Horizon Store** | Mínimo de 60 quadros renderizados, com tela a 72 Hz ou mais. ARM64, política de privacidade, 5 capturas reais. Revisão de 1 a 2 semanas. Fica com 30%, salvo acordo |
| **Steam Frame Verified** | 72 quadros a 1728×1728, botões do Frame na tela, tudo acessível na configuração padrão, rodando no próprio aparelho |
| **Android XR** | Menos de 11,1 ms a 90 Hz ou 13,8 ms a 72 Hz. Jogável só com as mãos. Alvo de 48dp ou mais |

Cadastro e prazo da Steam: `loja-steam`.

## Aparelhos
Quest 2, 3, 3S e Pro; Meta VR Glasses, sem controles e com campo de visão menor; Steam Frame; Samsung Galaxy XR; Vision Pro; headsets de PC. Não conferimos venda no Brasil.

## Fontes
- Pacotes: https://docs.unity.com/en-us/engine/6000.7/manual/xr/support/support-packages.md
- Meta e OpenXR: https://developers.meta.com/horizon/documentation/unity/unity-xr-plugin/
- Requisito de desempenho: https://developers.meta.com/vr/resources/vrc-quest-performance-1/
- Steam Frame: https://partner.steamgames.com/doc/steamhardware/steamframe/compat
- Android XR: https://developer.android.com/docs/quality-guidelines/android-xr/immersive
- VR Template: https://dev.epicgames.com/documentation/en-us/unreal-engine/vr-template-in-unreal-engine
- Conforto, revisão e ajustes de Quest: https://github.com/meta-quest/agentic-tools
- Sessão de 10 a 15 minutos, conselhos de playtest e o alvo "um aparelho primeiro" são orientação deste conjunto.
