# Fontes, conferidas em 28/12/2026

- Rodar por linha de comando: https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine
- Low-Level Tests: https://dev.epicgames.com/documentation/en-us/unreal-engine/types-of-low-level-tests-in-unreal-engine
- Executar todos: https://dev.epicgames.com/documentation/unreal-engine/build-and-run-lowlevel-tests-in-unreal-engine
- Gauntlet: https://dev.epicgames.com/documentation/en-us/unreal-engine/running-gauntlet-tests-in-unreal-engine
- GoogleTest: https://github.com/google/googletest

## Low-Level Tests
Um teste explícito precisa de um `.Build.cs` com `TestModuleRules` e um `.Target.cs` com `TestTargetRules`. Catch2 é o padrão. Todos de uma vez: `RunUAT BuildGraph -Script="Engine/Build/LowLevelTests.xml" -Target="Run Low Level Tests"`.

A tabela de custo, `-nullrhi`, `-unattended` e o conselho para equipe pequena são conhecimento geral. O exemplo em C++ não foi compilado. Páginas da Epic lidas por resumo automático.
