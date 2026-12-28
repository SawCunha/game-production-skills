---
name: unity-editor-visual-scripting
description: Cria protótipos de mecânica sem escrever C#, no Editor da Unity 6 com Visual Scripting, usando Script Graph, State Graph, variáveis, eventos e edição durante o Play. Use quando falarem em Visual Scripting, Bolt, Script Graph, State Graph, Script Machine, nós na Unity ou "protótipo sem programar". Não use para IA em árvore (unity-editor-ia-comportamento), Shader Graph nem código final em C# (parceira unity-csharp-scripting).
---

# Protótipo com Visual Scripting

**Objetivo único:** pôr uma mecânica para funcionar rápido, em grafo, para descobrir se ela presta.

## Antes de mexer, pesquise

1. **Versão** da Unity e de `com.unity.visualscripting`. A Unity 7 usa a linha 2.0, ainda em pré-lançamento.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** a hipótese em `docs/design/loop.md`. Que resultado encerra o protótipo?

Pergunte uma vez se faz sentido: para quem programa bem, um script C# curto pode ser mais rápido. Visual Scripting ganha quando um designer precisa mexer sozinho ou quando editar com o jogo rodando é o principal.

## Preparar

1. *Edit > Project Settings > Visual Scripting > Initialize Visual Scripting*, só na primeira vez.
2. Para usar scripts e pacotes do projeto nos nós, acrescente em **Node Library** e **Type Options**, depois **Regenerate Nodes**.

## Passos

1. **Faça a mecânica em uma frase com evento, condição e efeito:** "Quando clico na base, se tenho 100 de sucata, cria uma torre."
2. **Crie o grafo como asset:** *Create > Visual Scripting > Script Graph*. Ponha uma **Script Machine** no objeto e ligue o grafo. Grafo em asset (não *Embed*) mantém o que você mudar em Play.
3. **Comece pelo evento** (On Start, On Update, On Trigger Enter ou evento de entrada) e siga o fluxo.
4. **Escolha o escopo certo da variável:**

   | Escopo | Uso |
   |---|---|
   | Flow | Conta dentro da mesma execução |
   | Graph | Só este grafo |
   | Object | Este objeto; aparece no Inspector, boa para ajustar |
   | Scene | Placar da fase |
   | Application | Entre cenas, até fechar o jogo |
   | Saved | Depois de fechar |

5. **Estados viram State Graph:** com **State Machine**, uma caixa por estado (preparar, onda, vitória) e transições por evento.
6. **Separe:** passou de uma tela, extraia um subgrafo. Use grupos com título e notas.
7. **Ajuste com o jogo rodando:** dá para acrescentar nós e ligações em Play.
8. **Decida o destino** quando a pergunta for respondida: jogar fora, ou passar para C# com a ficha da mecânica como especificação.

## Conferir

- A mecânica roda 5 minutos sem erro no Console.
- Os números que o designer mexe são variáveis de objeto, não valores fixos em nós.
- Alguém que não fez o grafo entende pelos títulos dos grupos.
- A hipótese foi respondida por escrito em `gd-playtest`.

## Armadilhas

- **Grafo embutido no componente perde as mudanças feitas em Play.** Copie os nós antes de sair ou use asset.
- **Nó não aparece na busca:** falta regenerar a biblioteca.
- **On Update com busca de objeto** (Find) a cada quadro pesa. Guarde em variável no On Start.
- **Conflito de versão em grafo** é difícil de juntar à mão. Uma pessoa por grafo.
- **Protótipo que vira produto sem ninguém decidir.**

## Skills de código para usar junto

`prototype-fast`, `unity-csharp-scripting`, `unity-input-system`, `game-feel`.
