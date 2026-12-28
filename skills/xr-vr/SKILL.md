---
name: xr-vr
description: Projeta e configura jogo de realidade virtual na Unity ou na Unreal com OpenXR, para Quest, PC VR, Steam Frame e Android XR, cuidando de conforto, locomoção, alcance, texto, desempenho e teste sem o aparelho. Use quando falarem em VR, realidade virtual, headset, Quest, SteamVR, OpenXR, XR Interaction Toolkit, enjoo, teleporte, mãos ou controle de movimento. Não use para realidade aumentada ou mista (xr-ra) nem para lentidão comum (codigo-desempenho).
---

# Realidade virtual

**Objetivo único:** um jogo de VR confortável, que roda na taxa do aparelho e que se joga sentado ou em pé.

## Antes de escrever, pesquise

1. **Como funciona:** `references/estado.md` tem o retrato de 28/12/2026. Aparelho, SDK e nome de pacote mudam todo ano.
2. **Como é aplicado:** jogue 3 jogos de VR do gênero, prestando atenção em como andam e pegam.
3. **O que se espera:** qual aparelho é o mínimo? Ele decide tudo.

## A pergunta que vem antes

**Por que em VR?** O que as mãos, a escala ou a presença fazem que a tela não faz? Sem resposta, o jogo custa o dobro e alcança menos gente. Volte à `gd-conceito`.

## Escolha

| Situação | Comece com |
|---|---|
| Equipe pequena, primeiro VR | **Unity + OpenXR**, em um Quest. Mais guias e skills oficiais |
| Já usa Unreal | VR Template com OpenXR. Para Quest, o renderizador móvel |
| PC VR | O mesmo projeto por OpenXR, testado em SteamVR |
| Vision Pro | Só com motivo forte: exige plano pago da Unity e outro modelo de entrada |

**Um aparelho até a fatia vertical.** OpenXR facilita levar para outros, mas controle, desempenho e loja se testam um por um.

## Configurar

**Unity**
1. *XR Plug-in Management* com **OpenXR** e o pacote do aparelho (Quest: *Unity OpenXR: Meta*). O pacote *Oculus* é obsoleto.
2. **XR Interaction Toolkit** para pegar, apontar e andar. **XR Hands** se houver mãos.
3. Quest: URP, Vulkan, cor linear, renderização em passe único, MSAA 4x, foveated ligado. Sem SSAO, e HDR só se precisar.
4. Deixe o Package Manager escolher a versão dos pacotes.
5. O plugin oficial tem o guia `create-xr`.

**Unreal**
1. Comece do **VR Template**. O plugin OpenXR atende os headsets sem código por aparelho.
2. Quest: *Forward Shading*, MSAA 4x, *Instanced Stereo*, *Mobile Multi-View*, Vulkan. **Sem Lumen nem Nanite.**
3. Entrada pelo Enhanced Input.

## Regras de conforto

| Regra | Número |
|---|---|
| A cabeça manda na câmera | **Nunca** mova, trema ou gire a câmera sozinha |
| Taxa de quadros | Cravada. Queda em VR é enjoo, não feiura |
| Locomoção padrão | Teleporte e giro em passos de 30 a 45° |
| Movimento contínuo | Opção de quem joga, com vinheta |
| Interface | De 1 a 2 m, presa ao mundo ou ao pulso, nunca à cabeça |
| Nada para tocar | A menos de 0,5 m |
| Texto | Pelo menos 1° de visão: 17,5 mm de altura a 1 m |
| O que importa | Até 30° do centro |
| Alvo | 48 mm com controle, 64 mm com mãos |

Cutscene: escureça, mude de lugar e clareie. Quem conduz a câmera é sempre quem joga.

## Projetar para corpos diferentes

- Joga-se **sentado** (alcance perto de 0,6 m), com **uma mão** e em sala pequena.
- Botão de recentrar e ajustar a altura, sempre à mão.
- Nada essencial no chão ou acima da cabeça sem alternativa, como pegar à distância.
- Mão esquerda e direita trocáveis.
- Nem todo aparelho novo traz controles. Se dá, planeje entrada por mãos.
- Sessão curta: ponto de parada a cada 10 a 15 minutos.

## Desempenho

| Tela | Por quadro |
|---|---|
| 72 Hz | 13,9 ms |
| 90 Hz | 11,1 ms |
| 120 Hz | 8,3 ms |

São **dois olhos** nesse tempo. Transparência e pós-processo são os primeiros a cortar. Meça no aparelho depois de 15 minutos, com `codigo-desempenho`.

*Application SpaceWarp* renderiza metade dos quadros e completa o resto. Pede vetores de movimento corretos e estraga texto fino e ação rápida. É reserva, não plano.

## Testar

| Sem o aparelho | No aparelho |
|---|---|
| Lógica, menus, fluxo | Conforto, escala, texto, alcance, desempenho |

- **Meta XR Simulator**: completo no Windows, limitado no macOS. Não conte com ele no Linux sem testar.
- **XR Device Simulator** do Interaction Toolkit: teclado e mouse no editor.

**Playtest em VR** (`gd-playtest`): pelo menos 3 pessoas que não jogam VR. Pergunte sobre enjoo a cada 5 minutos e pare no primeiro sinal, sem insistir. Quem desenvolve fica imune e não serve de medida.

## Conferir

- [ ] Taxa cravada no aparelho mais fraco, na pior cena
- [ ] Do início ao fim sentado
- [ ] Menu pausa quando o headset sai da cabeça
- [ ] Opções de conforto antes do primeiro movimento
- [ ] Texto lido **no headset**
- [ ] Requisitos da loja (`references/estado.md`)

## Armadilhas

- **Portar jogo de tela.** Interface, ritmo e câmera precisam ser refeitos.
- **Validar no monitor.** Texto e escala só enganam ali.
- **Agarrar tudo.** Cada objeto que se pega precisa responder bem. Dez ótimos valem mais que cem.

## Skills para usar junto

`create-xr` (Unity), `hz-immersive-designer`, `hz-unity-code-review`, `hz-new-project-creation` (tem o guia de Unreal), `hz-xr-simulator-install-and-configure`, `hz-store-submit`.
