# Pesquisa: Cinemachine 3

Verificado em 28/12/2026 na documentação do pacote 3.1.8.

## Como funciona
Cinemachine Cameras são marcadores: descrevem posição, mira e lente. O Brain escolhe uma, ou uma mistura, e aplica na única câmera real. Por isso criar muitas custa pouco, embora desligar as que não são usadas ajude em cenas pesadas.

| Conceito | O que faz |
|---|---|
| Position Control | Onde a câmera fica (Follow, Orbital Follow, Position Composer, Third Person Follow, Spline Dolly) |
| Rotation Control | Para onde olha (Rotation Composer, Pan Tilt) |
| Extensões | Correções depois do cálculo (Deoccluder, Confiner, Group Framing, Impulse Listener) |
| Screen Position | Lugar do alvo na tela: 0 é o centro, −0,5 e 0,5 são as bordas |
| Dead Zone | Área em que o alvo anda sem a câmera reagir |
| Hard Limits | Área de onde o alvo nunca sai |
| Damping | Pequeno responde rápido, grande responde devagar |
| Lookahead Time | Antecipa a posição em segundos |

**Deoccluder**, estratégias: puxar para frente, manter altura, manter distância. Aumente **Camera Radius** se enxergar dentro da parede.

**Third Person Aim** é presa ao alvo e não lê o controle: gire o alvo, em geral um objeto invisível filho do personagem. Para o jogador girar a câmera, use FreeLook.

**Confiner 2D**: objeto com Composite Collider 2D em modo Polygons, Is Trigger ligado, Rigidbody 2D Static, e filhos com colisores em Merge.

**Save During Play** não guarda mudança de estrutura, como acrescentar componente.

## Como é aplicado
Uma câmera por intenção: explorar, mirar, conversar, chefe. A troca de câmera avisa que a situação mudou.

## O que se espera
- Quem testa não comenta a câmera.
- Nenhuma morte causada por algo fora da tela sem aviso.

## Fontes
- https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/index.html
