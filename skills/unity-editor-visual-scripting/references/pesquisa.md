# Pesquisa: Visual Scripting

Verificado em 28/12/2026 no pacote (1.9.12 para Unity 6 e 2.0.0-pre.2 para Unity 7).

## Como funciona
- **Script Graph**: ações em ordem, por quadro ou por evento. Roda em uma **Script Machine**.
- **State Graph**: estados e transições. Roda em uma **State Machine**.
- Nós têm portas de controle (ordem) e de valor (dados).

Edição em Play:

| Origem do grafo | Ao sair do Play |
|---|---|
| Asset (Graph) | A mudança fica |
| Embutido (Embed) | A mudança some |

Em Play, gotas correndo nas ligações mostram o fluxo, o que ajuda a achar onde ele para.

O pacote segue recebendo correções, inclusive em dezembro de 2026.

## Como é aplicado
- O e-book de level design da Unity dedica a segunda parte a Visual Scripting, física, animação e Asset Store, para quem nunca usou a Unity.
- Uso típico: portas, gatilhos, ondas simples, interface de teste, máquina de estados de uma partida.

| Situação | Melhor caminho |
|---|---|
| Testar regra em um dia | Visual Scripting ou C# curto |
| Inimigo com prioridades | Unity Behavior |
| Muitos objetos por quadro | C# |
| Sistema que outros usam | C# com partes expostas ao grafo |

## O que se espera
- Em horas, uma versão feia que responde sim ou não.
- O designer muda valores e regras sem esperar compilação.

## Fontes
- https://docs.unity3d.com/Packages/com.unity.visualscripting@1.9/manual/index.html
- https://unity.com/pt/blog/games/e-book-for-level-designers
