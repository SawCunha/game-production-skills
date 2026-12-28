# Skills parceiras: código e o resto do jogo

Verificado em 28/12/2026 nos repositórios. Antes de citar uma, confirme que está instalada; os nomes podem mudar.

## Conteúdo
- Pacotes e instalação
- O que usar por assunto
- Limites de cada pacote

## Pacotes e instalação

| Pacote | Quem faz | Para quê | Instalação no Claude Code |
|---|---|---|---|
| Plugin oficial da Unity | Unity Technologies | Código, interface, física, build e controle do Editor aberto | `/plugin marketplace add Unity-Technologies/unity-agent-plugin` e `/plugin install unity@unity-agent-plugin` |
| Plugin oficial da Unreal | Epic Games (MIT) | Controlar o Unreal Editor aberto por MCP | `/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official` |
| unreal-engine-skills | quodsoler (MIT) | 31 skills de C++ conferidas na UE 5.8 | `npx skills add quodsoler/unreal-engine-skills` |
| awesome-gamedev-agent-skills | gamedev-skills (Apache-2.0) | Gêneros, disciplinas e engines | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill NOME` |

São **oficiais** o da Unity e o da Epic. Os outros dois são da comunidade.

O instalador e o `rota.py` baixam ainda, em versão fixa e só as pastas usadas: `dotnet/skills` (oficial da Microsoft), `meta-quest/agentic-tools` (oficial da Meta, VR e realidade mista), e skills da comunidade para C#, C++, testes e documentação. A lista, com licença, versão e erros conhecidos, está em `repositorios.json`.

Para não pesar em toda conversa, prefira deixar estes pacotes na biblioteca do `rota.py` (`roteamento.md`). Instale como plugin só o que usa todo dia.

O plugin da Unity instala uma skill só, `using-unity`, que é um índice. As skills internas dele (como `create-ui`) são abertas por ela.

O plugin da Epic precisa do editor aberto com os plugins ModelContextProtocol e AllToolsets ligados e do comando `ModelContextProtocol.StartServer` no console.

Os dois plugins oficiais mexem no projeto de verdade, e nem tudo pode ser desfeito no editor. Faça commit antes.

## O que usar por assunto

Com terminal, prefira `rota.py buscar`: devolve só a linha que interessa.

| Assunto | Unity | Unreal | Qualquer engine |
|---|---|---|---|
| Código de gameplay | `using-unity`, `unity-csharp-scripting` | `ue-cpp-foundations`, `ue-gameplay-framework`, `unreal-blueprints` | |
| Dados do jogo | `unity-scriptableobjects` | `ue-data-assets-tables` | |
| Entrada | `unity-input-system` | `ue-input-system`, `unreal-enhanced-input` | `input-systems` |
| Física | `using-unity` (fix-3d-physics-collisions, create-2d-physics) | `ue-physics-collision` | `physics-tuning` |
| Navegação e IA | `unity-navmesh` | `ue-ai-navigation`, `ue-state-trees` | `game-ai` |
| Interface | `using-unity` (create-ui) | `ue-ui-umg-slate` | `game-ui-ux` |
| Salvamento | | `ue-serialization-savegames` | `save-systems` |
| Animação | `unity-animation` | `ue-animation-system` | |
| Efeitos | `using-unity` (craft-game-floors) | `ue-niagara-effects`, `unreal-niagara` | `game-visuals` |
| Som | `using-unity` (optimize-audio, route-audio-to-mixer-groups) | `ue-audio-system` | `audio-design` |
| Sensação do toque | | | `game-feel` |
| Diálogo ramificado | | | `dialogue-systems` |
| Arte 2D | `unity-2d-animation`, `configure-2d-pixel-perfect`, `unity-tilemap-2d` | | `arte-direcao-2d` e as outras `arte-` (deste conjunto), skills do Pixelorama |
| História e fases 2D | | | `gd-historia`, `gd-fases-2d` (deste conjunto) |
| Arte e estilo | | | `create-game-assets` (cuidado: trata também de geração por IA) |
| Regras de um gênero | | | `tower-defense`, `roguelike`, `platformer`, `puzzle`, `card-game`, `rpg`, `fps-shooter`, `survival-crafting`, `visual-novel` |
| Gráficos | `grafico-upscaling`, `grafico-directx12`, `grafico-vulkan` (deste conjunto) | as mesmas | |
| Qualidade do código | `codigo-qualidade-csharp`, `unity-coder`, `csharp-refactoring` | `codigo-qualidade-cpp`, `coding-guidance-cpp` | |
| Testes | `codigo-testes-unity`, `unity-tests-write`, `unity-testing` | `codigo-testes-unreal`, `ue-testing-debugging` | `cpp-testing` (fora da engine) |
| Desempenho | `using-unity` (analyze-profiler-captures), `unity-performance`, `unity-ecs-dots` | `ue-testing-debugging`, `ue-mass-entity` | `codigo-desempenho`, `performance-optimization`, `game-perf-profiling` |
| Documentação do código | `csharp-docs` | | `codigo-documentacao`, `documentation-and-adrs` |
| VR | `create-xr`, skills `hz-` da Meta | `hz-new-project-creation` | `xr-vr`, `hz-immersive-designer` |
| RA e mista | `hz-unity-meta-mixed-reality-utility-kit` | | `xr-ra` |
| Build | `unity-build-pipeline` | `unreal-packaging` | |
| Loja | `loja-steam`, `loja-epic`, `loja-xbox` (deste conjunto) | as mesmas | `steam-publish` (envio), `itch-publish` |

## Limites de cada pacote

- As skills `ue-*` miram a UE 5.8. Na 5.9, leia as notas de versão antes de confiar em uma API.
- As skills `unity-*` do awesome-gamedev miram a Unity 6.7 e a 6.3 LTS.
- Não copie o texto dessas skills para dentro deste conjunto: as licenças diferem (a da Unity é a Unity Companion License).
