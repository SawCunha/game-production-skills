# Pesquisa: Sequencer

Verificado em 28/12/2026 na documentação da UE 5.9 e na skill `ue-sequencer-cinematics` (5.8).

## Como funciona
Uma **Level Sequence** é um asset com trilhas e chaves. No nível, um **Level Sequence Actor** a liga aos atores. O Sequencer é o editor não linear onde se monta tudo.

| Elemento | Papel |
|---|---|
| Shots Track | Monta tomadas em uma sequência principal |
| Camera Cut Track | Escolhe a câmera ativa |
| Transform e Animation | Movimento |
| Event Track | Chama lógica do jogo |
| Audio | Som e música |

Level Sequences usam Restore State como padrão ao terminar.

## Mudanças na 5.9
- Clicar ou arrastar na linha do tempo enquanto toca continua tocando do novo ponto. Há uma preferência para pausar.
- O Sequencer deixou de reavaliar ao desfazer, por padrão.
- A Simple View mostra canais de componentes.
- Movie Render Graph ganhou Quick Render com configuração básica pronta.

## Como é aplicado
- Cena curta dentro do jogo: uma Level Sequence com 3 a 6 cortes e um evento no fim.
- Cena longa: uma sequência por tomada, várias pessoas trabalhando ao mesmo tempo.

## O que se espera
- O jogador recupera o controle olhando para onde deve ir.
- Mudar uma tomada não quebra as outras.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes
- https://github.com/quodsoler/unreal-engine-skills
