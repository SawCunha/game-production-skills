# Como fica o projeto

Os arquivos que as skills criam e leem, separados por versão do jogo.

[Voltar ao README](../README.md)

```
meu-jogo/
├── CLAUDE.md, AGENTS.md          instruções de cada agente
├── .claude/, .agents/, .opencode/   skills e subagentes
├── .skills-jogo/                 configuração, escolhas da instalação e licenças
├── CHANGELOG.md
├── docs/
│   ├── INDEX.md                  gerado, para a IA: o que há em cada arquivo, o tamanho e as seções
│   ├── STATUS.md                 fase, versão atual e dúvidas abertas
│   ├── decisions.md              decisões que valem, por assunto
│   ├── skills-feedback.md        o que não funcionou nas skills, para melhorar este conjunto
│   ├── improvements.md           ideias ainda não escolhidas
│   ├── design/                   o que o jogo é hoje: game.md, ou um arquivo por assunto
│   │   ├── naming.md             nome do jogo, dos personagens e descrições
│   │   └── story/                story.md, bible.md, lines.csv, scenes/S1.md..., storyboards/, ou episodes/E1/
│   ├── technical/                como é feito hoje: architecture.md, decisions/, survey.md
│   └── versions/                 o trabalho, uma pasta por versão
│       ├── v1.0.0/               fechada: só se lê se precisar
│       │   ├── summary.md        uma linha para cada coisa feita
│       │   └── tasks/, fixes/, ...
│       └── v1.1.0/               atual: a única que se lê
│           ├── milestones/       E01-...md
│           ├── tasks/            T001-...md
│           ├── fixes/            C001-...md
│           ├── changes/          M001-...md
│           ├── test-plan.md      o que testar, quem, quando e onde fica anotado
│           ├── rounds/           R01-...md, rodadas de teste
│           ├── work.csv          quem fez e quem conferiu falas, arte e protótipos
│           ├── plans/            T001.md, o plano dos subagentes
│           └── release.md
└── Assets/ (Unity) ou Content/ (Unreal)
```

Pastas, arquivos, chaves e estados têm sempre nome em inglês. O texto, com os títulos, segue o `document_output_language` da configuração.

Cada ficha tem o próprio estado. Não existe um quadro à parte para manter: o `project.py` lê as fichas e calcula a situação.

## O índice, para gastar menos

O índice é feito para a IA, não para você: é compacto e sem enfeite. A IA não lê a pasta `docs/` inteira. Ela lê o `INDEX.md`, que diz em uma linha do que trata cada arquivo, quantos tokens ele custa e em que linha começa cada seção, e abre só o pedaço de que precisa.

```bash
D=.claude/skills/game-maestro/scripts/docs.py       # ou .agents/skills/...
uv run $D index                                     # refaz o índice
uv run $D read design/story/bible.md "Rei Baltasar"  # só uma seção
uv run $D read design/story/lines.csv S6             # só as falas da cena 6
uv run $D find "dedos queimados"                    # arquivo, seção e linha
```

O `project.py status` refaz o índice sozinho, então ele não fica velho. No exemplo de teste, uma história de 9 cenas, a pasta inteira custa cerca de 17.000 tokens. Trabalhar na cena 6 pelo índice, com o roteiro dela, as falas dela e as fichas dos dois personagens, custa cerca de 2.300. A conta é aproximada, por número de letras.

A história tem uma pasta própria, `design/story/`, com uma cena por arquivo: quem trabalha em uma não paga pelas outras. Projeto de antes da 1.5.0 continua funcionando, e `docs.py tidy` leva os arquivos para o lugar novo.

### Arquivo grande demais

O `status` avisa quando um arquivo grande tem muitas partes iguais, como 40 inimigos em um só. A IA divide com um comando, sem reescrever nada:

```bash
uv run $D split design/enemies.md --level 2 --to "design/enemies/{name}.md"
uv run $D tidy                                      # leva as decisões do STATUS.md para o decisions.md
```

### O que ainda espera você

A IA marca com **(sugestão)** o que ela propôs e você não aprovou. O `status` diz quantas há, e `docs.py pending` lista cada uma. Aprovou, a marca sai.

### Imagens

Opções para você escolher ficam em `.skills-jogo/evidence/`, fora do git. Só a escolhida entra em `docs/`. O `status` avisa quando as imagens passam de 5 MB.

História longa ganha [uma pasta por episódio](story.md#história-longa-uma-pasta-por-episódio), cada uma com o seu índice.

## Uma pasta por versão, para gastar menos

A IA e os scripts leem só a versão atual. As anteriores ficam guardadas e só são consultadas quando a tarefa precisa. Os comandos abaixo a própria IA usa; você só pede.

```bash
P=.claude/skills/game-maestro/scripts/project.py      # ou .agents/skills/...
uv run $P status                  # só a versão atual
uv run $P version v1.2.0          # fecha a atual e abre outra
uv run $P search "rota drone"     # procura nas anteriores, em poucas linhas
```

Ao abrir uma versão, o que terminou fica na pasta antiga, com um `summary.md`, e o que está aberto passa junto. O histórico de fases sai do `STATUS.md` e vai para esse resumo. O script também avisa quando um arquivo lido toda hora passa de 200 linhas.

## Projeto com os nomes antigos

Se o seu `docs/` tem `ESTADO.md`, ele é de antes da 1.2.0. Faça um commit e peça "converte o docs para o formato novo", ou rode `project.py migrate`. Ele troca pastas, nomes e estados e separa o que já foi publicado do que está aberto. O texto que você escreveu não muda.
