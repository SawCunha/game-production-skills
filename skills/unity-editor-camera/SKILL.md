---
name: unity-editor-camera
description: Configura câmeras de jogo no Editor da Unity 6 com Cinemachine 3, como seguir personagem, 2D com limites, terceira pessoa, órbita livre, vista de cima, grupo e tremor. Use quando falarem em Cinemachine, CinemachineCamera, câmera que segue, dead zone, câmera atravessando parede, confiner, Virtual Camera ou Cinemachine Brain. Não use para sequência de cutscene (unity-editor-timeline) nem para programar câmera própria (parceira camera-systems).
---

# Câmera na Unity com Cinemachine

**Objetivo único:** fazer a câmera mostrar o que o jogador precisa ver para decidir, sem chamar atenção.

## Antes de mexer, pesquise

1. **Versão:** `com.unity.cinemachine` em `Packages/manifest.json`. A 3 mudou os nomes da 2: *Virtual Camera* virou **Cinemachine Camera**. Não misture tutoriais.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** em `docs/design/`, o que o jogador precisa ver no pior momento (inimigo atrás, próxima plataforma, mapa inteiro)?

## Passos

1. **Garanta o trio:** uma única Unity Camera, com **Cinemachine Brain**, e uma ou mais **Cinemachine Cameras** em objetos separados. Nunca uma dentro da outra.
2. **Comece por uma câmera pronta:** clique com o botão direito no alvo, *Cinemachine*, e escolha. O alvo já entra em **Tracking Target**.

   | Jogo | Menu | Peça principal |
   |---|---|---|
   | 2D | Targeted Cameras > 2D Camera | Position Composer |
   | Personagem 3D | Targeted Cameras > Follow Camera | Follow e Rotation Composer |
   | Órbita com mouse ou analógico | Targeted Cameras > FreeLook Camera | Orbital Follow |
   | Mira sobre o ombro | Targeted Cameras > Third Person Aim Camera | Third Person Follow |
   | Vários alvos | Targeted Cameras > Target Group Camera | Group Framing |
   | Trilho | Dolly Camera with Spline | Spline Dolly |

3. **Ajuste nesta ordem:** distância e lente, posição na tela, **Dead Zone**, **Damping**, e só então **Lookahead**. Cada um depende do anterior.
4. **Evite obstáculos e limites:**
   - 3D: extensão **Deoccluder**. Os obstáculos precisam de colisor e camada própria.
   - 2D: extensão **Confiner 2D** com um polígono.
5. **Transições:** uma câmera por situação, e a de maior **Priority** ativa assume. Ajuste a mistura em **Default Blend** no Brain.
6. **Tremor:** **Impulse Source** em quem causa e **Impulse Listener** na câmera. Ofereça opção de desligar.
7. **Ajuste jogando:** marque **Save During Play** em qualquer Cinemachine Camera. O que você mexer em Play fica salvo.

## Pontos de partida

| Situação | Dead Zone | Damping | Observação |
|---|---|---|---|
| Plataforma 2D | pequena na horizontal, maior na vertical | baixo na horizontal | câmera não pula a cada pulo |
| Vista de cima parada | sem seguir | não se aplica | mostre o mapa inteiro, se couber |
| Ação em 3ª pessoa | pequena | baixo a médio | damping alto dá sensação de atraso |

São direções, não valores: ajuste com o personagem na velocidade máxima.

## Conferir

- Na velocidade máxima, dá para ver o perigo com tempo de reagir. Meça os segundos.
- Encostado na parede, a câmera não entra na geometria.
- Troca de câmera durante o controle não inverte a direção do jogador.
- Testado em 16:9 e na proporção mais estreita que o jogo aceita.
- **Show Debug Text** no Brain confirma qual câmera está ativa.

## Armadilhas

- **Tremedeira:** alvo movido por física e câmera atualizada em outro ritmo. Reveja **Update Method** no Brain e a interpolação do Rigidbody. Lookahead alto também amplifica ruído.
- **Vista reta de cima gira sozinha:** use **World Up Override** no Brain.
- **Confiner 2D não atualiza** ao mudar pontos do polígono ou o zoom: limpe o cache no componente ou por script. Para várias áreas, use uma câmera por área e misture.
- **Timeline manda mais que Priority** enquanto toca.

## Skills de código para usar junto

`camera-systems`, `game-feel`, `unity-input-system`.
