---
name: grafico-directx12
description: Usa DirectX 12 em jogo Unity ou Unreal no Windows, com os recursos atuais (Agility SDK, Shader Model 6.9 e 6.10, DXR 1.2, work graphs, entrega de shaders pronta), fim de engasgo de shader e diagnóstico. Use quando falarem em DirectX 12, DX12, D3D12, DXR, ray tracing, Agility SDK, Shader Model, PSO, "engasga na primeira vez", PIX ou device removed. Não use para Linux ou Android (grafico-vulkan), DLSS e FSR (grafico-upscaling) nem para iluminar a cena (skills de iluminação).
---

# DirectX 12

**Objetivo único:** decidir que recursos do DirectX 12 valem a pena neste jogo, ligar pelo caminho da engine e provar que funcionam na placa de quem joga.

## Antes de mexer, pesquise

1. **Como funciona:** leia `references/estado.md` (retrato de 28/12/2026) e a página do Agility SDK. Sai versão nova a cada poucas semanas.
2. **Como é aplicado:** a sua engine **expõe** o recurso? Existir no DirectX não quer dizer existir na Unity ou na Unreal.
3. **O que se espera:** qual placa mínima você promete?

## A pergunta que evita trabalho perdido

| Nível | O que é | Quem deve usar |
|---|---|---|
| **1. Marcar uma opção** | A engine já faz | Todo jogo |
| **2. Shader ou plugin** | Alcançável sem mexer na engine | Quem tem um problema medido |
| **3. Mudar a engine** | Código próprio de renderização | Quase nunca em equipe pequena |

Comece no 1. A maior parte do ganho está nele. O 3 só com medida que prove a falta e tempo de manutenção reservado.

## Nível 1 na Unity

1. *Project Settings > Player > Other Settings*: desligue **Auto Graphics API for Windows** e ponha **Direct3D12** no topo. Projetos novos desde a 6.1 já vêm assim.
2. **Graphics Jobs** em modo **Split**, que alivia a linha principal.
3. **Fim do engasgo:** grave os estados usados com a `GraphicsStateCollection` (Begin Trace, jogar, End Trace, salvar) e aqueça na tela de carregamento. Shader de computação fica de fora.
4. Mantenha o Direct3D11 na lista só se você testa nele. Com os dois, a Unity pode compilar dois conjuntos de shaders.

## Nível 1 na Unreal

1. *Project Settings > Platforms > Windows*: Default RHI em **DirectX 12** e formato **SM6**. Nanite, Lumen por hardware e MegaLights dependem disso.
2. **Fim do engasgo:** PSO Precaching já vem ligado. Mantenha uma tela de carregamento enquanto `FShaderPipelineCache::NumPrecompilesRemaining()` não zera.
3. Sobrou engasgo? Acrescente o **Bundled PSO Cache**, gravado jogando o build. O cache do DirectX 12 não serve no Vulkan.
4. **Advanced Shader Delivery**: os shaders chegam prontos pela loja. Só Windows, D3D12 e SM6. Veja se a sua loja participa.

## Recursos novos: valem a pena?

| Recurso | Ganha quando | Não vale se |
|---|---|---|
| Shader Execution Reordering | Traçado de raios com materiais muito variados | Você não usa ray tracing |
| Opacity Micromaps | Folhagem e grade em ray tracing | Cena sem recorte transparente |
| Work Graphs | A GPU decide o próprio trabalho em sistemas grandes | Não há gargalo medido na CPU |
| Mesh Shaders | Geometria densa própria | Você usa Nanite, que já resolve |
| Variable Rate Shading | GPU no limite em tela grande ou VR | O upscaling já resolveu |
| DirectStorage | Mundo aberto carregando sem parar | Fase cabe na memória |
| Shader Model 6.10 | Pesquisa e técnica própria | Jogo que sai em breve |

Ter o recurso na API não é ter **aceleração** na placa. Consulte o suporte ao iniciar e tenha caminho alternativo **testado**.

## Ray tracing

1. Defina o que ele resolve no jogo: reflexo que mostra o inimigo, sombra que orienta. "Fica bonito" custa caro.
2. Comece por **uma** coisa (reflexo ou sombra), com distância limitada.
3. Objetos fora da tela contam no custo. Use malha simples para o raio.
4. Sempre opcional no menu.

## Diagnóstico

| Sintoma | Vá em |
|---|---|
| Engasga na primeira vez que algo aparece | PSO. Apague o cache do driver antes de testar, senão o teste mente |
| Tela congela e fecha (device removed) | Dados do DRED, DX Dump Files, driver atualizado |
| GPU no limite | Captura no **PIX**, ordenada por custo |
| CPU no limite com GPU folgada | Chamadas de desenho e sincronização, não resolução |
| Só falha em uma marca | Camada de depuração do D3D12 e validação na GPU |

## Conferir

- Primeira execução em máquina sem cache, sem engasgo visível.
- Uma placa de cada marca que você promete, com driver atual e um mais velho.
- O jogo abre e avisa com clareza quando a placa não tem o mínimo.
- Agility SDK **retail** no build. Preview é para experimento.

## Armadilhas

- **Trocar DX11 por DX12 e esperar velocidade.** Sem jobs e sem aquecer PSO, pode piorar. Meça antes e depois.
- **Desenvolver no Linux e nunca testar DX12.** O editor nativo usa Vulkan. Reserve uma máquina Windows antes do beta.
- **Seguir o anúncio, não a tabela de suporte.** O que é novo hoje chega à maioria dos jogadores anos depois.

## Skills para usar junto

`grafico-upscaling`, `performance-optimization`, `ue-materials-rendering`, `using-unity` (analyze-profiler-captures, validate-urp-render-graph-renderer-feature).
