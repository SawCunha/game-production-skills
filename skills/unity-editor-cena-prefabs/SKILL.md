---
name: unity-editor-cena-prefabs
description: Organiza cenas, prefabs, variantes, pastas, nomes e cenas aditivas no Editor da Unity 6, e monta kits modulares reutilizáveis. Use quando falarem em Prefab, Prefab Variant, prefab aninhado, override, Hierarchy bagunçada, cena de teste (ginásio ou zoológico), kit modular, estrutura de pastas ou várias pessoas na mesma cena. Não use para modelar formas (unity-editor-blockout) nem para dados em ScriptableObject (parceira unity-scriptableobjects).
---

# Cenas e prefabs na Unity

**Objetivo único:** deixar peças e cenas organizadas de modo que uma mudança seja feita em um lugar só.

## Antes de mexer, pesquise

1. **Versão:** leia `ProjectSettings/ProjectVersion.txt` e abra o manual dessa versão em `docs.unity.com/en-us/engine/[versão]/manual/`.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** olhe o padrão que o projeto já segue. Ele vale mais do que o desta skill.

## Como agir

Se o Editor está ligado ao Claude pelo plugin oficial (`using-unity`, com `unity-cli` ou `unity-pipeline`), execute e confira com captura de tela. Se não, entregue o passo a passo com o caminho exato dos menus. Nunca edite `.unity` ou `.prefab` à mão sem controle de versão: são YAML com referências por identificador, e um erro quebra ligações em silêncio.

## Passos

1. **Pastas por assunto do jogo**, não por tipo de arquivo, quando o projeto cresce: `Assets/_Jogo/Torres/`, `Inimigos/`, `Niveis/`, `Compartilhado/`. Pacotes de terceiros ficam fora de `_Jogo`.
2. **Nomes que dizem tipo e medida:** `P_Parede_200x300` para prefab, `M_` material, `T_` textura, `SO_` dado. Em blockout, a medida no nome evita abrir a peça.
3. **Crie o prefab base** arrastando da Hierarchy para a janela Project. Raiz vazia com escala 1, visual em um filho. Assim a arte troca sem mexer em colisor e script.
4. **Crie variantes** para o que é "igual, mas": botão direito no prefab, *Create > Prefab Variant*. Mudança na base chega às variantes, menos no que cada uma sobrescreveu.
5. **Aninhe** o que se repete dentro de outros (uma tocha dentro da parede).
6. **Trate overrides como dívida.** No Inspector da instância, abra *Overrides* e decida: *Apply* (vale para todos) ou *Revert*. Diferença que deve ficar em muitas instâncias pede uma variante.
7. **Pivô e grade:** pivô no canto ou no centro da base, sempre igual dentro do kit, e medidas múltiplas da mesma unidade.
8. **Divida a cena:** uma cena de sistemas (câmera, luz, interface) e cenas de conteúdo carregadas de forma aditiva. Duas pessoas em cenas diferentes não entram em conflito.
9. **Monte duas cenas de apoio:** `Ginasio` (medir movimento) e `Zoologico` (todas as peças lado a lado, com nome flutuante).

## Conferir

- Na instância, *Overrides* mostra só posição e o que é proposital.
- Mudar a base muda as variantes: teste com uma cor.
- Peças do kit encaixam sem fresta com o Grid Snapping ligado.
- O Console não mostra "Missing Prefab" nem "Missing Script".
- Os `.meta` estão no controle de versão.

## Armadilhas

- **Mover arquivo fora do Editor** perde o `.meta` e quebra referências. Mova pela janela Project.
- **Variante de variante de variante.** Passou de dois níveis, ninguém sabe de onde vem o valor.
- **Escala não uniforme na raiz** deforma colisores e filhos.
- **Unpack Prefab** corta a ligação com o original. Use só para virar outra coisa.

## Skills de código para usar junto

`unity-csharp-scripting`, `unity-scriptableobjects`, `using-unity` (generate-editor-search-query para achar usos).
