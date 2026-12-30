---
id: T001
status: ready
milestone: none
skills: unity-editor-timeline, gd-dialogue
created: 2026-12-30
---
# T001 Cena S6 O cozinheiro da madrugada

## Resultado
Quem joga passa a poder: assistir à S6 (controle `watch`), da entrada de Nazário na cozinha até a saída dele, e saber que o rei cozinha os banquetes (F1).

## Pronto quando
- [ ] Dado o gatilho da S6 (Nazário entra na cozinha real de madrugada; enquanto não houver o trecho jogável, um disparo na cena de teste), quando a cena começa, então o comando do jogador fica desligado e os 11 cortes do storyboard passam na ordem, com o tamanho, o ângulo, a câmera e o tempo da tabela (±0,5 s por corte, 66 s no total).
- [ ] Dado os cortes 4, 7, 8 e 9, quando cada um está na tela, então aparece a fala certa (S6_REI_010, S6_REI_020, S6_NAZ_010, S6_REI_030), com quem fala e com o texto lido de `lines.csv`, sem texto escrito na cena ou no código.
- [ ] Dado a cena em andamento, quando os momentos B1 a B4 passam, então se ouve: B1 lenha e colher no fundo da panela; B2 a colher para; B3 silêncio, só o fogo; B4 a colher volta, mais lenta.
- [ ] Dado os cortes 1 a 5, quando são vistos, então só o fogo ilumina a cozinha, o homem de avental está sem coroa, sem guarda e sem plateia, e o corte 5 mostra as pontas dos dedos queimadas.
- [ ] Dado o elogio de Nazário (corte 8), quando a cena segue, então o rei não se zanga, aceita, vira as costas e mexe mais devagar, e Nazário sai sem fazer barulho.
- [ ] Dado o fim da cena vista inteira, quando o último corte termina em `fade`, então o rei está ao fogão, Nazário está fora da cozinha e o comando volta a quem joga.
- [ ] Dado a cena pulada no corte 1, no 5 e no 9 (um teste para cada), quando o pulo termina, então o estado é o mesmo de quem viu (rei ao fogão, Nazário fora, comando devolvido), e quem pulou vê o rei de avental ao fogão por pelo menos 2 s antes do `fade` (F1).
- [ ] Dado a cena vista e pulada, quando termina, então não há erro novo no Console.

## Contexto
Documentos e decisões que valem aqui:
- Roteiro: `docs/design/story/scenes/S6.md`
- Falas: `docs/design/story/lines.csv`, ids S6_REI_010, S6_REI_020, S6_NAZ_010, S6_REI_030
- Storyboard: `docs/design/story/storyboards/S6.md`
- Personagens: `docs/design/story/bible.md`, seções "Nazário" e "Rei Baltasar"
- Depende de: T002 (legenda) e T003 (pular). A pasta `Assets/` está vazia: não há cena, personagem nem som no projeto.

Situações do roteiro: só há `skips`, por ser cena assistida. `waits`, `fails` e `reloads` não estão no roteiro e não viraram critério. O roteiro não tem `reads` nem `writes`: a cena não grava estado.

Decidido ao preparar (o usuário delegou):
- Arte em blocos e formas simples, no padrão de desenho do storyboard; sons provisórios. Arte e som finais ficam para depois.
- Onde os tempos diferem, vale o storyboard. Por momento, roteiro / storyboard: B1 16 / 13 s, B2 20 / 16 s, B3 17 / 15 s, B4 14 / 22 s.
- O "degrau range" do corte 6 está só no storyboard e entra.
- Momentos e cortes: B1 = 1 e 2; B2 = 3 a 5; B3 = 6 a 8; B4 = 9 a 11.
- Os 2 s da imagem final ao pular não estão no roteiro; são para F1 chegar a quem pulou.

A conferir ao ver a cena: o storyboard mostra o rosto (corte 4) antes dos dedos (corte 5); o texto do momento B2 apresenta os dedos como o que revela o rei.

## Passos
1. Plano do `game-planner` ainda não escrito (a pedido). Pedir antes de programar.

## Fora desta tarefa
Trecho jogável que leva à cozinha, cena S7, desconfiança e favor, arte e som finais, tradução e voz.

## Evidência
