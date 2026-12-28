---
name: grafico-upscaling
description: Escolhe, liga e testa upscaling e geração de quadros em jogo Unity ou Unreal, com DLSS, FSR, XeSS, TSR, STP e MetalFX, incluindo menus, latência e defeitos de imagem. Use quando falarem em DLSS, FSR, XeSS, TSR, STP, MetalFX, frame generation, upscaler, super resolution, rastro na imagem, fantasma, Reflex ou "ganhar FPS com IA". Não use para achar por que o jogo está lento (parceira performance-optimization) nem para escolher a API gráfica (grafico-directx12, grafico-vulkan).
---

# Upscaling e geração de quadros

**Objetivo único:** renderizar menos pixels e entregar uma imagem boa em cada placa, sem estragar a leitura nem a resposta do jogo.

## Antes de mexer, pesquise

Este assunto muda a cada poucos meses. `references/estado.md` tem o retrato de 28/12/2026. **Confira de novo** se fizer mais de dois meses:

1. **Como funciona:** versão atual do SDK e do plugin, na página do fabricante.
2. **Como é aplicado:** o plugin existe para a **sua** versão da engine? Costuma atrasar em relação a ela.
3. **O que se espera:** placas do seu público e a meta de quadros.

E meça antes. Upscaling alivia a **GPU**. Se o limite é a CPU, ele não ajuda em nada: confirme com o Profiler ou `stat unit`.

## Escolha

| Situação | Comece com |
|---|---|
| Jogo pequeno, uma pessoa | Só o da engine: **STP** (Unity) ou **TSR** (Unreal). Roda em qualquer placa |
| PC com público variado | O da engine, mais **DLSS** e **FSR** |
| Placas Intel relevantes | Acrescente **XeSS** |
| Linux nativo | O da engine. Os outros, só depois de testar |
| Mac e iPhone | MetalFX |
| 2D ou pixel art | Nenhum: estraga o pixel. Use escala inteira |

**Sempre** tenha um que funcione em qualquer placa. Geração de quadros é extra, nunca o jeito de alcançar a meta mínima.

## Passos

1. **Prepare o jogo.** Todo upscaler temporal precisa de:
   - vetores de movimento de **tudo** que se move, inclusive vegetação e animação por shader;
   - profundidade e tremor de câmera (jitter), que a engine cuida se você usar o caminho dela;
   - **interface desenhada depois** do upscaling, em resolução cheia;
   - ajuste de nitidez de textura (mip bias) igual a `log2(resolução interna ÷ final)`, por exemplo −0,58 em 67%;
   - histórico zerado em corte de câmera e teletransporte.
2. **Ligue o da engine** e deixe bom. Os outros usam os mesmos dados, então o defeito que aparecer aqui aparecerá em todos.
3. **Unity:** no asset da URP, seção *Quality*, lista **Upscaler Priority**. Os da NVIDIA e da AMD pedem o pacote embutido. Na HDRP, *Advanced Upscalers By Priority*. O primeiro da lista que a placa aceitar é usado.
4. **Unreal:** *Project Settings > Rendering*, Anti-Aliasing Method em **TSR**; escala com `r.ScreenPercentage`. DLSS, FSR e XeSS entram por plugin do fabricante, um de cada vez.
5. **Menu de opções:** técnica, qualidade, nitidez e geração de quadros **separados**. Mostre só o que a placa aceita. Escolha um padrão sozinho.

   | Modo | Escala por eixo | De 4K, renderiza |
   |---|---|---|
   | Nativo (DLAA e afins) | 100% | 3840×2160 |
   | Qualidade | 67% | 2560×1440 |
   | Equilibrado | 58 a 59% | cerca de 2240×1260 |
   | Desempenho | 50% | 1920×1080 |
   | Ultradesempenho | 33% | 1280×720 |

   Em 1080p, evite abaixo de Qualidade: faltam pixels para reconstruir.
6. **Geração de quadros, se for usar:**
   - só com **60 quadros reais** ou mais, porque ela não melhora a resposta do controle, só a fluidez;
   - junto da redução de latência do fabricante (Reflex, Anti-Lag 2, XeLL);
   - entregue a interface em camada separada, senão os textos tremem;
   - mostre o quadro real e o gerado separados quando medir.

## Testar

Compare com a imagem nativa, em **movimento**, não em captura parada:

- [ ] Grade, fio, folhagem e cabelo contra o céu
- [ ] Partículas, fumaça, vidro e holograma
- [ ] Objeto rápido em fundo parado, e câmera girando rápido
- [ ] Tela dentro do jogo e textura animada
- [ ] Corte de câmera, abertura de menu, teletransporte
- [ ] Texto da interface nítido em todos os modos
- [ ] Troca de técnica durante o jogo, sem reiniciar nem travar
- [ ] Alt+Tab, troca de resolução, HDR ligado e desligado

| Defeito | Causa provável |
|---|---|
| Rastro atrás do objeto | Falta vetor de movimento |
| Partícula some ou borra | Transparência sem máscara reativa |
| Tudo tremido | Jitter aplicado duas vezes ou com sinal trocado |
| Textura borrada | Mip bias não ajustado |
| Rastro depois do corte | Histórico não foi zerado |
| Interface tremendo | Interface entrou na geração de quadros |

## Conferir

- Quadros **e** tempo de resposta medidos em pelo menos uma placa de cada marca que você promete.
- O jogo atinge a meta mínima **sem** geração de quadros.
- Placa sem suporte cai no da engine, sem erro.
- Licença e créditos do SDK conferidos: cada fabricante tem regra de logotipo e de distribuição.

## Armadilhas

- **Upscaling para esconder jogo pesado.** Se 1080p nativo já não roda, o problema é outro.
- **DLSS 5 não é upscaling.** Ele redesenha luz e materiais, muda a arte do jogo, custa desempenho e só roda na série RTX 50. É decisão de direção de arte, em `jogo-mudanca`.
- **Trocar a DLL por conta própria** para uma versão mais nova pode funcionar e pode quebrar. Só com teste completo.

## Skills para usar junto

`grafico-directx12`, `grafico-vulkan`, `performance-optimization`, `game-ui-ux`.
