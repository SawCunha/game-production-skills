# Testes e rodadas no jogo ao vivo

Como a IA planeja, executa e registra os testes, e quais ela deixa de repetir.

[Voltar ao README](../README.md)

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
