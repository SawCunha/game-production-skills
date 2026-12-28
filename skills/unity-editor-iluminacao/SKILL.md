---
name: unity-editor-iluminacao
description: Ilumina cenas no Editor da Unity 6 com URP ou HDRP, com luz principal, ambiente, neblina, Volume, sondas e escolha entre luz baked e em tempo real, para dar clima e guiar o jogador. Use quando falarem em iluminação, luz, sombra, lightmap, bake, Adaptive Probe Volumes, Global Volume, exposição, cena escura ou lavada, clima ou atmosfera na Unity. Não use para efeito isolado de pós-processo (urp-postprocessing, dentro de using-unity) nem para shaders.
---

# Iluminação na Unity

**Objetivo único:** fazer a luz dizer onde ir, o que importa e que clima é este, dentro do orçamento da plataforma.

## Antes de mexer, pesquise

1. **Versão e pipeline:** `ProjectVersion.txt` e *Edit > Project Settings > Graphics*. URP, HDRP e Built-in têm opções diferentes, e a 6.7 mudou padrões (ver referência).
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** 3 imagens de referência do clima e a planta com o caminho crítico.

## Escolha a estratégia primeiro

| Cena | Estratégia de partida |
|---|---|
| Fixa, mobile ou máquina fraca | Baked, com sondas para o que se move |
| Fixa com alguns efeitos | Mixed: principal em tempo real, resto baked |
| Dia e noite, ou cenário que muda | Tempo real, com poucas luzes com sombra |
| 2D na URP | Light 2D |

Trocar no meio da produção refaz a luz de todas as fases.

## Passos

1. **Zere:** remova luzes soltas e deixe o cinza do blockout. Luz boa aparece no cinza.
2. **Luz principal:** uma direcional. Elevação de 35° a 50°, de lado em relação ao caminho, para dar volume. Sol a pino achata tudo.
3. **Ambiente:** *Window > Rendering > Lighting*, aba Environment. Use Gradient com céu frio e chão quente, para a sombra não ficar cinza morta.
4. **Guie:** deixe o objetivo mais claro ou de cor diferente do entorno. Uma ideia por tela.
5. **Luzes de apoio com motivo visível:** janela, lâmpada, fogo. Confira quantas projetam sombra.
6. **Neblina** para separar planos e esconder o fim do mapa.
7. **Volume global:** *GameObject > Volume > Global Volume*, com Tonemapping primeiro, depois exposição ou Color Adjustments e Bloom discreto. Confira se a câmera está com **Post Processing** ligado.
8. **Se for baked:** marque os objetos fixos como estáticos para GI, garanta UV de lightmap e gere com qualidade baixa até o layout congelar.
9. **Objetos que se movem** precisam de sondas: Light Probe Group ou Adaptive Probe Volumes.

## Conferir

- **Teste do olho apertado:** desfoque a captura. O ponto mais claro é o objetivo?
- **Teste do cinza:** sem cor, inimigo e chão ainda se separam?
- O jogador vê o que precisa em monitor ruim e em sala clara.
- Quadros por segundo medidos na máquina-alvo, no pior ponto.
- Personagem não muda de brilho de repente ao cruzar uma área.

## Armadilhas

- **Corrigir cena escura com exposição** antes de acertar a luz: lava o resto.
- **Bloom para dar clima.** Se tudo brilha, nada chama atenção.
- **Mudou a geometria, a luz baked ficou velha.** Gere de novo antes de avaliar.
- **Tutorial antigo:** Enlighten em tempo real e Occlusion Culling baked estão marcados como obsoletos na 6.7.

## Skills de código para usar junto

`using-unity` (urp-postprocessing, craft-game-floors, migrate-birp-to-urp, analyze-profiler-captures), `game-visuals`, `performance-optimization`.
