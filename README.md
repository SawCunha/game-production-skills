# Skills para criar jogos na Unity e na Unreal

São 62 skills que acompanham um jogo do começo ao fim, e depois dele: ideia, plano, construção, publicação, correções e melhorias. Cada uma cuida de um objetivo só. A `game-maestro` descobre em que ponto o projeto está e indica a próxima.

Você pede em português comum. As instruções e os nomes das skills estão em inglês, no padrão da Anthropic, mas elas respondem e escrevem os documentos no seu idioma.

**Ir direto para:** [instalar](#1-instalar) · [como funciona](#2-como-funciona) · [projeto do zero](#projeto-do-zero) · [projeto que já existe](#projeto-que-já-existe) · [melhoria](#melhoria) · [correção de bug](#correção-de-bug) · [rodada de teste](#rodada-de-teste-no-jogo-ao-vivo) · [configuração](#configuração-do-projeto) · [as 62 skills](#7-as-62-skills)

## 1. Instalar

Funciona com **Claude Code**, **OpenCode** e **Antigravity** (`agy`). Precisa só de **git** (e git-lfs, para arquivos grandes). Abra o terminal **na pasta do jogo** e rode:

**Linux e macOS**

```bash
curl -fsSL https://github.com/SawCunha/skills-jogo/releases/latest/download/install.sh | sh
```

**Windows (PowerShell)**

```powershell
irm https://github.com/SawCunha/skills-jogo/releases/latest/download/install.ps1 | iex
```

**Com o repositório privado**, os dois comandos acima dão "404". Instale o [GitHub CLI](https://cli.github.com), rode `gh auth login` uma vez e use:

```bash
gh release download --repo SawCunha/skills-jogo --pattern install.sh --output - | sh
```

```powershell
gh release download --repo SawCunha/skills-jogo --pattern install.ps1 --output - | Out-String | iex
```

O instalador sempre baixa a **última versão publicada**, nunca o que está no repositório. Ele acha o projeto, pergunta para quais agentes instalar, mostra as skills de outros autores e só então começa. Depois, abra o agente na pasta do jogo e diga o que quer.

Todas ficam na pasta padrão de skills. Você chama qualquer uma pelo nome, como `/gd-idea` ou `/tower-defense`, com ou sem a maestro. Opções, plugin, app do Claude e skills parceiras estão em [Detalhes da instalação](#5-detalhes-da-instalação).

## 2. Como funciona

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

Tudo fica anotado em `docs/`. Por isso dá para fechar a conversa, voltar outro dia e dizer **"Retoma o jogo. Qual é o próximo passo?"**

Se a maestro não for chamada, use `/game-maestro` (no OpenCode, diga "usa a skill game-maestro").

## 3. O que fazer em cada situação

**Cada pedido vira uma funcionalidade por vez, pequena e testável.** "A torre atira, melhora e pode ser vendida" vira três tarefas: atirar, melhorar e vender. O script recusa plano com mais de 3 pacotes ou 10 critérios de aceite. Tarefas pequenas que não dependem umas das outras podem ser feitas ao mesmo tempo.

### Projeto do zero

**Diga:** "Tive uma ideia: perder de propósito para um rei mimado. Já existe um jogo assim?" ou "Quero fazer um jogo de..."

```mermaid
flowchart TD
    A["Ideia<br>gd-idea procura jogos parecidos"] --> B["Conceito e regras<br>gd-concept, gd-core-loop"]
    B --> C["Protótipo feio e jogável<br>game-task"]
    C --> D{"Quem testou gostou?<br>gd-playtest"}
    D -->|"Não"| B
    D -->|"Sim"| E["Escopo e base técnica<br>gd-scope, game-architecture"]
    E --> F["Entregas e tarefas<br>game-milestones"]
    F --> G["Construir uma tarefa por vez<br>game-task"]
    G --> H{"Joga do começo ao fim?"}
    H -->|"Ainda não"| G
    H -->|"Sim"| I["Publicar<br>game-release, store-steam, store-epic, store-xbox"]
    I --> J["Vida depois do lançamento<br>game-improve, game-fix"]
```

- **Você decide:** a ideia, o tempo que tem e o que muda depois do teste.
- **Sai disso:** `docs/` criado, um protótipo cedo e o jogo em pedaços jogáveis.
- **Dica:** não faça a arte antes de o protótipo ser aprovado. É o que mais causa retrabalho.

### Projeto que já existe

**Diga:** "Esse projeto já está começado. Adota ele para as skills."

```mermaid
flowchart TD
    A["game-adopt analisa sem mudar nada<br>versão, cenas, código, testes, histórico"] --> B["Mostra o que achou<br>e pergunta o que você quer agora"]
    B --> C["Cria docs/ com o survey<br>e o design que o jogo já tem"]
    C --> D["Separa o que encontrou"]
    D --> E["Pendência que ainda vale<br>vira tarefa"]
    D --> F["Defeito<br>vira correção"]
    D --> G["Ideia<br>vai para melhorias"]
    E --> H["game-maestro indica o próximo passo"]
    F --> H
    G --> H
```

- **Você decide:** o que quer fazer com o jogo e se as deduções sobre o design estão certas.
- **Sai disso:** `docs/technical/survey.md`, `docs/design/game.md` e as primeiras fichas.
- **Seguro:** a adoção só escreve em `docs/` e no `CHANGELOG.md`. O jogo não muda.
- **Opcional:** "Audita o código inteiro" usa a parceira `ponytail-audit` e lista o que está errado ou sobrando.

### Melhoria

**Diga:** "Lancei faz um mês. O que melhoro primeiro?" Se já sabe o que quer, diga direto: "Põe um botão de acelerar a onda."

```mermaid
flowchart TD
    A{"Já sabe o que quer?"}
    A -->|"Não"| B["game-improve junta avaliações,<br>testes, ideias e dívida técnica"]
    B --> C["Nota por alcance,<br>efeito e esforço"]
    C --> D["Escolhe pouco:<br>1 grande e 2 ou 3 pequenas"]
    D --> M{"Mexe em pilar do jogo<br>ou nos saves?"}
    A -->|"Sim"| M
    M -->|"Sim"| X["game-change mede o impacto<br>e você confirma"]
    X --> T["game-task<br>uma tarefa, com critério de aceite"]
    M -->|"Não"| T
    T --> S["Subagentes constroem e revisam"]
    S --> R["game-release publica a versão"]
    R --> V["Uma ou duas semanas depois:<br>funcionou? Comece outra volta"]
```

- **Você decide:** quais itens entram e como saber se deu certo.
- **Sai disso:** `docs/improvements.md` com o que entra, o que fica para depois e o motivo.
- **Assunto específico:** peça direto. "O jogo cai para 40 quadros na onda 10" vai para `code-performance`; "a torre laser é forte demais", para `gd-balancing`.

### Correção de bug

**Diga:** "O jogo trava quando vendo a torre durante a onda." Ajuda dizer a versão, os passos e a mensagem de erro.

```mermaid
flowchart TD
    A["game-fix abre a ficha C001<br>e dá a gravidade"] --> B{"Consegue repetir o defeito?"}
    B -->|"Não"| C["Pede vídeo, log ou save<br>e põe registro no ponto suspeito"]
    C --> B
    B -->|"Sim"| D["Um pesquisador por hipótese,<br>todos ao mesmo tempo"]
    D --> E["Causa provada"]
    E --> F["Menor conserto na causa,<br>com um teste que falha sem ele"]
    F --> G["O revisor confere:<br>tratou a causa ou escondeu o sintoma?"]
    G -->|"Escondeu"| D
    G -->|"Tratou"| H["Repete os passos no jogo"]
    H --> I{"Já está publicado<br>e é urgente?"}
    I -->|"Sim"| J["Versão só com o conserto<br>game-release"]
    I -->|"Não"| K["Entra na próxima versão"]
```

- **Você decide:** pouca coisa. Confere no jogo e, se for urgente, autoriza a publicação.
- **Sai disso:** `docs/versions/v0.1.0/fixes/C001-...md`, com causa, conserto e prova.
- **Defeito que trava ou apaga progresso** passa na frente de tudo.
- **Funciona como foi escrito, mas é ruim?** Não é bug, é design. A maestro manda para a skill certa.

### Rodada de teste no jogo ao vivo

**Diga:** "Faz uma rodada de teste no jogo." ou "Testa a venda de torre com o jogo rodando."

```mermaid
flowchart TD
    A["Rodada nova<br>até 15 casos, em uma versão só do jogo"] --> B{"Os 4 casos básicos passam?"}
    B -->|"Não"| F
    B -->|"Sim"| C["A IA joga os casos de regra<br>game-tester"]
    B -->|"Sim"| D["Você joga os de sensação<br>som, controle, ritmo"]
    C --> E{"Tudo passou?"}
    D --> E
    E -->|"Não"| F["Cada falha vira uma correção<br>game-fix"]
    F --> G["Rodada seguinte repete o que falhou<br>e os casos básicos"]
    G --> B
    E -->|"Sim"| H["Fecha a rodada<br>com a prova de cada caso"]
```

**Antes da primeira rodada, o plano de testes.** Diga "faz o plano de testes desta versão". A IA pesquisa como o projeto já escreve testes, o que a engine oferece e o que costuma quebrar nesse tipo de jogo. Depois escreve `docs/versions/v0.1.0/test-plan.md`, e um script confere se todo teste tem dono:

| Quem | Executa | Fica anotado em |
|---|---|---|
| Programador (IA) | Teste automático das regras | Arquivo de teste |
| Testador (IA) | Caso de regra com o jogo rodando | Rodada |
| Você | Som, controle, leitura, ritmo | Rodada e correções |
| Jogadores de fora | Se é claro e divertido | `docs/design/playtests/` |

**Sem repetir à toa.** Antes de testar, a IA pergunta a um script o que vale rodar. Ele guarda com quais arquivos cada teste passou:

| Situação | O que acontece |
|---|---|
| Nada do que o teste cobre mudou | Pula |
| Mudou, e o teste é rápido | Roda a cada onda |
| Mudou, e o teste é demorado | Roda uma vez por dia, no fim da entrega e antes de publicar |
| Risco alto, e mudou um arquivo dele | Roda junto da tarefa, mesmo demorado |
| Falhou na última vez | Roda até passar |

**Demorado** é todo teste que precisa rodar o jogo, a interface ou uma tela: os ao vivo, os de PlayMode e os Functional Tests, sempre. **Rápido** é o automático que não abre o jogo. O script também lê o relatório de testes da Unity ou da Unreal, guarda o tempo de cada um e aponta pelo nome os que levam 2 segundos ou mais. Para ver a lista: "quais testes são os mais pesados?".

O intervalo dos demorados é o `slow_tests_days`. Na rodada seguinte voltam só o que falhou e os básicos rápidos; jogar até o fim volta depois de um defeito grave ou antes de publicar. Se você pedir um teste, ele roda sempre.

**Anotar jogando, na Unity.** Diga "instala o painel de anotações". Com o jogo rodando, aperte **F8**, escreva o que aconteceu e dê Enter. Vira uma ficha de correção em `docs/`, com imagem, cena, commit, máquina e erros do log, sem a IA aberta. Funciona no editor e no **jogo compilado**, se a build for feita com *Development Build* marcado. Depois diga "conserta o que anotei".

- **Você decide:** o que testar e se a sensação está boa. A IA diz se funciona, não se é divertido.
- **Sai disso:** `docs/versions/v0.1.0/rounds/R01-nome.md`, com passos, esperado, resultado e prova.
- **Regra:** nada é consertado no meio da rodada, e "ok" não vale como prova. Depois de 3 rodadas sem passar, a IA para e pergunta.
- **Precisa:** do editor aberto e conectado. Na Unity 6 ou mais nova, pela CLI oficial; na Unreal 5.8 ou mais nova, pelo MCP da Epic. Sem conexão, a IA guia e você joga.
- **Não achei comando oficial de apertar tecla** nas duas engines. Na Unity, a IA usa o Input System; na Unreal, o jogo precisa de um pequeno comando de teste.

### Configuração do projeto

No estilo do BMAD, dois arquivos dizem como a IA pensa, responde e escreve código. O instalador cria os dois e faz três perguntas: nome, idioma e experiência. Se o projeto já usa o BMAD, ele aproveita nome, idiomas e nível de lá.

| Arquivo | Guarda | Vai no git |
|---|---|---|
| `.skills-jogo/config.toml` | O que é do projeto: documentos, código e equipe | Sim |
| `.skills-jogo/config.user.toml` | O que é só seu. Vence o do projeto | Não |

O padrão é **pensar em inglês, responder em português e escrever todo o código em inglês**, com comentários, testes, diagramas e commits. O texto que o jogador lê segue o idioma do jogo:

| Chave | Padrão | O que muda |
|---|---|---|
| `working_language` | English | Raciocínio, buscas e conversa entre subagentes |
| `communication_language` | Português (Brasil) | O que a IA fala com você |
| `document_output_language` | Português (Brasil) | Texto dos arquivos em `docs/`. Os nomes são sempre em inglês |
| `identifier_language` | English | Nomes de classes, métodos e variáveis |
| `comment_language`, `test_language`, `diagram_language` | English | Comentários, testes e textos dos diagramas |
| `commit_language` | English | Mensagens de commit |
| `game_text_language` | `project` | Textos que o jogador lê. Segue os idiomas do próprio jogo: arquivos de tradução, textos na tela ou o que o design diz |
| `length` | `short` | Tamanho da resposta: `short`, `normal`, `detailed` |
| `show_code` | `excerpt` | Código na resposta: `none`, `excerpt` (só o trecho), `full` |
| `explain_code` | `why` | Explicação do código: `none`, `why`, `step-by-step` |
| `comments` | `why` | Comentários: `none`, `why`, `all-public` |
| `diagrams` | `systems` | Diagrama Mermaid no plano: `none`, `systems` (sistema ou fluxo novo), `always` |
| `user_skill_level` | `intermediate` | `beginner`, `intermediate`, `expert` |
| `max_programmers`, `review_rounds` | 4 e 3 | Programadores ao mesmo tempo e idas e voltas com o revisor |
| `test_rounds` | 3 | Rodadas de teste seguidas sem passar antes de parar e perguntar |
| `slow_tests_days` | 1 | De quantos em quantos dias repetir os testes demorados |
| `lean_code` | `true` | Usar o `ponytail` |
| `partners` | `latest` | Skills de outros autores: `latest`, a última publicada, ou `checked`, a conferida |
| `list` | `short` | Lista de skills curta, para gastar menos tokens, ou `full` |

Edite o arquivo ou peça na conversa: "quero respostas mais longas", "comentários em português". O que você pede na hora sempre vence. O idioma do raciocínio é uma instrução: o modelo costuma seguir, mas não há como obrigar.

### Outros pedidos

| Você quer | Diga |
|---|---|
| Continuar | "Retoma o jogo. Qual é o próximo passo?" |
| Mudar de ideia | "Quero tirar o crafting e pôr cartas." |
| Criar a história | "Cria uma história de uma hora para o jogo do rei mimado." |
| Criar uma fase | "Faz a primeira fase e confere se dá para terminar." |
| Fazer a arte | "Faz uma moeda girando no AniCraft e a folha de sprites." |
| Revisar código | "Revisa o código da torre e escreve os testes." |
| Enxugar código | "O que dá para tirar desse código?" |
| Ligar raytracing | "Vale a pena raytracing neste jogo? Liga nos reflexos." |
| Ganhar desempenho com IA | "Coloca DLSS e FSR com menu de opções." |
| Fazer em VR ou RA | "Quero levar esse jogo para o Quest." |
| Publicar | "Quero lançar na Steam em março. Dá tempo?" |

### Duas trilhas

- **Rápida**: jogo de dias ou semanas. O design inteiro cabe em `docs/design/game.md`, e as tarefas ficam soltas.
- **Completa**: meses, ou muitos sistemas. Um documento por assunto, e tarefas agrupadas em entregas jogáveis.

Dá para começar na rápida e passar para a completa.

## 4. A equipe de subagentes

A conversa principal coordena. Quem trabalha são os subagentes, vários ao mesmo tempo:

```mermaid
flowchart TD
    A["Tarefa, correção ou melhoria"] --> P["game-researcher, até 4 juntos<br>Haiku"]
    P --> L["game-planner escreve o plano<br>Opus"]
    L --> C{"plan.py confere"}
    C -->|"Falta algo"| L
    C -->|"Certo"| O["Onda: até 4 game-programmer juntos<br>Sonnet, esforço alto"]
    O --> T["Compila, testa e grava no git"]
    T --> W{"Tem outra onda?"}
    W -->|"Sim"| O
    W -->|"Não"| R["game-reviewer procura defeito<br>Sonnet, esforço alto"]
    R -->|"Achou"| O
    R -->|"Aprovado"| X["game-tester joga e registra a prova<br>Sonnet, esforço alto"]
    X -->|"Falhou"| O
    X -->|"Passou"| J["Você confere a sensação<br>e aceita"]
```

| Subagente | Modelo | Faz |
|---|---|---|
| `game-researcher` | Haiku | Responde uma pergunta, com fonte. Uma delas é sempre: o que já existe para isso? |
| `game-planner` | Opus | Escreve o plano detalhado em `docs/versions/v0.1.0/plans/T012.md` |
| `game-programmer` | Sonnet, esforço alto | Faz um pacote do plano, sem tocar no arquivo dos outros |
| `game-reviewer` | Sonnet, esforço alto | Procura defeito no resultado, sem ter visto a construção |
| `game-tester` | Sonnet, esforço alto | Testa o jogo rodando e anota o que viu. Um por vez, porque o editor é um só |

Se a parceira [`ponytail`](https://github.com/DietrichGebert/ponytail) estiver instalada, o planejador e o programador a usam para escrever só o código necessário, e o revisor para apontar o que sobra.

**O plano diz** o que vai ser desenvolvido, como será, como será testado e o critério de aceite. O trabalho é dividido em pacotes, cada um dono dos seus arquivos. Antes de construir, um script confere tudo e monta as ondas:

```
$ cd docs/versions/v0.1.0/plans
$ uv run ../../../../.claude/skills/game-maestro/scripts/plan.py check T012.md T013.md
Plano certo: 4 pacote(s), 0 feito(s).

Onda 1: 3 programador(es) ao mesmo tempo
  T012-P1  Vida do drone
  T012-P2  Mira
  T013-P2  Botão de vender

Onda 2: 1 programador(es)
  T013-P1  Venda da torre  (mexe em Assets/Torre/Torre.cs, que é de T012-P2)
```

Cada plano é de uma funcionalidade. Aqui, atirar (T012) e vender (T013) andam juntos. Ele recusa plano com mais de 3 pacotes ou 10 critérios, critério sem teste, critério que nenhum pacote entrega ou dependência em círculo. Dois pacotes no mesmo arquivo, ou dois no editor, nunca caem na mesma onda.

### Usar as skills é obrigatório

- **Regra do projeto:** o `CLAUDE.md` e o `AGENTS.md` mandam abrir a maestro antes de começar e a skill do assunto antes de cada trabalho. Só você pode dispensar, dizendo na conversa.
- **Dentro do subagente:** no Claude Code, o programador e o revisor já recebem a skill de qualidade da linguagem, e o testador, a de rodadas. Não depende de ele lembrar. O Antigravity recebe a mesma lista, mas a documentação dele não diz se o conteúdo entra sozinho. O OpenCode não tem esse recurso, então vale o texto do subagente.
- **No plano:** todo pacote diz qual skill usar. O `plan.py` recusa pacote sem skill, `none` sem motivo e nome que não está instalado.
- **No fim:** um pacote só fica pronto com a skill anotada em `used`, e o revisor confere o código pelas regras dela.
- **Exceções:** pergunta ou conversa, e assunto sem skill nenhuma, com o motivo escrito.

Isso obriga pelo texto e pelos scripts. Nenhuma ferramenta garante que um modelo siga cada linha do que leu, e é por isso que há um revisor.

**Trocar o modelo:** edite `model:` no arquivo do subagente. O instalador não desfaz a sua troca.

- **OpenCode:** o instalador pergunta ao próprio OpenCode quais modelos você tem e usa o mais novo de cada família.
- **Antigravity:** só aceita níveis, não nomes. Pesquisa usa `flash`; o resto, `pro`.
- **Custo:** a espera diminui, mas o total de tokens pode subir, porque cada subagente lê o que precisa por conta própria.

## 5. Detalhes da instalação

O instalador cuida do uv, do Python e das skills, e leva poucos segundos.

### Onde fica em cada agente

| Agente | `--para` | Skills | Subagentes | Instruções |
|---|---|---|---|---|
| Claude Code | `claude` | `.claude/skills/` | `.claude/agents/` | `CLAUDE.md` |
| OpenCode | `opencode` | `.agents/skills/` | `.opencode/agents/` | `AGENTS.md` |
| Antigravity | `agy` | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` |

OpenCode e Antigravity dividem a mesma pasta de skills. Se o seu projeto já tem um `CLAUDE.md` com regras, o `AGENTS.md` manda ler esse arquivo também, porque o OpenCode ignora o `CLAUDE.md` quando existe um `AGENTS.md`.

### Opções

Sem opções, ele pergunta. Para já dizer tudo, ponha as opções no fim:

```bash
curl -fsSL https://github.com/SawCunha/skills-jogo/releases/latest/download/install.sh | sh -s -- --para claude,agy
```

```powershell
& ([scriptblock]::Create((irm https://github.com/SawCunha/skills-jogo/releases/latest/download/install.ps1))) --para claude,agy
```

| Opção | Faz |
|---|---|
| `PASTA` | Instala em outra pasta, e não na atual |
| `--para claude,opencode,agy` | Escolhe os agentes. `todos` também vale |
| `--engine unity` ou `unreal` | Para pasta nova, ainda sem projeto |
| `--parceiras` | Lista cada skill de outros autores e sai |
| `--pular PACOTE` | Deixa pacotes de fora |
| `--sem-parceiras` | Não baixa nada de outros autores |
| `--simular` | Mostra o que faria, sem mudar nada |
| `--conferir` | Diz se está tudo certo, sem mudar nada |
| `--remover` | Desfaz a instalação. `docs/` e o jogo ficam |
| `--sim` | Não pergunta nada |

Ele baixa sempre a última [versão publicada](https://github.com/SawCunha/skills-jogo/releases), mesmo rodando de um clone. Para outra versão publicada, defina `SKILLS_JOGO_VERSAO=v1.2.0`.

**Atualizar** é rodar o mesmo comando de novo. Ele lembra as escolhas. Skill que você editou vai para `.skills-jogo/previous/`, nunca é apagada.

Prefere ler o código antes? Baixe o `skills-jogo.zip` na [página da versão](https://github.com/SawCunha/skills-jogo/releases/latest).

### Só as deste conjunto, com o `npx skills`

Se você já usa o instalador comum de skills, este repositório funciona com ele. Ele lê o repositório, não a versão publicada, e as de outros autores não vêm junto:

```bash
npx skills add SawCunha/skills-jogo -a claude-code -a opencode -a antigravity
```

### Só no Claude Code: como plugin

Dentro do Claude Code, um comando instala para todos os seus projetos. O plugin também lê o repositório, não a versão publicada:

```
/plugin install game --marketplace SawCunha/skills-jogo
```

As 62 skills entram com o prefixo do plugin, como `/game:gd-idea`. O Claude Code corta descrições quando a lista é longa: se ele não achar uma skill sozinho, chame pelo nome ou ponha `"skillListingBudgetFraction": 0.05` no `settings.json`. As skills de outros autores não vêm no plugin, só no instalador. Escolha um dos dois, para não ter duas maestros.

### O que ele põe no projeto

| Lugar | O quê |
|---|---|
| `.claude/skills/`, `.agents/skills/` | Todas as skills, na pasta de cada agente escolhido |
| `.claude/agents/`, `.opencode/agents/`, `.agents/agents/` | Os 5 subagentes, no formato de cada agente |
| `CLAUDE.md`, `AGENTS.md` | Um bloco marcado que aponta para a maestro. O resto do arquivo não muda |
| `.claude/settings.json` | Só no Claude Code: `skillListingBudgetFraction`, para nenhuma descrição ser cortada da lista |
| `.skills-jogo/install.json` | Versão e escolhas. Vai no git |
| `.skills-jogo/config.toml` | Idiomas, código e equipe. Vai no git |
| `.skills-jogo/config.user.toml` | As suas preferências. Não vai no git |
| `.skills-jogo/licenses/` | A licença de cada pacote de outro autor. Vai no git |
| `.gitignore` | Três linhas |

Ele não toca em `Assets/`, `Content/`, `Source/` nem `ProjectSettings/`. O uv e o Python ficam na sua pasta pessoal.

### Skills de outros autores

Na Unity são 13 pacotes com 88 skills; na Unreal, 15 com 106. Das 62 deste conjunto, ele instala só as que servem para a sua engine. Para ver uma por uma: `--parceiras`.

| Pacote | De quem | Engine | Para |
|---|---|---|---|
| `unity-oficial` | **Unity, oficial** | Unity | guia oficial da Unity: índice com 38 assuntos de código, física, build e editor |
| `epic-oficial` | **Epic Games, oficial** | Unreal | controlar o Unreal Editor por MCP |
| `unreal-cpp` | quodsoler | Unreal | C++ na Unreal: jogabilidade, IA, rede, interface |
| `gamedev` | gamedev-skills | as duas | gêneros de jogo, interface, som, salvamento e lojas |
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
- São baixadas com git, na **última versão que o autor publicou**. Rodar o instalador de novo atualiza. Onze dos 21 pacotes não publicam versões que sirvam: destes, vem o estado atual do repositório.
- Se a versão nova não baixar ou perder alguma skill, entra a que este conjunto conferiu, e o instalador avisa.
- Texto novo de outro autor entra sem ter sido lido antes, e a IA o segue como instrução. Para usar só as versões conferidas, ponha `partners = "checked"` em `.skills-jogo/config.toml` e rode o instalador.
- Só as pastas das skills são copiadas: nenhum plugin ou gancho é ativado.
- Quando uma tem erro conhecido, entra uma nota no começo do `SKILL.md` dela.
- As do Pixelorama ganham o prefixo `pixelorama-`, porque os nomes originais (`fix`, `review`, `export`) se confundem com outros comandos.
- Do `ponytail` entram 4 das 7. Os subagentes o chamam pelo nome, porque ele não costuma se ativar sozinho quando é instalado só como arquivo. Fica de fora a `ponytail-task-to-pr`, que envia código para o GitHub por conta própria.
- `router` e `game-loop`, do `gamedev`, ficam de fora: elas também conduzem o projeto e brigariam com a maestro.

**Custo:** a lista de nomes e descrições entra em toda conversa. O instalador encurta as descrições, menos as de 10 skills de entrada, e a lista fica com cerca de 5 mil tokens, tanto na Unity quanto na Unreal. Sem isso seriam 16 e 21 mil. Nada é escondido: todas continuam instaladas e chamáveis pelo nome, e a busca da maestro lê a descrição inteira. Em troca, o agente acerta menos sozinho, sem a maestro. Para voltar atrás, ponha `list = "full"` em `.skills-jogo/config.toml` e rode o instalador de novo.

### Ligar o Claude ao editor

Isto o instalador **não** faz, porque muda programas e o projeto. Peça: *"Confere se o meu ambiente está pronto para este jogo."* A `game-tools` mostra o que falta e o comando:

| | O que precisa |
|---|---|
| Unity | **Unity CLI** e o pacote **Pipeline** |
| Unreal | Plugins **ModelContextProtocol** e **AllToolsets** |

### No app do Claude

No Claude pela web, no celular ou no computador, use **um** arquivo: [`game-maestro.skill`](https://github.com/SawCunha/skills-jogo/releases/latest/download/game-maestro.skill). Ele traz as 62 skills dentro de uma só, como guias, e ocupa uma linha na lista. Se você já tem a `jogo-maestro` antiga ali, apague-a: o nome mudou e as duas ficariam juntas.

Peça do mesmo jeito: "tive uma ideia de jogo, já existe?", "revisa esse código C#". O Claude abre só o guia daquele assunto.

O que muda na web: o Claude não mexe no seu editor, então entrega passo a passo, scripts e arquivos para você levar ao projeto. E os arquivos de uma conversa não passam para outra: guarde a pasta `docs` e anexe de novo, ou coloque-a em um Projeto do Claude.

Prefere skills separadas? Baixe [`separate-skills.zip`](https://github.com/SawCunha/skills-jogo/releases/latest/download/separate-skills.zip): cada `.skill` dentro dele instala uma.

## 6. Como a maestro escolhe a skill

O agente já vê o nome e a descrição de cada skill e pode chamar a certa sozinho. Você também: é só usar o nome.

Em dúvida, a maestro pergunta a um script, que lê os cabeçalhos no disco e responde em poucas linhas:

```bash
uv run .claude/skills/game-maestro/scripts/route.py search "salvar progresso" --engine unity
```

Ele devolve até 3 opções. A escolhida vai para `skills:` na ficha da tarefa, e a próxima conversa não procura de novo. A economia que mais pesa é sua: **uma tarefa por conversa**, porque o que foi lido fica no contexto até o fim.

## 7. As 62 skills

**Condução e processo**
- `game-maestro`: situação, próximo passo e skill certa
- `game-adopt`: analisa um projeto existente, inclusive vindo do BMAD, e o converte
- `game-tools`: prepara computador, editor e plugins
- `game-architecture`: base técnica e regras do código
- `game-milestones`: divide o plano em entregas e tarefas
- `game-task`: faz uma tarefa, do preparo à evidência
- `game-test-rounds`: plano de testes com dono, rodadas com o jogo rodando, até uma passar
- `game-fix`: conserta um defeito e evita que volte
- `game-change`: muda o rumo sem perder o fio
- `game-release`: prepara e publica uma versão
- `game-improve`: escolhe o que melhorar

**Código**
- `code-quality-csharp`, `code-quality-cpp`: convenção, revisão, análise automática, travamentos e defeito que só aparece no jogo empacotado
- `code-tests-unity`, `code-tests-unreal`: o que testar, qual tipo de teste e como rodar
- `code-performance`: meta em milissegundos, gargalo e comparação antes e depois
- `code-documentation`: comentário, README e registro de decisão

**VR e realidade aumentada**
- `xr-vr`: conforto, locomoção, texto, desempenho e teste sem o aparelho
- `xr-ar`: celular e headset com passthrough, superfície, âncora e privacidade da câmera

**Lojas**
- `store-steam`, `store-epic`, `store-xbox`: cadastro, prazos, página, envio e revisão de cada uma

**Arte 2D**, com programas grátis
- `art-direction-2d`: estilo, paleta, tamanhos e lista de peças
- `art-tools-2d`: Craft Apps do ArtCraft, Krita, Pixelorama, LDtk e outros
- `art-pixel`, `art-painting-2d`: sprite em pixels, arte pintada e vetor
- `art-animation-2d`: quadro a quadro e por peças
- `art-background-2d`, `art-ui-2d`: tiles, fundos, ícones e painéis
- `art-import-2d`: conferência, folha de sprites e importação

**História e fases 2D**
- `gd-story`: do problema do personagem às cenas por fase
- `gd-levels-2d`: pulo, telas, segredos e simulador que diz se dá para terminar

**Gráficos**
- `graphics-upscaling`: DLSS, FSR, XeSS, TSR, STP, MetalFX e geração de quadros
- `graphics-raytracing`: o que vale ligar, custo, ruído, diferenças entre NVIDIA, AMD, Intel e outras placas, e alternativa para quem não tem
- `graphics-directx12`: Agility SDK, Shader Model 6.10, DXR 1.2, fim do engasgo de shader
- `graphics-vulkan`: Linux, Steam Deck, Android e recursos do Vulkan 1.4

**Game design**
- `gd-idea`: pesquisa se já existe algo parecido, em lojas, GitHub, jams e jogos em desenvolvimento, e constrói versões da ideia
- `gd-concept`, `gd-core-loop`, `gd-scope`, `gd-balancing`, `gd-economy`, `gd-difficulty`, `gd-tutorial`, `gd-level-design`, `gd-narrative`, `gd-playtest`

**Editor da Unity**
- `unity-editor-scene-prefabs`, `-blockout`, `-terrain`, `-camera`, `-lighting`, `-timeline`, `-ai-behavior`, `-visual-scripting`

**Editor da Unreal**
- `unreal-editor-blockout`, `-landscape`, `-pcg`, `-world`, `-sequencer`, `-lighting`, `-data`

## 8. Como fica o projeto

```
meu-jogo/
├── CLAUDE.md, AGENTS.md          instruções de cada agente
├── .claude/, .agents/, .opencode/   skills e subagentes
├── .skills-jogo/                 configuração, escolhas da instalação e licenças
├── CHANGELOG.md
├── docs/
│   ├── STATUS.md                 fase, versão atual e decisões que valem
│   ├── improvements.md           ideias ainda não escolhidas
│   ├── design/                   o que o jogo é hoje: game.md, ou um arquivo por assunto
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
│           ├── plans/            T001.md, o plano dos subagentes
│           └── release.md
└── Assets/ (Unity) ou Content/ (Unreal)
```

Pastas, arquivos, chaves e estados têm sempre nome em inglês. O texto, com os títulos, segue o `document_output_language` da configuração.

Cada ficha tem o próprio estado. Não existe um quadro à parte para manter: o `project.py` lê as fichas e calcula a situação.

### Uma pasta por versão, para gastar menos

A IA e os scripts leem só a versão atual. As anteriores ficam guardadas e só são consultadas quando a tarefa precisa. Os comandos abaixo a própria IA usa; você só pede.

```bash
P=.claude/skills/game-maestro/scripts/project.py      # ou .agents/skills/...
uv run $P status                  # só a versão atual
uv run $P version v1.2.0          # fecha a atual e abre outra
uv run $P search "rota drone"     # procura nas anteriores, em poucas linhas
```

Ao abrir uma versão, o que terminou fica na pasta antiga, com um `summary.md`, e o que está aberto passa junto. O histórico de fases sai do `STATUS.md` e vai para esse resumo. O script também avisa quando um arquivo lido toda hora passa de 200 linhas.

### Projeto com os nomes antigos

Se o seu `docs/` tem `ESTADO.md`, ele é de antes da 1.2.0. Faça um commit e peça "converte o docs para o formato novo", ou rode `project.py migrate`. Ele troca pastas, nomes e estados e separa o que já foi publicado do que está aberto. O texto que você escreveu não muda.

## 9. Publicar: quando começar

| Loja | Comece antes | Taxa por jogo | Parte das vendas | O que não dá para apressar |
|---|---|---|---|---|
| Steam | 60 dias | US$ 100 | 30%, menos acima de US$ 10 milhões | 30 dias depois da taxa e 14 de página pública |
| Epic | 60 dias | US$ 100 | 0% até US$ 1 milhão por ano, depois 12% | Cadastro de até 10 dias úteis; multijogador pede build 4 semanas antes |
| Xbox | 4 meses | Nenhuma no cadastro | 12% no PC, 30% no console | Certificação, com reserva para uma reprovação |

Conta, contrato, dados fiscais, pagamento e o clique final são sempre seus.

## 10. Scripts

Todos rodam com `uv run`. Só o `sheet.py` usa uma biblioteca (Pillow), que o uv baixa sozinho.

| Script | Faz |
|---|---|
| `game-maestro/scripts/project.py` | Cria fichas e mostra a situação |
| `game-maestro/scripts/plan.py` | Confere o plano e mostra o que pode ser feito ao mesmo tempo |
| `game-maestro/scripts/testruns.py` | Diz quais testes rodar agora e quais pular, lê os relatórios e lista os mais pesados |
| `game-maestro/scripts/rounds.py` | Cria e confere o plano de testes; cria, registra e fecha as rodadas |
| `game-test-rounds/scripts/panel.py` | Põe e tira o painel de anotações da Unity |
| `game-maestro/scripts/config.py` | Mostra e confere a configuração |
| `game-maestro/scripts/route.py` | Acha a skill certa |
| `game-adopt/scripts/adopt.py` | Analisa e converte um projeto |
| `game-tools/scripts/tools.py` | Mostra o que falta instalar |
| `gd-idea/scripts/search_games.py` | Procura jogos parecidos na Steam, no GitHub e na App Store |
| `gd-levels-2d/scripts/level2d.py` | Mede o pulo e simula se a fase dá para terminar |
| `art-import-2d/scripts/sheet.py` | Confere sprite, monta folha e acha emenda em tile |
| `code-performance/scripts/compare_frames.py` | Compara tempo por quadro e acusa piora |
| `gd-balancing/scripts/cost_curve.py` | Aponta item forte ou fraco demais |
| `gd-economy/scripts/simulate_economy.py` | Simula sobra e falta de recursos |
| `gd-level-design/scripts/check_pacing.py` | Confere o ritmo de uma fase |

## 11. Limites

- Pesquisado em **28/12/2026**: Unity 6.7 LTS e 6.3 LTS, Unreal 5.8 e 5.9. Gráficos e regras de loja mudam rápido: cada skill manda conferir antes de agir.
- Os scripts foram testados em projetos de exemplo. As skills **não** foram executadas dentro da Unity ou da Unreal, nem em um envio real a loja, nem em um headset. Dos programas de arte, só o AniCraft foi testado. Os exemplos de C# e C++ não foram compilados.
- A parceria com o `ponytail` foi avaliada pela leitura das skills e por testes de terceiros, nenhum deles com jogos. O ganho aqui ainda não foi medido.
- O painel de anotações foi compilado com as bibliotecas da Unity 2021, e a parte que grava as fichas foi testada. Ainda não rodou dentro de um editor ou de uma build.
- O fluxo de subagentes foi conferido nos formatos e nos scripts. Ainda não foi usado para construir um jogo de verdade.
- O instalador foi testado com o Claude Code e o OpenCode. No Antigravity, segue as pastas da documentação oficial, sem teste no programa.
- O GitHub Actions testa o instalador no Windows, no macOS e no Linux a cada mudança.
- Sem o editor ligado, as skills entregam o passo a passo, e quem clica é você.
- O que veio de conhecimento geral, e não de documentação, está marcado nas fontes de cada skill.

## 12. Mudar uma skill

Edite em `skills/NOME/` ou `agents/`. Para experimentar antes de publicar, rode do clone com `SKILLS_JOGO_VERSAO=local`:

```bash
SKILLS_JOGO_VERSAO=local sh install.sh ~/projetos/meu-jogo
```

Sem isso, até do clone ele instala a última versão publicada. Escreva em inglês e rode `uv run test_skills.py`, que confere o padrão da Anthropic. Mexeu no instalador ou no `plan.py`? Rode também `uv run test_installer.py`.

### Publicar uma versão

1. Aumente o número em `VERSION`, como `1.3.0`.
2. Escreva o que mudou no `CHANGELOG.md`, em `## 1.3.0 (data)`.
3. Envie para a `main`, direto ou por pull request.

O GitHub Actions testa no Windows, no macOS e no Linux, gera os pacotes, cria a marca `v1.3.0` e publica a página da versão com os arquivos. Se um teste falha, nada é publicado. Se o número não mudou, ele só testa. Os pacotes não ficam no repositório: para gerar no seu computador, `uv run package.py`, na pasta `dist/`.

## 13. Se algo não funcionar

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

## Bases

- https://github.com/gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0): formato e skills parceiras.
- https://github.com/bmad-code-org/bmad-module-game-dev-studio (MIT): inspiração para o trabalho documentado e em fases, aqui simplificado. Nenhum texto foi copiado dos dois.
- https://github.com/DietrichGebert/ponytail (MIT): skills parceiras de código enxuto.
- https://unity.com/pt/blog/games/e-book-for-level-designers: processo de level design.
- Documentação oficial de Unity, Epic, Microsoft, Khronos, NVIDIA, AMD, Intel e Valve, citada em cada skill.
