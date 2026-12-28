# Pesquisa: iluminação na Unreal

Verificado em 28/12/2026 na documentação da UE 5.9 e nas notas da 5.8.

## Como funciona
O **Environment Light Mixer** reúne em uma janela os componentes de luz do ambiente:

| Componente | Papel |
|---|---|
| Atmosphere Light | Direcional que age como sol, com Atmosphere Sun Light ligado |
| Sky Light | Luz do céu, preenche sombras |
| Sky Atmosphere | Cor do céu conforme o ângulo do sol |
| Volumetric Cloud | Nuvens |
| Exponential Height Fog | Neblina |

Só aparecem para criar os que ainda não existem no nível.

- **Lumen**: luz indireta e reflexos em tempo real.
- **Lumen Lite** (beta na 5.8): qualidade média, cerca de duas vezes mais rápida que a alta, com meta de 60 quadros no PlayStation 5. É o padrão nos portáteis atuais.
- **MegaLights**: muitas luzes com sombra por amostragem. Pronto para produção na 5.8, com menos ruído. Liga-se no projeto ou por Post Process Volume.
- **Nanite** ficou mais rápido na 5.9 em cenas densas.

## Como é aplicado
| Clima | Sol | Neblina | Contraste |
|---|---|---|---|
| Manhã calma | Baixo, quente | Leve | Médio |
| Tensão | Escondido, luz fria lateral | Densa ao longe | Alto |
| Pós-apocalíptico | Baixo, empoeirado | Densa e quente | Médio, pouca saturação |
| Noite jogável | Lua fria, luzes quentes no caminho | Leve | Alto, com o caminho claro |

## O que se espera
- Uma captura sem interface já mostra para onde ir.
- O quadro por segundo se mantém no pior ponto, não na média.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes
- https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available
- Exposição, vazamento de luz e comandos `stat` vêm de conhecimento geral da UE 5: confirme na versão do projeto.
