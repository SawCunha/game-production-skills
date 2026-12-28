---
name: gd-level-design
description: Planeja uma fase no papel antes do blockout, com métricas do personagem, caminho crítico, batidas, ritmo, marcos e encontros, e confere o ritmo com um script. Use quando falarem em level design, planejar mapa ou fase, layout, ritmo, beats, encontro, "os jogadores se perdem" ou "a fase está parada". Não use para fase 2D em tiles (gd-fases-2d), construir a geometria (unity-editor-blockout, unreal-editor-blockout) nem esculpir terreno.
---

# Level design no papel

**Objetivo único:** decidir a sequência de experiências de uma fase e o espaço que a produz, enquanto mudar ainda custa um rabisco.

## Antes de escrever, pesquise

Leia `loop.md`, `dificuldade.md` e `references/pesquisa.md`. Procure:

1. **Como funciona:** 5 a 10 referências do lugar (foto, planta, mapa) e de fases parecidas.
2. **Como é aplicado:** a planta de uma fase admirada do gênero: onde estão o marco, o descanso e o atalho?
3. **O que se espera:** duração, o que o jogador aprende e o que conta depois?

## Passos

1. **Meça o personagem no jogo rodando:** velocidade, pulo (altura e distância), altura, largura, alcance da arma, distância de detecção do inimigo. Se ainda não há controle pronto, anote como suposição e meça depois. Câmera e controle fazem parte da fase: mudou um, meça de novo.
2. **Escreva a intenção em uma frase** e o que é novo aqui.
3. **Liste as batidas:** cada uma tem tipo (aprende, explora, combate, enigma, descanso, vista, clímax), intensidade de 0 a 1 e distância até a próxima.
4. **Confira o ritmo:**

   ```bash
   uv run scripts/conferir_ritmo.py assets/exemplo-fase.json
   ```

   O script calcula duração, trechos vazios e picos sem descanso.
5. **Desenhe a planta** com caminho crítico (o mais curto), caminho dourado (o que a maioria fará), desvios que voltam ao caminho, marcos e linhas de visão.
6. **Guie sem parede:** luz, contraste, linhas que apontam, movimento, marco visível de longe. Em cada bifurcação, diga o que atrai para o lado certo.
7. **Escreva os encontros:** por onde o jogador entra, o que vê primeiro, quais opções tem, onde se protege, como termina.
8. **Teste as travas:** toda chave é alcançável antes da porta dela? De todo ponto sem volta dá para terminar?

## Entrega: `docs/design/niveis/[nome].md`

```markdown
# Fase: [nome]
Intenção: ___ | Novidade: ___ | Duração-alvo: ___ min
## Métricas usadas
| Medida | Valor | Medido ou suposto |
## Batidas
| # | Lugar | Tipo | Intensidade | Distância | O que o jogador vê, decide e aprende |
## Planta
[desenho ou diagrama com caminho crítico, dourado e desvios]
## Encontros
## Travas e chaves
| Trava | Chave | Onde está | Dá para travar? |
## Lista para o blockout
[peças com medidas, em metros]
```

## Medidas de partida

Só enquanto não houver medida real. Troque logo.

| Elemento | Partida |
|---|---|
| Porta | 1,5 vez a largura e 1,25 vez a altura do personagem |
| Corredor de combate | 3 vezes a largura do personagem, ou mais |
| Vão obrigatório | até 70% da distância máxima do pulo |
| Vão opcional | até 95% |

Câmera em terceira pessoa pede mais espaço do que o personagem: o teto e a parede precisam caber a câmera.

## Conferir

- O script não aponta pico sem descanso nem trecho vazio, ou cada aviso tem motivo escrito.
- Cada bifurcação tem um atrativo identificado.
- Todas as medidas da lista vêm da tabela de métricas.
- Outra pessoa consegue montar o blockout só com este documento.

## Armadilhas

- **Realismo de planta.** Prédio real é confuso de jogar. Copie a impressão do lugar, não a planta.
- **Simetria por reflexo.** Lados iguais tiram a orientação. Dê um marco a cada lado.
- **Exceção ao blockout.** Se a graça vem do clima e da conversa, e não do movimento, o cinza não responde nada: teste um trecho pequeno já com arte, como fez Firewatch.

## Depois

Blockout: `unity-editor-blockout` ou `unreal-editor-blockout`. Parceiras: `level-design` (checagem de trava em código), `procedural-gen`.
