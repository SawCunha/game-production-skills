---
name: unreal-editor-mundo
description: Organiza mapas no Unreal Editor 5 com World Partition, Data Layers, Level Instances, Packed Level Actors, One File Per Actor e HLOD, para mundos grandes e trabalho em equipe. Use quando falarem em World Partition, mundo aberto, streaming, Data Layer, Level Instance, Packed Level Actor, OFPA, HLOD, "prefab na Unreal" ou mapa pesado de abrir. Não use para esculpir terreno (unreal-editor-paisagem) nem para streaming em C++ (parceira ue-world-level-streaming).
---

# Organização de mundo na Unreal

**Objetivo único:** decidir o que carrega, quando e quem edita, para o mapa caber na memória e na equipe.

## Antes de mexer, pesquise

1. **Versão** no `.uproject` e se o nível já usa World Partition (*World Settings*).
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** tamanho do mapa, velocidade máxima do jogador e distância até onde se enxerga.

## Decida a estrutura

| Jogo | Estrutura |
|---|---|
| Arena ou fases pequenas | Um nível por fase. World Partition pode ficar com streaming desligado |
| Fases médias ligadas | Um nível com Data Layers por estado |
| Mundo aberto | World Partition com streaming, HLOD e Data Layers |

World Partition em mapa pequeno acrescenta trabalho sem ganho. Diga isso ao usuário.

## Passos

1. **Crie:** *File > New Level > Open World* já traz World Partition, um arquivo por ator, Data Layers, HLOD e um terreno de 2 km. Nível antigo: *Tools > Convert Level...*, começando por **Report Only**.
2. **Ajuste a grade** em *World Settings > World Partition Setup > Runtime Settings*. Padrão: célula de 128 m e alcance de 256 m. Conta do alcance:

       alcance ≥ velocidade máxima × tempo de carregamento + distância em que o objeto precisa ser visto

3. **Carregue só o que vai editar:** *Window > World Partition > World Partition Editor*, arraste a região, botão direito, *Load Region from Selection*. Crie **Location Volumes** com nome para as áreas de cada pessoa.
4. **Marque o que nunca pode sumir:** desligue **Is Spatially Loaded** em gerentes, céu e luz principal.
5. **Data Layers por estado do mundo**, não por tipo de objeto: `DL_Ponte_Inteira` e `DL_Ponte_Destruida`. Para organizar por tipo no editor, use Data Layers só de editor.
6. **Conjuntos repetidos viram instância:** selecione, botão direito, *Level > Actor Selection*:
   - **Create Level Instance** para casa, acampamento, encontro com jogabilidade.
   - **Create Packed Level Actor** para fachada e decoração só visual, porque agrupa malhas e desenha mais rápido.
7. **HLOD** para o horizonte: gere pelo menu *Build* depois que o conteúdo estabilizar.
8. **Teste o streaming jogando** na velocidade máxima, não só andando.

## Conferir

- Mostre as células: `wp.Runtime.ToggleDrawRuntimeHash2D`.
- Atravesse o mapa na velocidade máxima: nada surge na frente do jogador e o chão nunca falta.
- Desligue o HLOD (`wp.Runtime.HLOD 0`) e compare: o horizonte depende dele?
- Duas pessoas editaram áreas diferentes e salvaram sem conflito.
- Memória medida no ponto mais cheio.

## Armadilhas

- **Level Instance não é prefab da Unity.** Todas as cópias mudam juntas. Variação por cópia só com Actor Filters e Property Overrides.
- **Packed Level Actor guarda só Static Mesh.** Luz, som e lógica ficam de fora, com aviso no Output Log.
- **Breaking uma Level Instance não tem desfazer.**
- **Entrar na edição de uma instância limpa o histórico de desfazer.** Salve antes.
- **Ator grande ocupa a célula do seu centro** e pode sumir quando ela descarrega. Divida ou desligue Is Spatially Loaded.
- **Streaming Volumes antigos não funcionam** com World Partition. Use Data Layers ou uma fonte de streaming.
- **Data Layer sem filtro, em jogo online, só obedece ao servidor.**

## Skills de código para usar junto

`ue-world-level-streaming`, `ue-networking-replication`, `ue-testing-debugging`, plugin oficial da Epic.
