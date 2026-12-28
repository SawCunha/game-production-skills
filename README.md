# Skills para criar jogos na Unity e na Unreal

São 60 skills que acompanham um jogo do começo ao fim, e depois dele: ideia, plano, construção, publicação, correções e melhorias. Cada uma cuida de um objetivo só. A `jogo-maestro` descobre em que ponto o projeto está e indica a próxima.

Foi feito para uma pessoa ou equipe pequena. Tudo fica documentado em arquivos simples, sem papéis, reuniões ou cerimônias de equipe grande.

**Em uma frase:** você pede em português, a maestro lê os documentos do jogo, escolhe uma skill, faz uma tarefa, registra e diz o próximo passo.

## 1. Instalar

Precisa só de **git** (e git-lfs, para arquivos grandes). O instalador cuida do resto: uv, Python, este conjunto e as skills de outros autores, tudo dentro do projeto do jogo.

```bash
git clone https://github.com/SawCunha/skills-jogo.git
cd skills-jogo
```

Rode o instalador nessa pasta. Se recebeu o zip, extraia tudo e rode na pasta extraída.

**Linux e macOS**

```bash
sh instalar.sh ~/projetos/meu-jogo                    # projeto Unity ou Unreal que já existe
sh instalar.sh ~/projetos/jogo-novo --engine unity    # pasta nova
```

**Windows (PowerShell)**

```powershell
powershell -ExecutionPolicy Bypass -File instalar.ps1 C:\projetos\meu-jogo
```

| Opção | Faz |
|---|---|
| `--simular` | Mostra o que faria, sem mudar nada. Bom para a primeira vez |
| `--economico` | Deixa só a `jogo-maestro` na lista; ela acha as outras na biblioteca. Economiza perto de 8 mil tokens em toda conversa |
| `--sem-parceiras` | Não baixa nada de outros autores |

Pode rodar de novo quando quiser: atualiza sem duplicar. Skill sua que foi alterada é guardada em `.skills-jogo/anterior/`, nunca apagada.

### O que ele põe no projeto

| Lugar | O quê |
|---|---|
| `.claude/skills/` | As 60 skills deste conjunto. No modo econômico, só a `jogo-maestro` |
| `.claude/settings.json` | Uma linha, `skillListingBudgetFraction`, que aumenta o espaço da lista de skills. Sem ela, o Claude Code corta descrições quando há muitas |
| `.skills-jogo/biblioteca/` | As skills de outros autores, que a maestro acha quando precisa. Não aparecem em `/skills`. Fica fora do git |
| `CLAUDE.md` | Um bloco marcado que aponta para a maestro. O resto do arquivo não muda |
| `.gitignore` | Duas linhas |

Ele não toca em `Assets/`, `Content/`, `Source/` nem `ProjectSettings/`. O uv e o Python ficam na sua pasta pessoal.

### Skills de outros autores

Cada uma é baixada em uma versão fixa, a que foi conferida, e não na mais nova:

| Pacote | De quem | Para |
|---|---|---|
| unity-agent-plugin | **Unity, oficial** | Unity: 38 guias de código e editor |
| unreal-engine-skills-for-claude-code | **Epic, oficial** | Unreal: controle do editor por MCP |
| dotnet/skills | **Microsoft, oficial** | Refatorar C# e revisar testes |
| meta-quest/agentic-tools | **Meta, oficial** | VR e realidade mista |
| quodsoler/unreal-engine-skills | Comunidade | 31 skills de C++ na Unreal |
| awesome-gamedev-agent-skills | Comunidade | Interface, som, gêneros, salvamento, lojas |
| unity-dev e unity-claude-skills | Comunidade | C#, testes, desempenho, ECS e Burst |
| testland/qa | Comunidade | Testes e medição de jogos |
| n-n-code, everything-claude-code, low-level-dev-skills | Comunidade | Revisão, testes e análise de C++ |
| pixelorama-mcp-skills e claude-dev-suite | Comunidade | Pixel art e 2D na Unity |
| awesome-copilot e agent-skills | Comunidade | Comentário XML e registro de decisão |

Quando uma delas tem um erro conhecido, o `rota.py` avisa na hora de indicar. Só as pastas de skills são usadas: nenhum plugin, gancho ou instalador desses pacotes é ativado.

### Ligar o Claude ao editor

Isto o instalador **não** faz, porque muda programas e o projeto. Peça: *"Confere se o meu ambiente está pronto para este jogo."* A `jogo-ferramentas` mostra o que falta e o comando:

