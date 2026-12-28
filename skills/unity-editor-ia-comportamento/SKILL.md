---
name: unity-editor-ia-comportamento
description: Monta o comportamento de inimigos e personagens em grafo no Editor da Unity 6 com o pacote Behavior, com Behavior Graph, Blackboard, prioridades, interrupção e depuração em Play. Use quando falarem em Unity Behavior, Behavior Graph, árvore de comportamento na Unity, Behavior Agent, inimigo que patrulha, persegue e foge, ou Observer Abort. Não use para malha de navegação (parceira unity-navmesh) nem para escolher a técnica de IA (parceira game-ai).
---

# Comportamento em grafo na Unity

**Objetivo único:** fazer o personagem decidir o que fazer, de um jeito que o jogador consiga ler e o designer consiga mudar sem código.

## Antes de mexer, pesquise

1. **Versão** de `com.unity.behavior` em `Packages/manifest.json`. Observer Abort só existe a partir de uma versão recente: se a opção não aparecer, veja o changelog do pacote.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** escreva em uma frase o que o jogador deve *perceber*: "ele me ouviu", "ele está com medo". IA que o jogador não percebe parece defeito.

## Passos

1. **Escreva a lista de prioridades** antes de abrir o editor, do mais urgente ao menos: fugir com vida baixa, atacar no alcance, perseguir se vê, investigar som, patrulhar.
2. **Instale** `com.unity.behavior` pelo Package Manager (*Add package by name*).
3. **Crie o grafo:** janela Project, *Create > Behavior > Behavior Graph*.
4. **Crie as variáveis no Blackboard:** alvo, vida, alcance, ponto de patrulha. Se vários grafos dividem as mesmas, crie um asset *Create > Behavior > Blackboard*.
5. **Monte as prioridades** com **Try In Order**: executa os ramos em ordem até um dar certo. **A esquerda tem mais prioridade.**
6. **Deixe o urgente interromper:** *Add > Flow > Abort > Abort and Restart Parent* no ramo de cima, **Abort Target** em **Lower Priority**, e a condição em **Assign Condition**.
7. **Cada ramo é uma Sequence:** avisar, agir, esperar. O aviso (som, pose, parada curta) é o que torna a IA justa.
8. **Ligue ao personagem:** componente **Behavior Agent**, com o grafo e os valores daquela instância. Inimigo rápido e lento usam o mesmo grafo com números diferentes.
9. **Reaproveite** com **Run Subgraph** o que se repete, como "ir até e olhar".
10. **Se faltar um nó**, peça um Action novo com uma tarefa só. Exemplo: "Procurar cobertura" com alvo de entrada e posição de saída.

## Conferir

- Em Play, botão **Debug** no grafo, escolha o agente e veja qual nó roda. Provoque cada ramo.
- Entre notar e atacar há tempo para o jogador reagir. Meça.
- Na borda do alcance, ele não fica alternando entre dois estados. Se ficar, use distâncias diferentes para entrar e sair.
- Com o alvo destruído no meio da ação, ele volta à patrulha.
- 20 agentes juntos na máquina-alvo.

## Armadilhas

- **Observer só funciona sob Try In Order e Sequence.** Em outro nó composto, ele se desliga e o ramo vira sequência comum.
- **Run In Parallel não é paralelo de verdade:** roda da esquerda para a direita, um após o outro.
- **Renomear ou apagar a classe de um nó** quebra a referência dentro do grafo. Faça commit antes.
- **Agente que deve nascer desligado:** desative o componente na criação.
- **Inteligente demais.** Inimigo que sempre acerta a melhor jogada é frustrante. Dê hábitos que o jogador possa aprender.

## Skills de código para usar junto

`unity-navmesh`, `game-ai`, `ai-behavior-trees-utility-ai`, `unity-csharp-scripting` (nós próprios).
