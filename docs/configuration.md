# Configuração do projeto

Idiomas, tamanho das respostas, estilo do código e limites da equipe.

[Voltar ao README](../README.md)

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
| `hooks.resume`, `hooks.git`, `hooks.publish`, `hooks.check`, `hooks.index`, `hooks.team`, `hooks.size` | `true` | O que roda sozinho. [Cada um](automation.md) |
| `game-researcher`, `game-planner`... em `[agents]` | Íris, Otto... | Como cada agente se chama na conversa. [Os nove](team.md#os-nomes) |
| `list` | `short` | Lista de skills curta, para gastar menos tokens, ou `full` |

Edite o arquivo ou peça na conversa: "quero respostas mais longas", "comentários em português". O que você pede na hora sempre vence. O idioma do raciocínio é uma instrução: o modelo costuma seguir, mas não há como obrigar.