| | O que precisa |
|---|---|
| Unity | **Unity CLI** e o pacote **Pipeline** |
| Unreal | Plugins **ModelContextProtocol** e **AllToolsets** |

### No app do Claude

No Claude pela web, no celular ou no computador, use **um** arquivo: `claude-web/jogo-maestro.skill`. Ele traz as 60 skills dentro de uma só, como guias, e ocupa uma linha na lista. Se você já tem a `jogo-maestro` instalada ali, ele fica no lugar dela.

Peça do mesmo jeito: "tive uma ideia de jogo, já existe?", "revisa esse código C#". O Claude abre só o guia daquele assunto.

O que muda na web: o Claude não mexe no seu editor, então entrega passo a passo, scripts e arquivos para você levar ao projeto. E os arquivos de uma conversa não passam para outra: guarde a pasta `docs` e anexe de novo, ou coloque-a em um Projeto do Claude.

Prefere skills separadas? Cada arquivo de `pacotes-skill` instala uma.

## 2. Usar

Peça em português comum. Se a skill não for chamada, use `/jogo-maestro`.

| Você quer | Diga |
|---|---|
| Pesquisar a ideia | "Tive uma ideia: perder de propósito para um rei mimado. Já existe?" |
| Começar | "Quero fazer um jogo em que você perde de propósito para um rei mimado." |
| Trazer um jogo que já existe | "Esse projeto já está começado. Adota ele para as skills." |
| Continuar | "Retoma o jogo. Qual é o próximo passo?" |
| Corrigir | "O jogo trava quando vendo a torre durante a onda." |
| Mudar de ideia | "Quero tirar o crafting e pôr cartas." |
| Melhorar | "Lancei faz um mês. O que melhoro primeiro?" |
| Ganhar desempenho com IA | "Coloca DLSS e FSR com menu de opções." |
| Criar a história | "Cria uma história de uma hora para o jogo do rei mimado." |
| Criar uma fase | "Faz a primeira fase e confere se dá para terminar." |
| Fazer a arte | "Faz uma moeda girando no AniCraft e a folha de sprites." |
| Revisar código | "Revisa o código da torre e escreve os testes." |
| Acelerar | "O jogo cai para 40 quadros na onda 10." |
| Fazer em VR ou RA | "Quero levar esse jogo para o Quest." |
| Publicar | "Quero lançar na Steam em março. Dá tempo?" |

### O ciclo

| | Fase | O que sai | Skills |
|---|---|---|---|
| **Início** | `ideia` | Conceito, loop e protótipo testado | `gd-ideia`, `gd-conceito`, `gd-loop-mecanicas`, `gd-playtest` |
| | `plano` | Escopo, base técnica e entregas | `gd-escopo-producao`, `jogo-arquitetura`, `jogo-entregas` |
| **Meio** | `construcao` | Uma tarefa por vez, com evidência | `jogo-tarefa` com as de design, editor, gráficos e código |
| **Fim** | `lancamento` | Build conferido e publicado | `jogo-lancamento`, `loja-steam`, `loja-epic`, `loja-xbox` |
| **Depois** | `evolucao` | Correções e melhorias em versões | `jogo-melhoria`, `jogo-correcao` |
| | `encerrado` | Registro do que ficou | `jogo-maestro` |

Correção (`jogo-correcao`) e mudança de rumo (`jogo-mudanca`) valem em qualquer fase.

### Duas trilhas

- **Rápida**: jogo de dias ou semanas. O design inteiro cabe em `docs/design/jogo.md`, e as tarefas ficam soltas.
- **Completa**: meses, ou muitos sistemas. Um documento por assunto, e tarefas agrupadas em entregas jogáveis.

Dá para começar na rápida e passar para a completa.

## 3. Como fica o projeto

```
meu-jogo/
├── CLAUDE.md
├── .claude/skills/               as 60 skills
├── .skills-jogo/                 biblioteca, fora do git
├── CHANGELOG.md
├── docs/
│   ├── ESTADO.md                 fase, trilha e versão
│   ├── design/                   jogo.md, ou um arquivo por assunto
│   ├── tecnico/                  arquitetura.md e, se adotado, raio-x.md
│   ├── producao/
│   │   ├── entregas/             E01-...md
│   │   ├── tarefas/              T001-...md
│   │   ├── correcoes/            C001-...md
│   │   └── mudancas/             M001-...md
│   ├── lancamentos/              v1.0.0.md
│   └── melhorias.md
└── Assets/ (Unity) ou Content/ (Unreal)
```

Cada ficha tem o próprio estado. Não existe um quadro à parte para manter: o `projeto.py` lê as fichas e calcula a situação.

