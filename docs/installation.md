# Detalhes da instalação

O instalador cuida do uv, do Python e das skills, e leva poucos segundos. O comando básico está no README.

[Voltar ao README](../README.md)

## Onde fica em cada agente

| Agente | `--para` | Skills | Subagentes | Instruções |
|---|---|---|---|---|
| Claude Code | `claude` | `.claude/skills/` | `.claude/agents/` | `CLAUDE.md` |
| OpenCode | `opencode` | `.agents/skills/` | `.opencode/agents/` | `AGENTS.md` |
| Antigravity | `agy` | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` |

OpenCode e Antigravity dividem a mesma pasta de skills. Se o seu projeto já tem um `CLAUDE.md` com regras, o `AGENTS.md` manda ler esse arquivo também, porque o OpenCode ignora o `CLAUDE.md` quando existe um `AGENTS.md`.

## Opções

Sem opções, ele pergunta. Para já dizer tudo, ponha as opções no fim:

```bash
curl -fsSL https://github.com/SawCunha/game-production-skills/releases/latest/download/install.sh | sh -s -- --para claude,agy
```

```powershell
& ([scriptblock]::Create((irm https://github.com/SawCunha/game-production-skills/releases/latest/download/install.ps1))) --para claude,agy
```

| Opção | Faz |
|---|---|
| `PASTA` | Instala em outra pasta, e não na atual |
| `--para claude,opencode,agy` | Escolhe os agentes. `todos` também vale |
| `--engine unity` ou `unreal` | Para pasta nova, ainda sem projeto |
| `--parceiras` | Lista cada skill de outros autores e sai |
| `--pular PACOTE` | Deixa pacotes de fora |
| `--sem-parceiras` | Não baixa nada de outros autores |
| `--sem-hooks`, `--sem-rules` | Deixa de fora [o que roda sozinho, ou os lembretes e a proteção de arquivos](automation.md). `--com-hooks` e `--com-rules` põem de volta |
| `--sem-mcp` | Não liga os servidores MCP. `--com-mcp` liga de novo |
| `--simular` | Mostra o que faria, sem mudar nada |
| `--conferir` | Diz se está tudo certo, sem mudar nada |
| `--remover` | Desfaz a instalação. `docs/` e o jogo ficam |
| `--sim` | Não pergunta nada |

Ele baixa sempre a última [versão publicada](https://github.com/SawCunha/game-production-skills/releases), mesmo rodando de um clone. Para outra versão publicada, defina `SKILLS_JOGO_VERSAO=v1.2.0`.

**Atualizar** é rodar o mesmo comando de novo. Ele lembra as escolhas. Skill que você editou vai para `.skills-jogo/previous/`, nunca é apagada.

Prefere ler o código antes? Baixe o `skills-jogo.zip` na [página da versão](https://github.com/SawCunha/game-production-skills/releases/latest).

## Só as deste conjunto, com o `npx skills`

Se você já usa o instalador comum de skills, este repositório funciona com ele. Ele lê o repositório, não a versão publicada, e as de outros autores não vêm junto:

```bash
npx skills add SawCunha/game-production-skills -a claude-code -a opencode -a antigravity
```

## Só no Claude Code: como plugin

Dentro do Claude Code, um comando instala para todos os seus projetos. O plugin também lê o repositório, não a versão publicada:

```
/plugin install game --marketplace SawCunha/game-production-skills
```

As 97 skills entram com o prefixo do plugin, como `/game:gd-idea`. O Claude Code corta descrições quando a lista é longa: se ele não achar uma skill sozinho, chame pelo nome ou ponha `"skillListingBudgetFraction": 0.05` no `settings.json`. As skills de outros autores não vêm no plugin, só no instalador. Escolha um dos dois, para não ter duas maestros.

## O que ele põe no projeto

| Lugar | O quê |
|---|---|
| `.claude/skills/`, `.agents/skills/` | Todas as skills, na pasta de cada agente escolhido |
| `.claude/agents/`, `.opencode/agents/`, `.agents/agents/` | Os 9 subagentes, no formato de cada agente |
| `CLAUDE.md`, `AGENTS.md` | Um bloco marcado que aponta para a maestro. O resto do arquivo não muda |
| `.claude/rules/game-*.md`, `.agents/rules/game-*.md` | Lembretes curtos, lidos só ao mexer naquele tipo de arquivo |
| `.claude/settings.json` | Só no Claude Code: `skillListingBudgetFraction`, para nenhuma descrição ser cortada da lista, a proteção de arquivos e os hooks. O que você já tinha ali fica |
| `.agents/hooks.json` | Os hooks do Antigravity |
| `.opencode/rules/`, `.opencode/plugins/game-skills.js` | Os lembretes, a proteção e os hooks do OpenCode |
| `.skills-jogo/install.json` | Versão e escolhas. Vai no git |
| `.skills-jogo/config.toml` | Idiomas, código e equipe. Vai no git |
| `.skills-jogo/config.user.toml` | As suas preferências. Não vai no git |
| `.skills-jogo/licenses/` | A licença de cada pacote de outro autor. Vai no git |
| `.gitignore` | Três linhas |

Ele não toca em `Assets/`, `Content/`, `Source/` nem `ProjectSettings/`. O uv e o Python ficam na sua pasta pessoal.

## Ligar o Claude ao editor

Isto o instalador **não** faz, porque muda programas e o projeto. Peça: *"Confere se o meu ambiente está pronto para este jogo."* A `game-tools` mostra o que falta e o comando:

| | O que precisa |
|---|---|
| Unity | **Unity CLI** e o pacote **Pipeline** |
| Unreal | Plugins **ModelContextProtocol** e **AllToolsets** |

## No app do Claude

No Claude pela web, no celular ou no computador, use **um** arquivo: [`game-maestro.skill`](https://github.com/SawCunha/game-production-skills/releases/latest/download/game-maestro.skill). Ele traz as 97 skills dentro de uma só, como guias, e ocupa uma linha na lista. Se você já tem a `jogo-maestro` antiga ali, apague-a: o nome mudou e as duas ficariam juntas.

Peça do mesmo jeito: "tive uma ideia de jogo, já existe?", "revisa esse código C#". O Claude abre só o guia daquele assunto.

O que muda na web: o Claude não mexe no seu editor, então entrega passo a passo, scripts e arquivos para você levar ao projeto. E os arquivos de uma conversa não passam para outra: guarde a pasta `docs` e anexe de novo, ou coloque-a em um Projeto do Claude.

Prefere skills separadas? Baixe [`separate-skills.zip`](https://github.com/SawCunha/game-production-skills/releases/latest/download/separate-skills.zip): cada `.skill` dentro dele instala uma.

## Servidores MCP

O instalador liga os servidores em cada agente que você escolheu:

| Agente | Arquivo | Na primeira vez |
|---|---|---|
| Claude Code | `.mcp.json` | Ele pergunta se pode usar os servidores do projeto. Aceite |
| OpenCode | `opencode.json` | Liga sozinho |
| Antigravity | `.agents/mcp_config.json` | Liga depois que você confia na pasta. O arquivo guarda o caminho deste computador e fica fora do git: em outra máquina, ou se a pasta mudar de lugar, rode o instalador de novo |

- **MeshMind** (modelagem 3D): precisa do [Blender 5.2 LTS](https://www.blender.org/download/lts/). Se ele não for achado, diga onde está na variável `BLENDER_BIN`. Só entra da versão 0.5.0 em diante.
- **IA no 3D é opcional.** Esqueleto, rosto, roupa, pelo e animação funcionam sem ela. Quem decide é o `generative_3d`, em `[art]`: `ask` pergunta, `no` proíbe, `rig` libera só esqueleto e movimento, `yes` libera também o modelo a partir de imagem. Os geradores (UniRig, Kimodo e outros) são instalados à parte: [guia do MeshMind](https://github.com/mateus-fraga/MeshMind/blob/main/docs/character.md).
- **Onde estão esses geradores** (`MESHMIND_UNIRIG_CWD` e parecidos) fica nas variáveis do sistema, e não no `.mcp.json`, que vai para o git. O Claude Code e o OpenCode as repassam. Para o Antigravity, o instalador as copia: mudou uma, rode o instalador de novo.
- **ArtCraft**: liga cada programa que achar no computador. Baixe em https://getartcraft.com/apps e rode o instalador de novo. Eles só leem e gravam na pasta `art/`.
- **Quais:** a parte `[mcp]` do `.skills-jogo/config.toml`. O MeshMind custa cerca de 14 mil tokens, e cada um do ArtCraft, cerca de 4 mil, no agente que carrega todas as ferramentas ao abrir. Desligue o que não usa e rode o instalador.
- O que você já tinha nesses arquivos não muda, e `--remover` tira só o que ele pôs.

## Repositório privado ou erro 404

Os comandos do README funcionam com o repositório público. Se ele estiver privado, dão "404". Instale o [GitHub CLI](https://cli.github.com), rode `gh auth login` uma vez e use:

```bash
gh release download --repo SawCunha/game-production-skills --pattern install.sh --output - | sh
```

```powershell
gh release download --repo SawCunha/game-production-skills --pattern install.ps1 --output - | Out-String | iex
```

Se aparecer "release not found", a conta ativa não tem acesso ao repositório. Confira com `gh auth status`.

## Se algo não funcionar

| Problema | Tente |
|---|---|
| Não sei o que está errado | Rode o instalador com `--conferir` |
| A skill não é usada | `/game-maestro`, com o agente aberto na pasta do jogo |
| Uma skill não aparece em `/skills` | `/reload-skills` no Claude Code, `/skills reload` no `agy`, ou abra de novo. |
| Um download falhou | Rode o instalador de novo |
| Clonou o projeto em outra máquina | As skills vêm no git. Só o uv precisa estar instalado, e o instalador cuida disso |
| Aparecem skills repetidas, como `jogo-tarefa` e `game-task` | Os nomes mudaram na 1.2.0. Rode o instalador de novo: ele tira os antigos |
| O `ponytail` corta demais | Diga "stop ponytail", ou instale com `--pular ponytail` |
| Dois condutores ao mesmo tempo | Não instale `router` nem `game-loop` do pacote da comunidade, nem os agentes do BMAD, junto com a maestro |
| O Claude não mexe no editor | "Confere o meu ambiente" (`game-tools`) |
| `uv: command not found` | Instale o uv e abra um terminal novo |
