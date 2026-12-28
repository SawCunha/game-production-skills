# Pesquisa: iluminação na Unity 6

Verificado em 28/12/2026 nas novidades da 6.7 (6000.7).

## O que mudou na 6.7 LTS
- **GTAO** virou a oclusão ambiente padrão. SSAO continua, agora ajustado por Volume.
- **Surface Cache GI** (URP): luz indireta difusa em tempo real, sem baked. Pede um Renderer Feature e um Volume override próprios. É recurso novo: teste na máquina-alvo antes de apostar o jogo nele.
- **Screen Space Reflections** na URP, por Renderer Feature mais Volume.
- **Exposição fixa** por Volume, depois de ligar Use Exposure nos ajustes de Graphics.
- **AgX** como opção de Tonemapping, ao lado de Neutral e ACES.
- **Light Falloff Mode** Quadratic ajuda quem migra do Built-in.
- **Static Batching** vem desligado em projetos novos URP e HDRP.
- **Obsoletos:** Enlighten Realtime GI e Occlusion Culling baked.

Projeto em 6.3 LTS não tem esses recursos. Não os recomende sem checar a versão.

## Como funciona
| Modo da luz | Direta | Indireta | Custo |
|---|---|---|---|
| Realtime | A cada quadro | Só com GI em tempo real | GPU |
| Mixed | A cada quadro | Baked | Médio |
| Baked | No lightmap | No lightmap | Memória e tempo de geração |

Objeto que se move não recebe lightmap: a luz indireta dele vem de sondas. **Adaptive Probe Volumes** distribui sondas sozinho; o Light Probe Group é manual.

## Como é aplicado
| Clima | Luz principal | Contraste | Extra |
|---|---|---|---|
| Acolhedor | Quente, macia | Baixo | Neblina leve da cor da paleta |
| Tenso | Fria, dura, de lado | Alto | Áreas escuras com saída clara |
| Pós-apocalíptico | Quente e empoeirada, ou nublada | Médio | Neblina densa, cor pouco saturada |
| Fliperama | Neutra, forte | Médio | Emissivos guiando |

## O que se espera
- Uma captura sem interface já mostra para onde ir.
- A luz conta a hora, o lugar e o perigo.

## Fontes
- https://docs.unity.com/en-us/engine/6000.7/manual/whats-new/unity67
- Skill oficial craft-game-floors (elevação da luz principal e ambiente em gradiente): https://github.com/Unity-Technologies/unity-agent-plugin
- A tabela de modos de luz, os passos de baked e as Adaptive Probe Volumes vêm de conhecimento geral da Unity 6: confirme no manual da versão do projeto.