```bash
uv run .claude/skills/jogo-maestro/scripts/projeto.py situacao
```

## 4. Como a maestro acha outras skills sem gastar tokens

Ler todas as skills parceiras para escolher uma custaria centenas de milhares de tokens. Aqui, quem lê é um script, no disco:

1. **Preparação da tarefa.** A maestro pergunta: `rota.py buscar "salvar progresso" --engine unity`.
2. **Busca.** O script compara o assunto com o índice `rotas.csv` e com o cabeçalho de cada skill.
3. **Resposta.** Até 3 opções, cada uma com nome, descrição curta e `chamar` (instalada) ou `ler` (na biblioteca, com o caminho).
4. **Execução.** O Claude abre **só** a escolhida, no máximo duas por tarefa.
5. **Registro.** O nome vai para `skills:` na ficha. A próxima conversa não procura de novo.

Medido com as bibliotecas acima e este conjunto instalados (estimativa de 3,5 caracteres por token):

| Forma | Tokens |
|---|---|
| Abrir todas as skills para escolher | cerca de 700 mil |
| Ler só os cabeçalhos no contexto | cerca de 20 mil |
| Resposta do `rota.py` | cerca de 70 a 250 |

Depois vem o custo da skill escolhida, em geral de 2 a 10 mil. A outra metade da economia é sua: **uma tarefa por conversa**, porque o que foi lido fica no contexto até o fim.

## 5. As 60 skills

**Condução e processo**
- `jogo-maestro`: situação, próximo passo e skill certa
- `jogo-adotar`: analisa um projeto existente, inclusive vindo do BMAD, e o converte
- `jogo-ferramentas`: prepara computador, editor e plugins
- `jogo-arquitetura`: base técnica e regras do código
- `jogo-entregas`: divide o plano em entregas e tarefas
- `jogo-tarefa`: faz uma tarefa, do preparo à evidência
- `jogo-correcao`: conserta um defeito e evita que volte
- `jogo-mudanca`: muda o rumo sem perder o fio
- `jogo-lancamento`: prepara e publica uma versão
- `jogo-melhoria`: escolhe o que melhorar

**Código**
- `codigo-qualidade-csharp`, `codigo-qualidade-cpp`: convenção, revisão e análise automática
- `codigo-testes-unity`, `codigo-testes-unreal`: o que testar, qual tipo de teste e como rodar
- `codigo-desempenho`: meta em milissegundos, gargalo e comparação antes e depois
- `codigo-documentacao`: comentário, README e registro de decisão

**VR e realidade aumentada**
- `xr-vr`: conforto, locomoção, texto, desempenho e teste sem o aparelho
- `xr-ra`: celular e headset com passthrough, superfície, âncora e privacidade da câmera

**Lojas**
- `loja-steam`, `loja-epic`, `loja-xbox`: cadastro, prazos, página, envio e revisão de cada uma

**Arte 2D**, com programas grátis
- `arte-direcao-2d`: estilo, paleta, tamanhos e lista de peças
- `arte-ferramentas-2d`: Craft Apps do ArtCraft, Krita, Pixelorama, LDtk e outros
- `arte-pixel`, `arte-pintura-2d`: sprite em pixels, arte pintada e vetor
- `arte-animacao-2d`: quadro a quadro e por peças
- `arte-cenario-2d`, `arte-interface-2d`: tiles, fundos, ícones e painéis
- `arte-importar-2d`: conferência, folha de sprites e importação

**História e fases 2D**
- `gd-historia`: do problema do personagem às cenas por fase
- `gd-fases-2d`: pulo, telas, segredos e simulador que diz se dá para terminar

**Gráficos**
- `grafico-upscaling`: DLSS, FSR, XeSS, TSR, STP, MetalFX e geração de quadros
- `grafico-directx12`: Agility SDK, Shader Model 6.10, DXR 1.2, fim do engasgo de shader
- `grafico-vulkan`: Linux, Steam Deck, Android e recursos do Vulkan 1.4

**Game design**
- `gd-ideia`: pesquisa se já existe algo parecido, em lojas, GitHub, jams e jogos em desenvolvimento, e constrói versões da ideia
- `gd-conceito`, `gd-loop-mecanicas`, `gd-escopo-producao`, `gd-balanceamento`, `gd-economia`, `gd-dificuldade`, `gd-tutorial`, `gd-level-design`, `gd-narrativa`, `gd-playtest`

**Editor da Unity**
- `unity-editor-cena-prefabs`, `-blockout`, `-terreno`, `-camera`, `-iluminacao`, `-timeline`, `-ia-comportamento`, `-visual-scripting`

