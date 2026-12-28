# Estado do upscaling em 28/12/2026

## Conteúdo
- Resumo por tecnologia
- Na Unity
- Na Unreal
- No Linux
- Fontes

## Resumo por tecnologia

| Tecnologia | Versão | Placas | API | Geração de quadros |
|---|---|---|---|---|
| **DLSS** | 4.5 | Super Resolution em toda RTX | DirectX 11 e 12; Vulkan com ressalvas | Série 40: um quadro. Série 50: vários, até 6 vezes |
| **DLSS 5** | Lançada em 03/09/2026 | Só RTX 50 | Streamline | Não se aplica: é renderização neural |
| **FSR** | Upscaling 4.1.2, SDK 2.4 (out/2026) | Com IA: RX 6000 ou mais nova e alguns Ryzen. Outras: FSR 3.1.6 | DirectX 12 e Vulkan 1.2 | 4.0.2 com IA na RX 9000; alternativa analítica nas outras |
| **XeSS** | 3 | Qualquer placa com Shader Model 6.4 | Upscaling em várias; quadros só em DirectX 12 no Windows | Vários quadros em placa Intel |
| **TSR** | Da Unreal | Qualquer | Todas da engine | Não |
| **STP** | Da Unity | Shader Model 5 | Todas da engine | Não |
| **MetalFX** | Da Apple | Mac e iPhone | Metal | Ver Apple |

A API do FSR escolhe sozinha: IA na placa que aceita, versão analítica nas outras. Um código só atende as duas.

O DLSS e a redução de latência da NVIDIA entram pelo **Streamline**. Para geração de quadros ele pede profundidade, vetores de movimento, a cor **sem** interface e a interface separada.

O XeSS só gera quadros com o XeLL integrado.

## Na Unity

| Técnica | URP na 6.3 | URP na 6.7 | HDRP na 6.7 |
|---|---|---|---|
| STP | Sim | Sim | Sim |
| FSR 1 | Sim | Sim | Sim |
| FSR 2, 3 e 4 | Não | Sim, com o pacote embutido da AMD | Sim |
| DLSS 4 Super Resolution | Não | Sim, com o pacote embutido da NVIDIA | Sim |
| MetalFX | Ver versão | Sim, com o pacote embutido | Sim, no macOS |

- Na 6.7, a lista **Upscaler Priority** substitui o antigo Upscaling Filter.
- STP não funciona com resolução dinâmica na URP.
- XeSS e geração de quadros não aparecem na tabela oficial da 6.7: dependem de plugin de terceiros.
- Alguns upscalers da URP reconstroem só a cor. Se precisa do canal alfa, veja a página de upscaling.

## Na Unreal

- **TSR** já vem e roda em qualquer placa.
- **DLSS 4.5**: plugin da NVIDIA, com Super Resolution, Ray Reconstruction, geração de quadros e Reflex.
- **DLSS 5**: a NVIDIA anuncia integração por Streamline e por plugin da UE5, mas desenvolvedores ainda pediam acesso público ao plugin em setembro. Confira antes de prometer.
- **FSR**: plugin 4.1.2 para UE **5.3 a 5.8**, em DirectX 12. A 5.9 não estava na lista da AMD.
- **XeSS**: plugin da Intel. Confira a versão da engine.

## No Linux

- O SDK do DLSS inclui biblioteca para Linux, mas o plugin da Unreal para Linux é tema recorrente de dúvida no fórum: teste antes de contar com ele.
- XeSS tem só binário de Windows.
- FSR 4 tem paridade em Vulkan desde o SDK 2.4, distribuído como bibliotecas assinadas. Confirme o uso em executável nativo de Linux.
- Um jogo de Windows rodando por Proton segue outro caminho e pode ter mais opções do que o nativo.
- Mais seguro no nativo: TSR ou STP.

## Fontes
- Unity 6.7: https://docs.unity.com/en-us/engine/6000.7/manual/cameras/resolution-scale/introduction
- FSR: https://gpuopen.com/amd-fsr-sdk/ e https://gpuopen.com/learn/ue-fsr/
- DLSS 4.5: https://developer.nvidia.com/blog/whats-new-for-game-developers-in-nvidia-rtx-dlss-4-5-for-ue5-and-multilingual-ai-characters/
- Streamline: https://developer.nvidia.com/rtx/streamline/get-started
- DLSS 5: https://www.nvidia.com/en-us/geforce/news/dlss-5-3d-guided-neural-rendering/
- XeSS 3: https://www.intel.com/content/www/us/en/developer/topic-technology/gamedev/xess.html e https://phoronix.com/news/intel-xess-3-sdk-github
- As escalas por modo, o piso de 60 quadros e a tabela de defeitos vêm de conhecimento geral da área: confirme no guia de cada SDK.
