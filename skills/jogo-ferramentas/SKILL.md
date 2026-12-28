---
name: jogo-ferramentas
description: Confere e prepara o computador e o projeto para desenvolver jogo na Unity ou na Unreal com o Claude, com uv, git, Unity CLI, Pipeline, MCP da Unreal, pacotes e plugins do editor. Use quando falarem em instalar, configurar ambiente, "o que preciso ter", ligar o Claude ao editor, MCP, Unity CLI, plugin não funciona ou preparar máquina nova. Não use para escolher skill (jogo-maestro) nem para gerar o build (parceiras unity-build-pipeline, unreal-packaging).
---

# Ferramentas

**Objetivo único:** deixar o computador e o projeto prontos, com o Claude capaz de agir dentro do editor.

## Instalar o conjunto em um projeto

O instalador que vem no pacote cuida de uv, Python e skills: `sh instalar.sh PASTA_DO_JOGO` no Linux e no macOS, `instalar.ps1` no Windows. Pode rodar de novo para atualizar.

## Primeiro, confira

```bash
uv run scripts/ferramentas.py --raiz PASTA_DO_JOGO
```

O script só lê. Mostra o que existe, o que falta, para que serve e o comando de instalação. Sem `uv`, instale primeiro: https://docs.astral.sh/uv/

Instale **só o que a próxima fase usa**, e peça o sim antes de instalar programa ou mudar o projeto.

## O que é de cada um

| Ferramenta | Quem faz | Para quê | Obrigatória? |
|---|---|---|---|
| **uv** | Astral | Roda os scripts deste conjunto com o Python certo | Sim |
| **git** e **git-lfs** | Abertas | Ponto de volta; LFS para textura, som e modelo | Sim |
| **Unity CLI** (`unity`) | Unity, oficial | Instala editores, abre projeto, testa, gera build e controla o editor aberto | Na Unity, para o Claude agir |
| **Pipeline** (`com.unity.pipeline`) | Unity, oficial | O lado de dentro do editor que recebe os comandos da CLI | Junto da CLI |
| **Plugin da Unity para o Claude** | Unity, oficial | 38 guias de código e editor | Recomendada |
| **ModelContextProtocol** e **AllToolsets** | Epic, oficiais | O editor da Unreal vira ferramenta do Claude | Na Unreal, para o Claude agir |
| **Plugin da Epic para o Claude** | Epic, oficial | Ensina o Claude a usar o MCP com segurança | Recomendada |
| **Rider, Visual Studio ou VS Code** | Vários | Escrever e depurar código | Uma delas |

**Unity: CLI ou MCP?** Existem os dois. Com terminal, use a CLI: a própria Unity diz que ela alcança mais do que o servidor MCP. O MCP é para programa sem terminal.

## Unity

1. CLI. Linux e macOS: `curl -fsSL https://unity.com/install.sh | bash`. Windows: `irm https://unity.com/install.ps1 | iex`. Abra um terminal novo e confira com `unity --version`.
2. Dentro da pasta do projeto: `unity pipeline install`. Depois clique na janela do editor, porque o pacote só carrega quando ela volta ao foco.
3. Confira a ligação: `unity status --until-ready`.
4. Pacotes que as skills deste conjunto usam: `references/pacotes.md`. Instale quando a skill for usada.

Editor em **Safe Mode** (erro de compilação ao abrir) não responde à CLI. Conserte os erros primeiro.

## Unreal

1. No `.uproject`, ligue `ModelContextProtocol` e `AllToolsets`. Só o primeiro sobe um servidor sem nenhuma ferramenta.
2. Abra o editor e rode no console `ModelContextProtocol.StartServer`.
3. No mesmo console: `ModelContextProtocol.GenerateClientConfig ClaudeCode`, que grava o `.mcp.json`.
4. No Claude Code, `/mcp` deve mostrar `unreal-mcp`. Teste: "liste os atores do nível".

Para subir sozinho, veja `references/pacotes.md`.

O servidor escuta só no próprio computador, porta 8000, e pode rodar Python dentro do editor. Não abra essa porta para a rede e não use em máquina compartilhada.

## Linux

- **Unity**: o editor roda. Se janelas ou atalhos falharem no Wayland, teste em sessão X11. Build para iOS exige macOS.
- **Unreal**: baixe a versão para Linux ou compile. No Linux nativo, o editor usa Vulkan, então DirectX 12, PIX e parte dos plugins de upscaling só se testam no Windows. Veja `grafico-vulkan` e `grafico-upscaling`.

## Git para jogo

1. `.gitignore` da engine. Fora do controle ficam `Library/`, `Temp/`, `Logs/` na Unity e `Binaries/`, `Intermediate/`, `Saved/`, `DerivedDataCache/` na Unreal.
2. LFS **antes** do primeiro commit de arquivo grande: `git lfs install` e `git lfs track "*.psd" "*.fbx" "*.wav" "*.uasset" "*.umap"`. Depois, corrigir reescreve o histórico.
3. Unity: *Edit > Project Settings > Editor*, serialização em texto e arquivos `.meta` visíveis, sempre no commit.
4. Unreal: `.uasset` não se junta em conflito. Use bloqueio do LFS ou combinem quem mexe em quê.

## Conferir

- O script não mostra falta obrigatória.
- O Claude executou **uma leitura** no editor (listar objetos), antes de qualquer mudança.
- Existe commit limpo antes da primeira alteração feita pelo editor.

## Armadilhas

- **Instalar tudo no primeiro dia.** Pacote sem uso atrasa abertura e atualização.
- **Dois controladores do mesmo editor** (MCP da comunidade e o oficial) disputam e confundem. Fique com o oficial.
- **Atualizar a engine junto.** Preparar ferramenta não é hora de trocar versão.
