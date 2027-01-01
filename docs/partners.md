# Skills de outros autores

Pacotes que o instalador traz junto, de onde vêm e como desligar.

[Voltar ao README](../README.md)

Na Unity são 16 pacotes com 103 skills; na Unreal, 18 com 120. Das 97 deste conjunto, ele instala só as que servem para a sua engine. Para ver uma por uma: `--parceiras`.

| Pacote | De quem | Engine | Para |
|---|---|---|---|
| `unity-oficial` | **Unity, oficial** | Unity | guia oficial da Unity: índice com 38 assuntos de código, física, build e editor |
| `epic-oficial` | **Epic Games, oficial** | Unreal | controlar o Unreal Editor por MCP |
| `unreal-cpp` | quodsoler | Unreal | C++ na Unreal: jogabilidade, IA, rede, interface |
| `gamedev` | gamedev-skills | as duas | gêneros de jogo, interface, som, salvamento e lojas |
| `cores` | SawCunha, o mesmo deste conjunto | as duas | paletas do Sanzo Wada, luz e sombra, contraste e daltonismo |
| `som-elevenlabs` | **ElevenLabs, oficial** | as duas | gerar efeito, música e voz com IA. **Só entra** com `generative = "effects"` ou `"yes"` em `[audio]`, no `config.toml` |
| `modelagem-meshmind` | mateus-fraga | as duas | modelar peças, personagens e partes que se movem com o Blender 5.2, da ficha ao arquivo para a engine: esqueleto, rosto que fala e pisca, roupa, pelo, animação e textura. Só da versão 0.5.0 em diante. O instalador já liga o servidor MCP |
| `ponytail` | DietrichGebert | as duas | código enxuto, revisão do que sobra e lista de atalhos |
| `dotnet-oficial` | **Microsoft, oficial** | Unity | refatorar C# e revisar testes |
| `unity-csharp` | dmitriyyukhanov | Unity | escrever e testar C# na Unity |
| `unity-profundo` | nice-wolf-studio | Unity | testes, desempenho, ECS e assíncrono na Unity |
| `testes-jogos` | testland | as duas | testes de jogo e medição de desempenho |
| `docs-csharp` | GitHub, awesome-copilot | Unity | comentários XML em C# |
| `docs-decisoes` | addyosmani | as duas | documentação e registro de decisões |
| `cpp-revisao` | n-n-code | Unreal | revisão de C++ |
| `cpp-testes` | affaan-m | Unreal | testes em C++ |
| `cpp-analise` | mohitmishra786 | Unreal | análise estática e sanitizers em C++ |
| `nvidia-unreal` | **NVIDIA, oficial** | Unreal | medir o custo de GPU e abrir o jogo para testar, no Windows |
| `nvidia-dlss` | **NVIDIA, oficial** | Unreal | pôr DLSS e Reflex no código da engine |
| `microsoft-windbg` | **Microsoft, oficial** | as duas | ler o arquivo de travamento do Windows com o WinDbg |
| `jetbrains-rider` | **JetBrains, oficial** | Unreal | depurar pelo Rider, com o jogo rodando |
| `meta-xr-oficial` | **Meta, oficial** | as duas | VR e realidade mista no Quest |
| `pixel-pixelorama` | dollarplanet | as duas | pixel art no Pixelorama |
| `unity-2d` | claude-dev-suite | Unity | animação, luz e câmera 2D na Unity |

**Como entram:**

- Na pasta de skills do agente, junto das outras. Você chama qualquer uma pelo nome.
- São baixadas com git, na **última versão que o autor publicou**. Rodar o instalador de novo atualiza. Doze dos 24 pacotes não publicam versões que sirvam: destes, vem o estado atual do repositório.
- Se a versão nova não baixar ou perder alguma skill, entra a que este conjunto conferiu, e o instalador avisa.
- Texto novo de outro autor entra sem ter sido lido antes, e a IA o segue como instrução. Para usar só as versões conferidas, ponha `partners = "checked"` em `.skills-jogo/config.toml` e rode o instalador.
- Só as pastas das skills são copiadas: nenhum plugin ou gancho é ativado. A exceção é o servidor MCP do MeshMind, que roda no seu computador, na mesma versão das skills. Para deixar de fora: `--sem-mcp`.
- O MeshMind também tem [instalador próprio](https://github.com/mateus-fraga/MeshMind), com subagentes e hooks. Os dois convivem: quem chegar depois não mexe no que achar.
- Quando uma tem erro conhecido, entra uma nota no começo do `SKILL.md` dela.
- As do `cores` também têm [instalador próprio](https://github.com/SawCunha/color-and-type), para sites e apps. Se você já o usou neste projeto, o daqui não mexe nas que achar.
- As do Pixelorama ganham o prefixo `pixelorama-`, porque os nomes originais (`fix`, `review`, `export`) se confundem com outros comandos.
- Do `ponytail` entram 4 das 7. Os subagentes o chamam pelo nome, porque ele não costuma se ativar sozinho quando é instalado só como arquivo. Fica de fora a `ponytail-task-to-pr`, que envia código para o GitHub por conta própria.
- `router` e `game-loop`, do `gamedev`, ficam de fora: elas também conduzem o projeto e brigariam com a maestro.

**Custo:** a lista de nomes e descrições entra em toda conversa. O instalador encurta as descrições, menos as de 10 skills de entrada, e a lista fica com cerca de 5 mil tokens, tanto na Unity quanto na Unreal. Sem isso seriam 16 e 21 mil. Nada é escondido: todas continuam instaladas e chamáveis pelo nome, e a busca da maestro lê a descrição inteira. Em troca, o agente acerta menos sozinho, sem a maestro. Para voltar atrás, ponha `list = "full"` em `.skills-jogo/config.toml` e rode o instalador de novo.
