# Pesquisa: Unity Behavior

Verificado em 28/12/2026 na documentação do pacote 1.0.17.

## Como funciona
O grafo começa em **On Start** e desce. Cada nó responde sucesso ou falha, e isso decide o próximo.

| Nó | Regra |
|---|---|
| Sequence | Em ordem, até um falhar |
| Try In Order | Em ordem, até um dar certo |
| Conditional Branch | Escolhe por verdadeiro ou falso |
| Switch | Escolhe pelo valor de uma enumeração |
| Repeat | Repete, com modos diferentes |
| Cooldown | Espera entre execuções |
| Time Out | Encerra o ramo após um tempo |
| Random | Sorteia um ramo |
| Inverter, Succeeder | Trocam ou forçam o resultado |
| Run Subgraph | Roda outro grafo, fixo ou escolhido por variável |

**Observer Abort**, opções de Abort Target:

| Opção | Interrompe |
|---|---|
| None | Nada |
| Self | O próprio ramo |
| Lower Priority | Os ramos à direita que estejam rodando |
| Both | Os dois casos |

Sem isso, cada ramo de baixo precisaria repetir a checagem dos de cima.

**Eventos**: um canal de evento liga grafos e C#. Send Event Message envia; Start On Event Message e Wait for Event Message reagem. É o caminho para "um guarda avisa os outros".

## Como é aplicado
Exemplo de inimigo simples:

    Try In Order
    ├─ [vida < 25%]        Fugir: grito, correr para longe
    ├─ [alvo no alcance]   Atacar: preparar 0,5 s, golpe, recuperar
    ├─ [vê o alvo]         Perseguir
    └─                     Patrulhar: ponto, esperar, próximo

Os três primeiros usam Abort com Lower Priority.

## O que se espera
- O jogador prevê o próximo passo depois de 2 ou 3 encontros.
- O designer muda alcance e espera sem pedir ajuda.

## Fontes
- https://docs.unity3d.com/Packages/com.unity.behavior@1.0/manual/index.html
