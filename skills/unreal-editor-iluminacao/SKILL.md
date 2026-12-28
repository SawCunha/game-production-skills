---
name: unreal-editor-iluminacao
description: Ilumina níveis no Unreal Editor 5 com Environment Light Mixer, Lumen, MegaLights, neblina e exposição, para dar clima, guiar o jogador e caber no desempenho. Use quando falarem em iluminação, luz, Lumen, MegaLights, Sky Light, Sky Atmosphere, neblina, exposição, cena escura ou estourada, clima ou hora do dia na Unreal. Não use para materiais e pós-processo em C++ (parceira ue-materials-rendering) nem para efeitos de partícula (parceira unreal-niagara).
---

# Iluminação na Unreal

**Objetivo único:** fazer a luz dizer onde ir, o que importa e que clima é este, dentro do orçamento da plataforma.

## Antes de mexer, pesquise

1. **Versão** no `.uproject`, plataforma-alvo e meta de quadros por segundo.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** 3 referências do clima e a planta com o caminho crítico.

## Escolha a estratégia primeiro

| Alvo | Estratégia de partida |
|---|---|
| PC e console atuais | Lumen |
| 60 quadros com folga menor, ou portátil | Lumen Lite (5.8 ou mais nova) |
| Muitas luzes pequenas com sombra | MegaLights (pronto para produção desde a 5.8) |
| Máquina fraca ou mobile | Luz baked ou solução simples; teste cedo |

## Passos

1. **Trave a exposição primeiro.** A automática muda o brilho enquanto você trabalha e engana. Em um Post Process Volume sem limite de área, iguale o mínimo e o máximo, ou use exposição manual.
2. **Abra** *Window > Env. Light Mixer* e crie o que falta: Atmosphere Light, Sky Light, Sky Atmosphere, Volumetric Cloud, Height Fog. O painel mostra tudo junto, com níveis de detalhe Minimal, Normal e Normal+Advanced.
3. **Sol:** de lado em relação ao caminho, para dar volume. Sol a pino achata.
4. **Sky Light** preenche a sombra. Se a sombra está preta, mexa nele antes de pôr luz extra.
5. **Neblina** com Exponential Height Fog para separar planos. Volumétrica só onde conta.
6. **Guie:** o objetivo é o ponto mais claro ou de cor diferente. Uma ideia por tela.
7. **Luzes locais com motivo visível**, com raio de atenuação só do tamanho necessário.
8. **Pós-processo no fim:** contraste e cor, com mão leve.
9. **Confira no jogo**, com o personagem e a câmera de verdade.

## Conferir

- **Teste do olho apertado:** desfoque a captura. O ponto mais claro é o objetivo?
- **Teste do cinza:** sem cor, inimigo e fundo ainda se separam?
- Sair de um lugar escuro para um claro não cega por mais tempo do que você decidiu.
- `stat unit` e `stat gpu` no pior ponto, em build parecido com o final.
- Sem luz vazando por parede fina. Se vaza, engrosse a parede.

## Armadilhas

- **Ajustar luz com exposição automática ligada.** Você corrige a luz, a câmera corrige de volta, e nada converge.
- **Lumen depende de geometria simples e fechada.** Sala inteira em uma malha só ilumina pior do que paredes separadas.
- **Valores fora da realidade misturados com reais.** Escolha uma referência de intensidade e siga em todo o projeto.
- **Editor não é jogo.** A qualidade do viewport pode ser diferente da final.

## Skills de código para usar junto

`ue-materials-rendering`, `game-visuals`, `ue-testing-debugging`, `performance-optimization`.
