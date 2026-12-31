# O fluxo em cada situação

O caminho que a `game-maestro` segue, da ideia ao jogo publicado, e o que é decisão sua em cada um.

[Voltar ao README](../README.md)

**Cada pedido vira uma funcionalidade por vez, pequena e testável.** "A torre atira, melhora e pode ser vendida" vira três tarefas: atirar, melhorar e vender. O script recusa plano com mais de 3 pacotes ou 10 critérios de aceite. Tarefas pequenas que não dependem umas das outras podem ser feitas ao mesmo tempo.

## Projeto do zero

**Diga:** "Tive uma ideia: perder de propósito para um rei mimado. Já existe um jogo assim?" ou "Quero fazer um jogo de..."

```mermaid
flowchart TD
    A["Ideia<br>gd-idea procura jogos parecidos"] --> A2["Vale a pena?<br>gd-validate-idea"]
    A2 --> B["Conceito e regras<br>gd-concept, gd-core-loop"]
    B --> C["Protótipo feio e jogável<br>game-task"]
    C --> D{"Quem testou gostou?<br>gd-playtest"}
    D -->|"Não"| B
    D -->|"Sim"| E["Escopo e base técnica<br>gd-scope, game-architecture"]
    E --> F["Entregas e tarefas<br>game-milestones"]
    F --> G["Construir uma tarefa por vez<br>game-task"]
    G --> H{"Joga do começo ao fim?"}
    H -->|"Ainda não"| G
    H -->|"Sim"| I["Publicar<br>game-release, store-steam, store-epic, store-xbox, store-mobile"]
    G -.->|"arte decidida"| M["Página da loja<br>game-marketing"]
    I --> J["Vida depois do lançamento<br>game-improve, game-fix, game-live"]
    J -.-> K["Encerrar bem<br>game-closing"]
```

- **Você decide:** a ideia, o tempo que tem e o que muda depois do teste.
- **Sai disso:** `docs/` criado, um protótipo cedo e o jogo em pedaços jogáveis.
- **Dica:** não faça a arte antes de o protótipo ser aprovado. É o que mais causa retrabalho.

## Projeto que já existe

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

## Melhoria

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

## Correção de bug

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

## Duas trilhas

- **Rápida**: jogo de dias ou semanas. O design inteiro cabe em `docs/design/game.md`, e as tarefas ficam soltas.
- **Completa**: meses, ou muitos sistemas. Um documento por assunto, e tarefas agrupadas em entregas jogáveis.

Dá para começar na rápida e passar para a completa.

## Publicar: quando começar

| Loja | Comece antes | Taxa por jogo | Parte das vendas | O que não dá para apressar |
|---|---|---|---|---|
| Steam | 75 dias | US$ 100 | 30%, menos acima de US$ 10 milhões | 21 dias depois da taxa, 14 de página pública e até 12 dias úteis na revisão da build |
| Epic | 60 dias | US$ 100 | 0% até US$ 1 milhão por ano, depois 12% | Cadastro de até 10 dias úteis; multijogador pede build 4 semanas antes |
| Xbox | 4 meses | Nenhuma no cadastro | 12% no PC, 30% no console | Certificação, com reserva para uma reprovação |
| Celular (`store-mobile`) | 8 semanas | Google US$ 25 uma vez, Apple US$ 99 por ano | No Brasil, 15% no Google e de 10% a 26% na Apple | 12 testadores por 14 dias, em conta pessoal nova do Google |

**A página abre bem antes do jogo ficar pronto**, assim que a arte e o jogo básico estão decididos. O status avisa.

Conta, contrato, dados fiscais, pagamento e o clique final são sempre seus.
