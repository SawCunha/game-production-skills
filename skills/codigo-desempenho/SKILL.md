---
name: codigo-desempenho
description: Mede, acha o gargalo e otimiza o desempenho de um jogo Unity ou Unreal, com metas em milissegundos, comparação antes e depois por script e trava contra piora. Use quando falarem em lento, FPS, travada, engasgo, otimizar, Profiler, Insights, alocação, garbage collector, Burst, Jobs, Tick, memória ou benchmark. Não use para DLSS e FSR (grafico-upscaling), engasgo de shader (grafico-directx12, grafico-vulkan) nem revisão geral de código (codigo-qualidade-csharp, codigo-qualidade-cpp).
---

# Desempenho

**Objetivo único:** cumprir a meta de tempo por quadro, com números antes e depois.

## Antes de otimizar, pesquise

1. **Como funciona:** o que a ferramenta mede na sua versão.
2. **Como é aplicado:** a meta está em `docs/tecnico/arquitetura.md`? Sem meta, não há o que cumprir.
3. **O que se espera:** qual é a máquina **mais fraca** que você promete? É nela que se mede.

| Quadros | Orçamento |
|---|---|
| 30 | 33,3 ms |
| 60 | 16,7 ms |
| 90 | 11,1 ms |
| 120 | 8,3 ms |

Pense em milissegundos. "Ganhei 10 FPS" não diz nada sem o ponto de partida.

## Passos

1. **Repita o problema** em um trecho fixo: mesma cena, mesmo caminho, mesma semente.
2. **Meça no build**, não no editor. Development para achar a causa, final para conferir.
3. **CPU ou GPU?** Baixe a resolução pela metade. Melhorou muito, é GPU. Não mudou, é CPU.
4. **Ache o maior item** e ignore o resto:

   | | Unity | Unreal |
   |---|---|---|
   | Visão geral | Profiler, Timeline | `stat unit`, Unreal Insights |
   | Causa na CPU | Hierarchy, coluna *GC Alloc* | Insights, `stat game` |
   | Causa na GPU | Frame Debugger, RenderDoc | `stat gpu`, `ProfileGPU` |
   | Memória | Memory Profiler | `memreport -full`, trilha de memória no Insights |

5. **Uma mudança**, medida de novo no mesmo trecho.
6. **Compare** com o script abaixo. Ganho dentro da variação normal é zero: desfaça.
7. **Registre** na ficha: antes, depois, máquina, versão.

## Compare com números

Exporte o tempo de cada quadro em CSV, um arquivo antes e outro depois:

```bash
uv run scripts/comparar_quadros.py antes.csv depois.csv --coluna ms --meta 16.7
```

Mostra mediana, p95, p99 e quantos quadros passaram da meta. **Quem joga sente o p99, não a média.** Sai com erro se piorou mais que `--tolerancia` (5%), então serve de trava em CI.

Rode cada lado três vezes. Se as três de um mesmo lado variam mais que o ganho, o trecho não serve para medir.

## Onde costuma estar

**CPU, nas duas engines**
- Trabalho por quadro que podia ser por evento ou a cada 0,2 s.
- Mil objetos com lógica própria: um gerente que percorre uma lista.
- Criar e destruir sem parar: reaproveite com *pool*.

**Unity**
- Alocação por quadro: LINQ, texto montado, `foreach` em interface, lambda que captura. A meta em jogo é zero.
- Muita conta em muitos itens: Jobs com Burst. ECS só com milhares de unidades, porque muda a arquitetura.
- Chamadas de desenho: SRP Batcher e materiais compartilhados.

**Unreal**
- `Tick` ligado à toa: desligue por padrão, use timer.
- Blueprint pesado em laço: leve **aquela** função para C++.
- Multidão: Mass, pelo mesmo motivo e custo da ECS.
- Coletor: muitos `UObject` pequenos. Use `struct`.

**GPU**
- Transparência em camadas, sombra de muitas luzes, resolução. Depois, `grafico-upscaling`.

**Memória**
- Textura é quase sempre a maior parte. Depois, som sem compressão e referência direta que carrega o jogo inteiro.

## Conferir

- Meta cumprida no **pior** trecho, na máquina mais fraca, após 15 minutos.
- O jogo continua igual: rode os testes e jogue o trecho.
- A melhora não trocou CPU por memória sem ninguém ver.

## Armadilhas

- **Otimizar por leitura.** O palpite sobre onde está o custo erra com frequência. Meça.
- **Complicar por 0,1 ms** que não está no caminho da meta.
- **Medir com o Deep Profile ligado.** Ele muda o resultado: serve para achar, não para medir.

## Skills para usar junto

`performance-optimization`, `game-perf-profiling`, `unity-performance`, `unity-ecs-dots`, `analyze-profiler-captures`, `ue-testing-debugging`, `ue-mass-entity`.

Fontes em `references/pesquisa.md`.
