# Estado da RA e da realidade mista em 28/12/2026

- **AR Foundation 6.6** na Unity 6.7 e na 7000.0. Provedores: ARCore, ARKit, visionOS, OpenXR Meta (Quest) e OpenXR Android XR. Nem todo recurso existe em todos: veja a tabela.
- **XR Simulation** testa no editor sessão, movimento, câmera, planos, imagens, âncoras e oclusão. Rosto e corpo, não, na versão conferida.
- **ARCore**: *Required* esconde o jogo de aparelho sem suporte; *Optional* instala em todos e não traz o serviço junto. Os dois precisam conferir o suporte ao rodar.
- **Unreal**: a documentação mantém o modelo de RA para celular com ARKit e ARCore, separado do OpenXR. A tabela de aparelhos dela é antiga (cita ARKit 4). Faça um teste de um dia no seu celular antes de escolher a Unreal para RA.
- **Vision Pro**: imersivo na Unity pede PolySpatial e plano Pro, Enterprise ou Industry.
- **Câmera do Quest**: só Quest 3 e 3S, com permissão, e não funciona no simulador.
- **Android XR**: com passthrough acima de metade, mantenha o centro da visão livre de objeto opaco grande.

## Fontes
- https://docs.unity.com/en-us/engine/6000.7/manual/xr/support/aroverview.md
- https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.1/manual/xr-simulation/simulation-overview.html
- https://developers.google.com/ar/develop/unity-arf/enable-arcore
- https://developers.google.com/ar/develop/privacy-requirements
- https://dev.epicgames.com/documentation/en-us/unreal-engine/developing-for-handheld-augmented-reality-experiences-in-unreal-engine
- https://dev.epicgames.com/documentation/en-us/unreal-engine/supported-xr-devices-in-unreal-engine
- https://developer.android.com/docs/quality-guidelines/android-xr/immersive
- https://github.com/meta-quest/agentic-tools
- Tempos de sessão, 30 segundos até o primeiro objeto, 30 quadros e a lista de lugares são orientação deste conjunto. As regras de câmera da Apple vêm de conhecimento geral: confira na loja.
