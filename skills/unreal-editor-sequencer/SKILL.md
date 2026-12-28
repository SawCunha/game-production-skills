---
name: unreal-editor-sequencer
description: Monta cutscenes e sequências de gameplay no Unreal Editor 5 com Sequencer, Level Sequence, câmeras, trilhas, eventos e volta do controle ao jogador. Use quando falarem em Sequencer, Level Sequence, cutscene, cinemática, Cine Camera, Camera Cut, trilha de evento ou renderizar vídeo do jogo na Unreal. Não use para câmera de jogo (parceira ue-gameplay-cameras), escrever a história (gd-narrativa) nem tocar sequência por C++ (parceira ue-sequencer-cinematics).
---

# Sequências na Unreal com Sequencer

**Objetivo único:** montar no tempo o que acontece em uma cena roteirizada e devolver o controle ao jogador sem sobressalto.

## Antes de mexer, pesquise

1. **Versão** no `.uproject`. A 5.9 mudou o comportamento de tocar e arrastar o cursor.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** a batida em `docs/design/narrativa.md`. Se dá para mostrar jogando, não faça cutscene.

## Passos

1. **Rascunhe no papel:** tomada, duração, o que se vê, som.
2. **Crie:** ícone de cinemática na barra principal, **Add Level Sequence**, ou Content Browser, *Cinematics > Level Sequence*. Duplo clique abre o Sequencer.
3. **Uma sequência por tomada**, montadas em uma principal com a trilha de Shots. Cena de uma tomada só dispensa isso.
4. **Câmera:** crie uma Cine Camera pelo próprio Sequencer. A **Camera Cut Track** decide qual câmera aparece.
5. **Escolha como cada ator entra:**
   - **Possessable**: já existe no nível e continua lá depois.
   - **Spawnable**: a sequência cria e destrói. Bom para figurante e objeto de cena.
6. **Anime:** trilha de Transform, de animação do esqueleto e das propriedades. Poucas chaves primeiro, curva depois.
7. **Som** em Audio Track. Corte pela batida do som.
8. **Avise o jogo** com **Event Track**: abrir porta, soltar inimigo, devolver controle.
9. **Decida o fim de cada trilha:** **Restore State** volta ao que era antes; **Keep State** mantém.
10. **Pular:** pular tem de deixar o mundo no mesmo estado de assistir.

## Entrada e saída do controle

- No Level Sequence Actor, ajuste as opções que desligam a entrada e escondem personagem e interface durante a cena.
- Termine perto de onde a câmera de jogo vai pegar o personagem e misture em vez de cortar.
- Devolva o controle por evento, não por espera contada em outro Blueprint.

## Renderizar vídeo

Para trailer, use **Movie Render Graph**. A captura de tela perde quadros; ele renderiza cada um com calma.

## Conferir

- Assistida inteira e pulada em 3 momentos: o estado final é igual.
- A câmera volta ao jogador. Se não volta, o corte está em Keep State.
- Nada fica preso: entrada, interface, música.
- Testada em Play com o personagem de verdade, não só no editor.
- Em jogo online, testada com dois jogadores.

## Armadilhas

- **Editar Possessable muda o ator do nível** se o estado não for restaurado. Confira antes de salvar.
- **Pular deixa ator no meio da pose.** Force a restauração ao parar, ou aplique o estado final.
- **Corte de câmera não replica sozinho** em rede. Veja a parceira.
- **Chaves demais.** Se a curva parece serra, apague metade.

## Skills de código para usar junto

`ue-sequencer-cinematics`, `ue-gameplay-cameras`, `ue-animation-system`, `dialogue-systems`.
