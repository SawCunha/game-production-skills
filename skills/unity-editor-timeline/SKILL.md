---
name: unity-editor-timeline
description: Monta cutscenes e sequências de gameplay no Editor da Unity 6 com Timeline, Playable Director, trilhas, sinais e tomadas de Cinemachine. Use quando falarem em Timeline, cutscene, cinemática, Playable Director, Signal Emitter, sequência de abertura, evento no tempo ou câmera de cena roteirizada na Unity. Não use para a câmera de jogo (unity-editor-camera), escrever a história (gd-narrativa) nem estados de animação (parceira unity-animation).
---

# Sequências na Unity com Timeline

**Objetivo único:** montar no tempo o que acontece em uma cena roteirizada e devolver o controle ao jogador sem sobressalto.

## Antes de mexer, pesquise

1. **Versão** de `com.unity.timeline` em `Packages/manifest.json`.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** leia a batida em `docs/design/narrativa.md`. O que o jogador precisa saber no fim? Se dá para mostrar jogando, não faça cutscene.

## Passos

1. **Rascunhe no papel:** tomada, duração, o que se vê, som. De 3 a 6 tomadas bastam para a maioria.
2. **Crie:** objeto vazio `TL_NomeDaCena`, *Window > Sequencing > Timeline*, botão **Create**. Surgem o asset (trilhas e clipes) e o **Playable Director** (ligação com os objetos da cena).
3. **Tranque a janela** no cadeado para ela não trocar quando você clicar em outra coisa.
4. **Câmeras primeiro:** crie as Cinemachine Cameras das tomadas, arraste a câmera com o Brain para a Timeline, *Create Cinemachine Track*, e arraste cada câmera para a trilha. Clipes encostados fazem corte; sobrepostos fazem mistura.
5. **Ação:** Animation Track para personagens, Activation Track para ligar e desligar, Control Track para partículas, prefabs e Timelines dentro de Timelines.
6. **Som:** Audio Track. Corte pela batida do som, não pelo relógio.
7. **Avise o jogo com sinais:** menu do cabeçalho da trilha, **Add Signal Emitter**, crie o Signal Asset e trate no **Signal Receiver** do objeto. Use para abrir porta, soltar inimigo ou devolver controle.
8. **Defina início e fim:** desligue **Play On Awake** se ela depende de um gatilho e escolha o **Wrap Mode**.
9. **Pular:** toda cena que se vê mais de uma vez precisa poder ser pulada, e pular tem de deixar o mundo no mesmo estado de assistir.

## Entrada e saída do controle

- Desligue a entrada antes do primeiro corte.
- Termine com o personagem na posição em que a câmera de jogo vai pegá-lo.
- Misture para a câmera de jogo em vez de cortar.
- Devolva o controle por sinal, não por tempo contado em outro script.

## Conferir

- Assistida inteira e pulada em 3 momentos diferentes: o estado final é igual.
- Pausar o jogo pausa a cena, ou não, conforme decidido.
- Nada fica preso: entrada, câmera, música, interface.
- Funciona se o jogador chegar por um lado inesperado.

## Armadilhas

- **Editar o asset muda todos os usos dele.** A ligação é da cena; as trilhas são compartilhadas.
- **Personagem volta à pose antiga** no fim: veja a extrapolação do clipe e o Wrap Mode.
- **Sinal pulado:** ao saltar o tempo, sinais podem não disparar. Aplique o estado final por código ao pular.
- **Timeline em Game Time para com o tempo do jogo.** Para tocar com o jogo pausado, use Unscaled Game Time.

## Skills de código para usar junto

`unity-csharp-scripting`, `unity-animation`, `dialogue-systems`.
