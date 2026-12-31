# Game Production Skills

**Skills que levam um jogo da ideia à publicação, na Unity e na Unreal, com o Claude Code, o OpenCode ou o Antigravity.**

Você diz o que quer em português. A `game-maestro` lê o projeto, descobre em que ponto ele está e chama a skill certa. Subagentes pesquisam, planejam, programam, revisam e testam. Tudo fica anotado em `docs/`, então dá para parar hoje e continuar outro dia.

**[Ver o site, com um exemplo que toca](https://sawcunha.github.io/game-production-skills/)**

- **84 skills**, uma para cada assunto: ideia, game design, código, testes, arte 2D e 3D, gráficos, VR, editor e lojas.
- **Mais 22 pacotes de outros autores,** como Unity, Epic, Microsoft, NVIDIA e Meta. O instalador mostra a lista e pergunta antes. [Quais são](docs/partners.md)
- **Uma funcionalidade por vez**, pequena, testável e com critério de aceite.
- **9 subagentes**, cada um com o modelo adequado: Haiku pesquisa, Opus planeja, Sonnet programa, revisa, testa, escreve a história e faz a arte. Eles têm nome, e você pode trocar.
- **Testes sem repetir à toa:** o que não mudou não roda de novo, e o que abre o jogo roda só de tempos em tempos.
- **Do seu jeito:** idioma, tamanho das respostas e estilo do código ficam em um arquivo de configuração.

## Instalar

Precisa só de **git** (e git-lfs, para arquivos grandes). Abra o terminal **na pasta do jogo** e rode:

**Linux e macOS**

```bash
curl -fsSL https://github.com/SawCunha/game-production-skills/releases/latest/download/install.sh | sh
```

**Windows (PowerShell)**

```powershell
irm https://github.com/SawCunha/game-production-skills/releases/latest/download/install.ps1 | iex
```

O instalador baixa a **última versão publicada**. Ele acha o projeto, pergunta para quais agentes instalar, mostra as skills de outros autores e só então começa. Para atualizar, rode o mesmo comando.

Outros jeitos: [plugin do Claude Code](docs/installation.md#só-no-claude-code-como-plugin) · [app do Claude, na web ou no celular](docs/installation.md#no-app-do-claude) · [`npx skills`](docs/installation.md#só-as-deste-conjunto-com-o-npx-skills) · [todas as opções](docs/installation.md#opções)

## Começar

Abra o agente na pasta do jogo e diga:

| Você tem | Diga | O que acontece |
|---|---|---|
| Só uma ideia | "Tive uma ideia: perder de propósito para um rei mimado. Já existe um jogo assim?" | [Pesquisa, protótipo e plano](docs/workflows.md#projeto-do-zero) |
| Um jogo já começado | "Esse projeto já está começado. Adota ele para as skills." | [Análise sem mudar o jogo](docs/workflows.md#projeto-que-já-existe) |
| Algo para melhorar | "Põe um botão de acelerar a onda." | [Uma tarefa com critério de aceite](docs/workflows.md#melhoria) |
| Um defeito | "O jogo trava quando vendo a torre durante a onda." | [Causa provada e menor conserto](docs/workflows.md#correção-de-bug) |
| Um jogo sem história | "Cria a história desse jogo comigo." | [Várias opções, você escolhe, e ela é validada](docs/story.md) |
| Uma cena para detalhar | "Faz o roteiro completo e o storyboard da cena 6." | [Roteiro, mapa, esboços e uma página para folhear](docs/story.md#a-história-em-detalhe) |
| Um jogo sem nome | "Me ajuda com o nome e a descrição do jogo." | [Muitos candidatos, conferência e teste](docs/story.md#nome-e-descrição) |
| Dúvida se a ideia vale a pena | "Vale a pena fazer esse jogo?" | [Testes baratos e um limite para parar](docs/story.md#validar-a-ideia) |
| Algo pronto para testar | "Faz uma rodada de teste no jogo." | [Rodada com prova de cada caso](docs/testing.md) |
| Um projeto parado | "Retoma o jogo. Qual é o próximo passo?" | A maestro lê `docs/` e continua |

Também dá para chamar uma skill direto pelo nome, como `/gd-idea`. Se a maestro não for chamada, use `/game-maestro` (no OpenCode, diga "usa a skill game-maestro").

<details>
<summary>Mais exemplos de pedidos</summary>

| Você quer | Diga |
|---|---|
| Continuar | "Retoma o jogo. Qual é o próximo passo?" |
| Mudar de ideia | "Quero tirar o crafting e pôr cartas." |
| Criar a história | "Cria uma história de uma hora para o jogo do rei mimado." |
| Criar uma fase | "Faz a primeira fase e confere se dá para terminar." |
| Fazer a arte | "Faz uma moeda girando no AniCraft e a folha de sprites." |
| Fazer o som | "Monta a lista de sons das cenas e faz o do cabo do guincho, com três variações." |
| Revisar código | "Revisa o código da torre e escreve os testes." |
| Enxugar código | "O que dá para tirar desse código?" |
| Ligar raytracing | "Vale a pena raytracing neste jogo? Liga nos reflexos." |
| Ganhar desempenho com IA | "Coloca DLSS e FSR com menu de opções." |
| Fazer em VR ou RA | "Quero levar esse jogo para o Quest." |
| Publicar | "Quero lançar na Steam em março. Dá tempo?" |

</details>

## Como funciona

```mermaid
flowchart TD
    V["Você pede em português"] --> M["game-maestro<br>lê docs/ e vê em que fase o jogo está"]
    M --> Q{"O que você tem?"}
    Q -->|"Só uma ideia"| Z["Projeto do zero"]
    Q -->|"Um jogo sem estas skills"| E["Projeto que já existe"]
    Q -->|"Quer algo melhor"| L["Melhoria"]
    Q -->|"Algo quebrou"| B["Correção de bug"]
    Z --> T["Uma tarefa por funcionalidade,<br>pequena e testável"]
    E --> T
    L --> T
    B --> F["Ficha do defeito"]
    T --> S["Subagentes pesquisam, planejam,<br>programam e revisam"]
    F --> S
    S --> P["Você joga e confere"]
    P --> D["docs/ guarda o que foi feito<br>e o próximo passo"]
    D --> M
```

Dentro de cada tarefa, o trabalho passa por esta equipe:

```mermaid
flowchart LR
    P["Pesquisa<br>Haiku"] --> L["Plano<br>Opus"] --> C["Código e testes<br>Sonnet"] --> R["Revisão<br>Sonnet"] --> T["Teste no jogo<br>Sonnet"] --> V["Você joga<br>e aceita"]
    R -.->|"achou defeito"| C
    T -.->|"falhou"| C
```

**Você decide** o que o jogo é, o que entra e se está divertido. **A IA cuida** do plano, do código, da conferência e das anotações.

## Documentação

| Guia | Para |
|---|---|
| [O fluxo em cada situação](docs/workflows.md) | Gráficos de projeto do zero, projeto existente, melhoria e bug, e prazos das lojas |
| [Testes e rodadas](docs/testing.md) | Plano de testes, rápidos e demorados, painel F8 na Unity |
| [Ideia e história](docs/story.md) | Validar a ideia, criar a história em detalhe, storyboard, falas, nome e descrição |
| [As 84 skills](docs/skills.md) | A lista completa, por assunto, e os scripts |
| [A equipe de subagentes](docs/team.md) | Modelos, planos, trabalho ao mesmo tempo |
| [O que roda sozinho](docs/automation.md) | Lembretes, proteção de arquivos e hooks, e como desligar cada um |
| [Configuração](docs/configuration.md) | Idiomas, respostas, código e limites |
| [Instalação em detalhe](docs/installation.md) | Opções, pastas, editor, app do Claude e problemas comuns |
| [Skills de outros autores](docs/partners.md) | O que vem junto, de quem é e como desligar |
| [Arquivos do projeto](docs/project-files.md) | O que aparece em `docs/`, uma pasta por versão |
| [Mudar uma skill e publicar](docs/contributing.md) | Para quem edita este repositório |
| [O que mudou](CHANGELOG.md) | Cada versão publicada |

## O que ainda não foi testado

- Pesquisado em **28/12/2026**: Unity 6.7 LTS e 6.3 LTS, Unreal 5.8 e 5.9. Gráficos e regras de loja mudam rápido: cada skill manda conferir antes de agir.
- Os scripts foram testados em projetos de exemplo. As skills **não** foram executadas dentro da Unity ou da Unreal, nem em um envio real a loja, nem em um headset. Dos programas de arte, só o AniCraft foi testado. Dos de som, o LoopCraft e o SoundCraft por linha de comando, no Linux; os geradores de IA, nenhum. Os exemplos de C# e C++ não foram compilados.
- A parceria com o `ponytail` foi avaliada pela leitura das skills e por testes de terceiros, nenhum deles com jogos. O ganho aqui ainda não foi medido.
- O painel de anotações foi compilado com as bibliotecas da Unity 2021, e a parte que grava as fichas foi testada. Ainda não rodou dentro de um editor ou de uma build.
- O fluxo de subagentes foi conferido nos formatos e nos scripts. Ainda não foi usado para construir um jogo de verdade.
- O instalador foi testado com o Claude Code e o OpenCode. No Antigravity, segue as pastas da documentação oficial, sem teste no programa.
- O GitHub Actions testa o instalador no Windows, no macOS e no Linux a cada mudança.
- Sem o editor ligado, as skills entregam o passo a passo, e quem clica é você.
- O que veio de conhecimento geral, e não de documentação, está marcado nas fontes de cada skill.

## Bases

- https://github.com/gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0): formato e skills parceiras.
- https://github.com/bmad-code-org/bmad-module-game-dev-studio (MIT): inspiração para o trabalho documentado e em fases, aqui simplificado. Nenhum texto foi copiado dos dois.
- https://github.com/DietrichGebert/ponytail (MIT): skills parceiras de código enxuto.
- https://unity.com/pt/blog/games/e-book-for-level-designers: processo de level design.
- Documentação oficial de Unity, Epic, Microsoft, Khronos, NVIDIA, AMD, Intel e Valve, citada em cada skill.
