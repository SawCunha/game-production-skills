---
name: codigo-qualidade-cpp
description: Mantém a qualidade do código C++ de um jogo Unreal, com o padrão da Epic, revisão, memória e coletor de lixo, análise estática pelo UBT, sanitizers e includes. Use quando falarem em revisar C++, padrão da Epic, coding standard, clang-tidy, análise estática, ASan, "crash aleatório", ponteiro, UPROPERTY, UObject coletado ou refatorar C++. Não use para escrever testes (codigo-testes-unreal), lentidão (codigo-desempenho) nem C# (codigo-qualidade-csharp).
---

# Qualidade do código C++ na Unreal

**Objetivo único:** código C++ no padrão da Epic, sem ponteiro solto e conferido por ferramenta.

## Antes de escrever, pesquise

1. **Como funciona:** o padrão da Epic da **sua** versão da engine.
2. **Como é aplicado:** código vizinho no projeto e na própria engine.
3. **O que se espera:** o que a análise do UBT cobre no seu sistema.

**Cuidado com conselho de C++ comum.** Boa prática fora da engine pode ser defeito dentro dela.

| C++ comum | Na Unreal |
|---|---|
| `std::shared_ptr` e `unique_ptr` para tudo | Nunca para `UObject`. Para classe comum, `TSharedPtr` e `TUniquePtr` |
| `new` e `delete` | `NewObject`, `CreateDefaultSubobject`, `SpawnActor` |
| `std::vector`, `std::string` | `TArray`, `FString`, `FName`, `FText`. Os `std` só na fronteira com biblioteca de fora |
| `auto` em todo lugar | Só em lambda, iterador comprido e alguns templates |
| Exceções | Conferência e retorno. `check`, `ensure`, `if` |
| `dynamic_cast` | `Cast<T>` |

`<atomic>`, `<limits>` e `<cmath>` são aceitos.

## O padrão em resumo

- C++20 no mínimo.
- Prefixos: `U` objeto, `A` ator, `S` widget Slate, `I` interface, `T` template, `E` enum, `F` o resto, `b` booleano.
- `enum class`, com `uint8` se for para Blueprint. `override` sempre. `nullptr`, nunca `NULL`.
- Função que devolve booleano faz pergunta: `IsVisible()`.
- `#pragma once`, include só do que usa, declaração antecipada no cabeçalho, privado em `Private/`.
- `int32` e afins em dado salvo ou enviado pela rede.

## Memória: a causa mais comum de queda

1. Todo ponteiro para `UObject` guardado em classe é `UPROPERTY()` com `TObjectPtr<>`. Sem isso, o coletor leva o objeto e o ponteiro aponta para lixo.
2. Só observando, sem ser dono: `TWeakObjectPtr`, conferido antes de usar.
3. Asset pesado: `TSoftObjectPtr`, carregado quando precisar.
4. Lambda adiada e timer: capture fraco. O ator pode morrer antes.
5. Antes de usar: `IsValid(Obj)`, que também pega o que está para ser destruído.
6. Delegate: cancele em `EndPlay`.

## Conferência automática

1. **Análise estática**, na compilação pelo UBT: `-StaticAnalyzer=Default` (também `VisualCpp`, `PVSStudio` ou `Clang`). Com Clang, acrescente `-DisableUnity`.
2. **Sanitizers** para queda que ninguém reproduz, em Linux e Android: `-EnableASan` (memória), `-EnableTSan` (corrida entre threads, não no Android), `-EnableUBSan` (comportamento indefinido). O jogo fica de 2 a 15 vezes mais lento: rode a menor cena que repete o defeito, um por vez.
3. **Sem unity build** de vez em quando (`-DisableUnity`): acha include que faltava.
4. **clang-tidy** só em biblioteca separada da engine. Não faz parte do fluxo documentado da Epic.
5. **`.clang-format`**: se não há um no projeto, não formate arquivo inteiro. Esconde a mudança.

## Revisar

Nesta ordem: faz o que a ficha pede; ponteiro e coletor; rede (servidor manda?); `Tick` que podia ser evento ou timer; exposição a Blueprint no mínimo; nome e tamanho.

Cada achado tem **gravidade, lugar, consequência e correção**.

## Refatorar

- Renomear classe, propriedade ou enum exposto a Blueprint: `CoreRedirects` no `DefaultEngine.ini`, senão os assets perdem a ligação.
- Compile, abra os Blueprints filhos e salve. Live Coding não serve para mudar cabeçalho: feche e compile.

## Conferir

- Compila em Development **e** Shipping. O segundo pega código que dependia de `check` com efeito colateral.
- Sem aviso novo na análise.
- Uma troca de mapa e volta, para o coletor passar.

## Skills para usar junto

`ue-cpp-foundations`, `ue-testing-debugging`, `coding-guidance-cpp`, `static-analysis` e `sanitizers` (as duas últimas para C++ fora da engine).

Fontes em `references/pesquisa.md`.
