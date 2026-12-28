---
name: gd-fases-2d
description: Cria fases de jogo 2D, de lado ou de cima, com métricas do pulo, uma ideia por fase, ritmo de tela, câmera, segredos e mapa em texto conferido por script que simula o pulo e diz se dá para terminar. Use quando falarem em fase 2D, plataforma, metroidvania, mapa em tiles, LDtk, Tiled, "esse pulo é possível?", checkpoint ou sequência de fases. Não use para fase 3D (gd-level-design), arte dos tiles (arte-cenario-2d) nem enredo (gd-historia).
---

# Fases 2D

**Objetivo único:** fases que ensinam, apertam e surpreendem com uma ideia, e que comprovadamente dá para terminar.

## Antes de desenhar, pesquise

1. **Como funciona:** o controle já está bom? Fase se desenha para o pulo que existe, não o contrário. Mudou o pulo, confira todas de novo.
2. **Como é aplicado:** a primeira e a quinta fase de 2 jogos do gênero, tela por tela.
3. **O que se espera:** o que é novo aqui? Se a resposta for nada, a fase não precisa existir.

## 1. Meça o pulo

```bash
uv run scripts/fase2d.py pulo --velocidade 6 --altura 3 --subida 0.35
```

Dá a distância em tiles, a gravidade para pôr na engine e a tabela de vãos:

| Vão | Uso |
|---|---|
| até 60% do máximo | Caminho obrigatório, confortável |
| 60 a 80% | Desafio |
| 80 a 95% | Só segredo e opcional |

Os criadores de Shovel Knight contam que o cavaleiro de *Specter of Torment* pula 5 tiles, e que as fases raramente pedem mais de 3 ou 4. A dificuldade vem do que há **em volta** do pulo: inimigo, tempo, espinho.

Perdão no controle, que quem joga não vê: pular até 0,1 s depois da beirada, aceitar o botão apertado um pouco antes de cair, colisão do perigo menor que o desenho.

## 2. Uma ideia, quatro tempos

| Tempo | O que acontece | Quem erra |
|---|---|---|
| **Apresenta** | A ideia nova, sozinha, sem perigo | Não perde nada |
| **Desenvolve** | De novo, com risco | Volta poucos segundos |
| **Vira** | Combinada com algo que já se conhece, ou ao contrário | Precisa pensar |
| **Conclui** | A prova final, curta e vistosa | Já sabe o que fazer |

**Sequência do jogo:** ideia nova em uma fase, combinação duas depois, descanso a cada três ou quatro. Mantenha a tabela `ideia × fase` e veja os buracos.

## 3. Pense em telas

A tela é a frase da fase 2D. Para cada uma:

- **O que se vê primeiro**, e o que isso promete.
- **Tudo que mata aparece antes** de alcançar quem joga: pelo menos 0,7 s à vista. Queda cega para espinho é injusta.
- **Uma decisão por tela.** Caminho de cima ou de baixo, moeda ou segurança.
- **A câmera** mostra mais para onde se corre, não segue pulo pequeno e trava na borda.

Moeda é seta: um arco de moedas ensina o pulo sem texto.

## 4. Desenhe em texto

Rápido de mudar, e o script confere:

```
..............................
................o.............
..........o....-----..........
.S.......###...............E..
#####^^#####..################
#####^^#####..################
```

| Sinal | É | Sinal | É |
|---|---|---|---|
| `#` | Sólido | `S` | Início |
| `-` | Plataforma que se atravessa | `E` | Saída |
| `^` | Perigo | `o` | Coletável |
| `H` | Escada | `K` | Chave |
| `C` | Checkpoint | `D` | Porta |

```bash
uv run scripts/fase2d.py conferir assets/exemplo-fase.txt --velocidade 6 --altura 3 --subida 0.35
```

Ele **simula** o pulo e responde: dá para terminar? Que coletável ninguém alcança? Onde se fica preso? O caminho exige pulo no limite? Para jogo visto de cima, `--vista cima`.

O personagem do script ocupa 1 tile e não faz pulo na parede, duplo ou investida. Se o seu faz, o "impossível" pode ser possível: use para o começo do jogo, antes dessas habilidades.

## 5. Monte e jogue

1. Tile cinza na engine, ou LDtk e Tiled, **sem arte**.
2. Jogue 10 vezes. Marque onde morreu.
3. Outra pessoa joga e você fica **calado** (`gd-playtest`).
4. Arte só depois que a fase parar de mudar (`arte-cenario-2d`).

## Visto de cima e metroidvania

- **De cima:** o pulo vira **linha de visão e distância**. Sala com 2 saídas, cobertura e um canto que não mata. Marco visível em cada região.
- **Metroidvania:** desenhe o **grafo** antes do mapa: sala, ligação, habilidade que abre. Toda habilidade abre pelo menos 3 lugares já vistos. Sem volta de mais de 2 minutos sem novidade ou atalho.

## Checkpoint

Depois de cada desafio que custou, nunca antes de uma cena que não se pula. De volta ao ponto da morte em até 20 segundos no normal. Recomeçar em menos de 1 segundo.

## Entrega: `docs/design/niveis/[nome].md`

```markdown
# Fase: [nome]
Ideia: / Ensina: / Usa o que já se sabe: / Duração: / Virada da história:
Pulo usado (velocidade, altura, subida):
## Telas
| # | Tempo (apresenta, desenvolve, vira, conclui) | O que se vê | Decisão | Perigo | Prêmio |
## Mapa
## Segredos
| Onde | Pista visível | Prêmio |
## Resultado do script e do playtest
```

## Conferir

- [ ] O script diz que termina, e cada aviso tem resposta
- [ ] A ideia nova aparece primeiro sem perigo
- [ ] Ninguém morre por algo que não podia ver
- [ ] Todo segredo tem pista
- [ ] O fim da fase é diferente do começo

## Armadilhas

- **Difícil para você é impossível para os outros.** Você jogou 200 vezes.
- **Fase longa.** De 2 a 4 minutos na primeira vez é bastante. Corte o meio.
- **Espaço vazio** porque o mapa é grande. Junte.

## Skills para usar junto

`gd-level-design` (ritmo, com script), `gd-dificuldade`, `platformer`, `unity-tilemap-2d`, `create-tile-palette-or-rule-tiles`.

Fontes em `references/pesquisa.md`.