**Editor da Unreal**
- `unreal-editor-blockout`, `-paisagem`, `-pcg`, `-mundo`, `-sequencer`, `-iluminacao`, `-dados`

## 6. Publicar: quando começar

| Loja | Comece antes | Taxa por jogo | Parte das vendas | O que não dá para apressar |
|---|---|---|---|---|
| Steam | 60 dias | US$ 100 | 30%, menos acima de US$ 10 milhões | 30 dias depois da taxa e 14 de página pública |
| Epic | 60 dias | US$ 100 | 0% até US$ 1 milhão por ano, depois 12% | Cadastro de até 10 dias úteis; multijogador pede build 4 semanas antes |
| Xbox | 4 meses | Nenhuma no cadastro | 12% no PC, 30% no console | Certificação, com reserva para uma reprovação |

Conta, contrato, dados fiscais, pagamento e o clique final são sempre seus.

## 7. Scripts

Todos rodam com `uv run`. Só o `folha.py` usa uma biblioteca (Pillow), que o uv baixa sozinho.

| Script | Faz |
|---|---|
| `jogo-maestro/scripts/projeto.py` | Cria fichas e mostra a situação |
| `jogo-maestro/scripts/rota.py` | Acha a skill certa |
| `jogo-adotar/scripts/adotar.py` | Analisa e converte um projeto |
| `jogo-ferramentas/scripts/ferramentas.py` | Mostra o que falta instalar |
| `gd-ideia/scripts/buscar_jogos.py` | Procura jogos parecidos na Steam, no GitHub e na App Store |
| `gd-fases-2d/scripts/fase2d.py` | Mede o pulo e simula se a fase dá para terminar |
| `arte-importar-2d/scripts/folha.py` | Confere sprite, monta folha e acha emenda em tile |
| `codigo-desempenho/scripts/comparar_quadros.py` | Compara tempo por quadro e acusa piora |
| `gd-balanceamento/scripts/curva_custo.py` | Aponta item forte ou fraco demais |
| `gd-economia/scripts/simular_economia.py` | Simula sobra e falta de recursos |
| `gd-level-design/scripts/conferir_ritmo.py` | Confere o ritmo de uma fase |

## 8. Limites

- Pesquisado em **28/12/2026**: Unity 6.7 LTS e 6.3 LTS, Unreal 5.8 e 5.9. Gráficos e regras de loja mudam rápido: cada skill manda conferir antes de agir.
- Os scripts foram testados em projetos de exemplo. As skills **não** foram executadas dentro da Unity ou da Unreal, nem em um envio real a loja, nem em um headset. Dos programas de arte, só o AniCraft foi testado. Os exemplos de C# e C++ não foram compilados.
- O `instalar.ps1` foi testado com PowerShell no Linux, não em um Windows de verdade.
- Sem o editor ligado, as skills entregam o passo a passo, e quem clica é você.
- O que veio de conhecimento geral, e não de documentação, está marcado nas fontes de cada skill.

## 9. Mudar uma skill

Edite em `skills/NOME/` e rode `uv run empacotar.py`, que refaz `claude-web` e `pacotes-skill`. Depois rode o instalador de novo no projeto do jogo.

## 10. Se algo não funcionar

| Problema | Tente |
|---|---|
| A skill não é usada | `/jogo-maestro`, com o Claude Code aberto na pasta do jogo |
| Uma skill não aparece em `/skills` | `/reload-skills`. Só a maestro aparece? Rode o instalador de novo, sem `--economico` |
| "Biblioteca vazia" ou download que falhou | Rode o instalador de novo |
| Clonou o projeto em outra máquina | Rode o instalador nele: a biblioteca não vai no git |
| Dois condutores ao mesmo tempo | Não instale `router` nem `game-loop` do pacote da comunidade, nem os agentes do BMAD, junto com a maestro |
| O Claude não mexe no editor | "Confere o meu ambiente" (`jogo-ferramentas`) |
| `uv: command not found` | Instale o uv e abra um terminal novo |

## Bases

- https://github.com/gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0): formato e skills parceiras.
- https://github.com/bmad-code-org/bmad-module-game-dev-studio (MIT): inspiração para o trabalho documentado e em fases, aqui simplificado. Nenhum texto foi copiado dos dois.
- https://unity.com/pt/blog/games/e-book-for-level-designers: processo de level design.
- Documentação oficial de Unity, Epic, Microsoft, Khronos, NVIDIA, AMD, Intel e Valve, citada em cada skill.
