# Pesquisa: Timeline

Verificado em 28/12/2026 na documentação do pacote Timeline 1.8.13.

## Como funciona
- **Timeline asset**: trilhas, clipes e animações gravadas, sem saber quais objetos da cena usam.
- **Timeline instance**: a ligação (binding) entre trilhas e objetos, guardada na cena pelo Playable Director.

Por isso a mesma sequência serve para outro personagem, e por isso apagar uma trilha some em todos os lugares.

| Trilha | Faz |
|---|---|
| Activation | Liga e desliga um objeto |
| Animation | Anima objeto ou humanoide |
| Audio | Toca som |
| Control | Aciona Timeline filha, partículas, prefab ou script com ITimeControl |
| Signal | Envia sinais ao Signal Receiver do objeto ligado |
| Playable | Clipes próprios feitos com a Playables API |
| Cinemachine | Escolhe a câmera de cada tomada |

| Update Method | Uso |
|---|---|
| Game Time | Segue o tempo do jogo e a escala de tempo |
| Unscaled Game Time | Ignora a escala: serve com o jogo pausado |
| DSP | Sincronia exata com áudio |
| Manual | Tempo controlado por script |

Wrap Mode: **None** toca uma vez, **Hold** segura o último quadro, **Loop** repete.

Extrapolação nos vãos entre clipes de animação: o padrão é **Hold**. Use **None** para o objeto voltar ao que a cena diz.

Com Timeline tocando, ela decide a câmera, e a prioridade do Cinemachine Brain fica de lado.

## Como é aplicado
- Sequências curtas, com sinais nos pontos em que o jogo precisa agir.
- Timelines filhas por personagem ou objeto, montadas em uma principal.

## O que se espera
- O jogador recebe o controle e continua andando na direção que esperava.
- Mudar o tempo de uma tomada não exige mexer em código.

## Fontes
- https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/index.html
- https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-timeline.html
