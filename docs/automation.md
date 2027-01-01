# O que roda sozinho

Lembretes, proteção de arquivos e pequenos scripts que o agente dispara. Já vêm ligados, e o instalador diz o que são antes de pôr.

[Voltar ao README](../README.md)

| | O que é | Claude Code | Antigravity | OpenCode |
|---|---|---|---|---|
| Lembretes | Texto curto, lido só ao mexer naquele tipo de arquivo | Sim | Sim | Sim |
| Proteção | Arquivo que a IA não edita, ou pergunta antes | Sim | Pelo hook | Pelo plugin |
| Hooks | Script que roda em certos momentos | Sim | Sim, menos `team` | Pelo plugin |

No OpenCode, tudo passa por `.opencode/plugins/game-skills.js`, que o instalador põe. Um plugin não consegue abrir a pergunta do OpenCode: em vez disso, ele barra a ação, a IA pergunta na conversa, e só depois da sua resposta ela consegue repetir.

## Lembretes

São 16, de 90 a 190 tokens cada, em inglês porque são para a IA: código, testes, cenas e prefabs, pacotes e configurações, documentos, história, arte, modelos 3D, som, mapas, protótipos, shaders e telas da Unity. O jogo recebe só os da engine dele. Mexeu em um teste, ela lê o de testes e nenhum outro.

Lembrete é orientação: a IA costuma seguir, mas nada a obriga. O que obriga são a proteção e os hooks.

## Proteção de arquivos

| | Unity | Unreal |
|---|---|---|
| **Nega** | `.meta`, `Library/` e outras pastas geradas, modelos (`.blend`, `.glb`, `.fbx`), senhas e chaves | `.uasset`, `.umap`, pastas geradas, modelos, senhas e chaves |
| **Pergunta** | `.unity`, `.prefab`, `.asset`, registro de origem do modelo | Registro de origem do modelo |

Vale para a edição direta do arquivo. Mudar uma cena pelo editor da Unity continua normal.

## Hooks

| No `config.toml` | Quando | O que faz |
|---|---|---|
| `resume` | Ao abrir ou depois de resumir a conversa | Conta à IA em que pé está o jogo e qual é o próximo passo |
| `git` | Antes de um comando de git | Impede subagente de descartar trabalho (`stash`, `reset`, `checkout`) e pergunta antes de `push --force` |
| `publish` | Antes de publicar | Pergunta antes de mandar para a Steam ou criar uma versão no GitHub |
| `check` | No fim da resposta | Se mudou história, falas ou plano, roda os conferidores. Com erro, a IA conserta antes de terminar. Avisa uma vez, não prende |
| `size` | Antes de `git add` ou `commit` | Pergunta se há arquivo de mais de 50 MB fora do Git LFS. Modelo e textura pesam, e o GitHub recusa acima de 100 MB |
| `team` | No fim da resposta | Se falas, cenas, arte ou protótipo mudaram muito e nenhum outro agente fez ou conferiu, lembra a IA de chamar quem confere, ou de contar para você. Uma vez por mudança |
| `models` | Antes de gerar 3D com IA | Segue o `generative_3d` do `config.toml`: pergunta, proíbe ou libera. Barra um modelo de IA aberto no terminal sem esperar a vez na placa de vídeo |
| `index` | Antes do commit e no fim da resposta | Refaz o `docs/INDEX.md` |

Se um hook falhar, ele sai do caminho e a conversa segue. Nenhum manda nada para a internet.

## Desligar

- **Um só:** `git = false` na parte `[hooks]` do `.skills-jogo/config.toml`, ou no `config.user.toml` para valer só para você.
- **Todos os hooks:** rode o instalador com `--sem-hooks`.
- **Lembretes e proteção:** `--sem-rules`.

Ele lembra a escolha nas atualizações. `--com-hooks` e `--com-rules` põem de volta. Se você apagar uma linha da proteção no `settings.json`, a atualização não a põe de novo.
