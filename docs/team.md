# A equipe de subagentes

Quem pesquisa, planeja, programa, revisa e testa, e como o trabalho é dividido.

[Voltar ao README](../README.md)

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
| `game-writer` | Sonnet, esforço alto | Escreve uma versão da história, sem ver as dos outros. Três ou quatro ao mesmo tempo |
| `game-story-editor` | Sonnet, esforço alto | Lê a história sem ter escrito, conta o que entendeu e dá um veredito. Ou segue um fio só, caçando furos |
| `game-artist` | Sonnet, esforço alto | Faz uma opção de estilo ou um grupo de peças, sem ver as dos outros |
| `game-art-reviewer` | Sonnet, esforço alto | Olha a arte sem ter feito, mede e compara com a direção aprovada |

## Os nomes

Na conversa, cada agente tem um nome. Troque em `.skills-jogo/config.toml`, na parte `[agents]`, ou peça: "a revisora se chama Clara".

| Nome | Agente | Faz |
|---|---|---|
| Íris | `game-researcher` | Pesquisa |
| Otto | `game-planner` | Planeja |
| Bento | `game-programmer` | Programa |
| Rita | `game-reviewer` | Revisa o que foi construído |
| Téo | `game-tester` | Joga e testa |
| Lia | `game-writer` | Escreve a história |
| Dora | `game-story-editor` | Lê a história e acha furos |
| Nina | `game-artist` | Faz a arte |
| Gil | `game-art-reviewer` | Olha a arte |

O nome é só para conversar. Nos arquivos fica o id, para o registro continuar certo depois de uma troca. No painel da ferramenta aparece o id também.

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

## Falas, arte e protótipos também

Quem faz não confere, e isso vale para tudo, não só para código. Uma cena é escrita por um agente e lida por outro. Um protótipo é feito por um e jogado por outro. A arte é feita por um e olhada por outro.

- **Se a IA for fazer sozinha, ela avisa antes,** com o motivo.
- **Fica registrado** em `docs/versions/VERSÃO/work.csv`: o trabalho, quem fez e quem conferiu.
- **O `status` acusa** as falas, cenas, arte e protótipos sem registro.

A regra é um pedido à IA, e ela pode esquecer. O registro e o aviso existem para você ver quando isso acontece.

## Usar as skills é obrigatório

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
