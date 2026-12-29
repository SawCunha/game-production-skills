---
name: code-quality-cpp
description: Keeps the C++ code of an Unreal game healthy, with Epic's standard, review, memory and garbage collection, static analysis through UBT, sanitizers and includes. Use when the user mentions reviewing C++, Epic's coding standard, clang-tidy, static analysis, ASan, a crash or dump, a defect only in Shipping, pointers, UPROPERTY, a collected UObject or refactoring C++. Not for writing tests (code-tests-unreal), slowness (code-performance) or C# (code-quality-csharp).
---

# C++ code quality in Unreal

**Single goal:** C++ code in Epic's standard, without dangling pointers and checked by tools.

**Team:** `game-programmer` (Sonnet) writes, following a plan from `game-planner` (Opus). Work that splits goes to several at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

1. **How it works:** Epic's standard for **this** engine version.
2. **How it is applied:** neighboring code in the project and in the engine itself.
3. **What is expected:** what UBT's analysis covers on this system.

**Beware of general C++ advice.** Good practice outside the engine can be a defect inside it.

| General C++ | In Unreal |
|---|---|
| `std::shared_ptr` and `unique_ptr` for everything | Never for `UObject`. For ordinary classes, `TSharedPtr` and `TUniquePtr` |
| `new` and `delete` | `NewObject`, `CreateDefaultSubobject`, `SpawnActor` |
| `std::vector`, `std::string` | `TArray`, `FString`, `FName`, `FText`. `std` types only at the border with an outside library |
| `auto` everywhere | Only in lambdas, long iterators and some templates |
| Exceptions | Checks and return values. `check`, `ensure`, `if` |
| `dynamic_cast` | `Cast<T>` |

`<atomic>`, `<limits>` and `<cmath>` are accepted.

## The standard in short

- C++20 at minimum.
- Prefixes: `U` object, `A` actor, `S` Slate widget, `I` interface, `T` template, `E` enum, `F` the rest, `b` boolean.
- `enum class`, with `uint8` if exposed to Blueprint. Always `override`. `nullptr`, never `NULL`.
- A function returning a boolean asks a question: `IsVisible()`.
- `#pragma once`, include only what is used, forward declare in headers, private code in `Private/`.
- `int32` and similar in data that is saved or sent over the network.

## Memory: the most common cause of crashes

1. Every `UObject` pointer stored in a class is a `UPROPERTY()` with `TObjectPtr<>`. Otherwise the collector takes the object and the pointer points to garbage.
2. Observing without owning: `TWeakObjectPtr`, checked before use.
3. Heavy asset: `TSoftObjectPtr`, loaded when needed.
4. Deferred lambda or timer: capture weakly. The actor may die first.
5. Before use: `IsValid(Obj)`, which also catches what is about to be destroyed.
6. Delegates: unbind in `EndPlay`.

## Automatic checks

1. **Static analysis** at compile time through UBT: `-StaticAnalyzer=Default` (also `VisualCpp`, `PVSStudio` or `Clang`). With Clang, add `-DisableUnity`.
2. **Sanitizers** for crashes nobody reproduces, on Linux and Android: `-EnableASan` (memory; on Android, deprecated since version 14, so `-EnableHWASan`), `-EnableTSan` (thread races, not on Android), `-EnableUBSan` (undefined behavior). The game runs 2 to 15 times slower: use the smallest scene that repeats the defect, one sanitizer at a time.
3. **Without unity build** now and then (`-DisableUnity`): it finds missing includes.
4. **clang-tidy** only in a library separate from the engine. It is not part of Epic's documented flow.
5. **`.clang-format`**: if the project has none, do not format whole files. It hides the change.

## Crashes

Read `references/crashes.md` when there is a crash, a `.dmp`, a stack that changes every time or a defect that only appears in the packaged game. In short: use the symbols of that very build, find the first function of the project, and for corruption run with `-stompmalloc`.

## Review

In this order: does what the task asks; pointers and collector; networking (does the server decide?); `Tick` that could be an event or timer; minimal Blueprint exposure; names and size.

Each finding has **severity, place, consequence and fix**.

## Refactor

- Renaming a class, property or enum exposed to Blueprint: `CoreRedirects` in `DefaultEngine.ini`, otherwise assets lose the link.
- Compile, open the child Blueprints and save. Live Coding does not handle header changes: close and compile.

## Check

- Compiles in Development **and** Shipping. The latter catches code that relied on a `check` with side effects.
- No new analysis warning.
- One map change and back, so the collector runs.

## Skills to combine

`ue-cpp-foundations`, `ue-testing-debugging`, `coding-guidance-cpp`, `static-analysis` and `sanitizers` (these two for C++ outside the engine). For crashes: `windbg-user-exception-triage` (Windows with WinDbg) and `ue-live-debugging` (Rider).

Sources in `references/research.md`.
