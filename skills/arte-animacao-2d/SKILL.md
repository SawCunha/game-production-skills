---
name: arte-animacao-2d
description: Anima personagens, inimigos e efeitos 2D para jogo, quadro a quadro ou por peças, com número de quadros, tempo, antecipação, impacto e volta ao controle, no Pixelorama, Krita, AniCraft ou com ossos na Unity. Use quando falarem em animar sprite, ciclo de andar, parado, ataque, pulo, spritesheet, flipbook, ossos 2D ou "a animação está dura". Não use para desenhar a peça (arte-pixel, arte-pintura-2d) nem para cutscene (skills de timeline e sequencer).
---

# Animação 2D

**Objetivo único:** movimento que se lê rápido e não atrasa o controle de quem joga.

## Antes de animar, pesquise

1. **Como funciona:** quanto dura a ação **no jogo**? O número vem da mecânica, não do desenho.
2. **Como é aplicado:** a mesma ação em 3 jogos, quadro a quadro.
3. **O que se espera:** o que quem joga precisa saber em cada instante: vai atacar? já posso agir?

## Quadro a quadro ou por peças

| | Quadro a quadro | Por peças (ossos) |
|---|---|---|
| Fica melhor em | Pixel art, impacto, efeito | Personagem grande, muitas animações |
| Custo | Cresce com cada quadro | Alto no primeiro, baixo depois |
| Programa | Pixelorama, Krita | Unity 2D Animation, AniCraft |

Misture: corpo por peças, com mão e rosto trocados por desenho.

## Quadros de partida

| Ação | Quadros | Tempo | O que importa |
|---|---|---|---|
| Parado | 2 a 4 | 0,8 a 1,2 s | Respira, sem dançar |
| Andar | 4 a 8 | 0,5 a 0,8 s | Pé que apoia não escorrega |
| Correr | 6 a 8 | 0,4 a 0,6 s | Um instante no ar |
| Pulo | 1 subindo, 1 no topo, 1 descendo, 1 no chão | Segue a física | Troque pela velocidade, não por tempo |
| Ataque | 1 a 2 preparo, 1 golpe, 2 a 3 volta | 0,2 a 0,4 s | Ver abaixo |
| Dano | 1 a 2 | 0,1 a 0,2 s | Pisca e recua |
| Morte | 4 a 6 | até 1 s | Não esconde o jogo |

## A regra do jogo contra a regra do desenho animado

- **Quem joga** age **já**: preparo de 0 a 2 quadros, e o peso vai para a **volta**.
- **Inimigo** avisa antes: preparo longo e claro, de 0,3 a 0,8 s, com silhueta diferente. É o aviso que torna justo.
- Dá para cancelar a volta com esquiva? Decida com a mecânica.

## Passos

1. **Poses-chave** em silhueta, só elas. Rode: já se entende?
2. **Tempo antes de quadro.** Segure a pose forte por mais tempo, em vez de desenhar no meio.
3. **Intermediários** só onde falta leitura.
4. **Arco:** ponta da arma, mão e pé fazem curva, não reta.
5. **Atraso:** cabelo, capa e cauda chegam 1 ou 2 quadros depois.
6. **Esticar e achatar** com volume constante, forte em pulo e pancada.
7. **Rastro de golpe:** um quadro de borrão vale mais que três de braço.
8. **No motor:** parada de impacto, tremor e partícula vêm do código (`game-feel`). Não desenhe o que a engine faz.

**Andar em 4 quadros:** contato, passagem, contato trocado, passagem trocada. O corpo é mais baixo no contato e mais alto na passagem. Em 1 pixel, isso já dá vida.

## Entrega

- Quadros do **mesmo tamanho**, com o pé no **mesmo ponto** em todos. Senão o personagem treme.
- Folha com JSON, ou o arquivo `.aseprite` com etiquetas por animação.
- Nome: `heroi_andar_01.png`.
- Tabela de tempos junto, em `arte.md`: animação, quadros, milissegundos, repete ou não, quadro do golpe.

```bash
uv run ../arte-importar-2d/scripts/folha.py montar quadros/heroi_andar_*.png --saida heroi_andar.png --ms 100
```

**AniCraft** faz moeda girando, placa, efeito e interface animada por comando, com folha pronta: exemplo em `arte-ferramentas-2d`.

## Conferir

- [ ] Em velocidade normal, dentro do jogo, sobre o cenário
- [ ] O primeiro quadro emenda com o último
- [ ] O golpe acerta no quadro em que parece acertar
- [ ] Apertar o botão responde no mesmo quadro

## Armadilhas

- **Mais quadros para parecer melhor.** Quase sempre fica mole. Mexa no tempo.
- **Animar antes de a mecânica fechar.** Use caixa com cor por estado até os tempos pararem de mudar.

## Skills para usar junto

`animate` e `rig` (Pixelorama), `unity-2d-animation`, `unity-animation`, `game-feel`.
