# Pacotes e plugins por skill

Conferido em 28/12/2026 nas fontes oficiais.

## Unity (Package Manager)

| Pacote | Skill que usa |
|---|---|
| `com.unity.pipeline` | Todas, para o Claude agir no editor |
| `com.unity.probuilder` | `unity-editor-blockout` |
| `com.unity.cinemachine` | `unity-editor-camera`, `unity-editor-timeline` |
| `com.unity.timeline` | `unity-editor-timeline` |
| `com.unity.terrain-tools` | `unity-editor-terreno` |
| `com.unity.behavior` | `unity-editor-ia-comportamento` |
| `com.unity.visualscripting` | `unity-editor-visual-scripting` |
| `com.unity.formats.fbx` | Entrega do blockout para a arte |
| `com.unity.ai.navigation` | Navegação de inimigos |
| `com.unity.inputsystem` | Entrada |
| `com.unity.xr.openxr`, `com.unity.xr.interaction.toolkit`, `com.unity.xr.hands` | `xr-vr` |
| `com.unity.xr.arfoundation`, com ARCore e ARKit | `xr-ra` |
| `com.unity.2d.aseprite`, `com.unity.2d.psdimporter`, `com.unity.2d.animation`, `com.unity.2d.tilemap.extras` | `arte-importar-2d`, `arte-cenario-2d` |
| `com.unity.splines` | Trilhos de câmera, caminhos |

Os pacotes de upscaling da NVIDIA e da AMD são embutidos: ligue em *Package Manager > Built-in*.

## Unreal (.uproject)

| Plugin | Skill que usa |
|---|---|
| `ModelContextProtocol`, `AllToolsets` | Todas, para o Claude agir no editor |
| `PCG` e o Geometry Script Interop dele | `unreal-editor-pcg` |
| `ModelingToolsEditorMode` | `unreal-editor-blockout` |
| `MovieRenderPipeline` | Vídeo em `unreal-editor-sequencer` |

World Partition, Landscape, Sequencer e Data Tables já vêm no editor.

### Subir o servidor MCP sozinho

Em `Saved/Config/<Plataforma>Editor/EditorPerProjectUserSettings.ini`:

```ini
[/Script/ModelContextProtocolEngine.ModelContextProtocolSettings]
bAutoStartServer=True
```

Porta ocupada: `ServerPortNumber=8001` na mesma seção e gere o `.mcp.json` de novo. Na engine compilada do código-fonte, o `.mcp.json` sai na raiz do repositório, ao lado de `Engine/`, e não junto do `.uproject`.

## Depuração gráfica

| Ferramenta | Para |
|---|---|
| RenderDoc | Vulkan e DirectX, Linux e Windows |
| PIX | DirectX 12, só Windows |
| NVIDIA Nsight Graphics | GPUs NVIDIA |
| Vulkan SDK | Camadas de validação e `vulkaninfo` |
| Unity Profiler e Frame Debugger | Dentro da Unity |
| Unreal Insights, `stat gpu` | Dentro da Unreal |

## Fontes
- Unity CLI e Pipeline: https://github.com/Unity-Technologies/unity-agent-plugin
- MCP da Unreal: https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
- uv: https://docs.astral.sh/uv/
- Nomes de plugin da Unreal além dos dois do MCP, ajustes de git e notas de Linux vêm de conhecimento geral: confirme na sua versão.
