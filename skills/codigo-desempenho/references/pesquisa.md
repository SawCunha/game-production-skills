# Fontes, conferidas em 28/12/2026

- Unity Performance Testing: https://docs.unity3d.com/Packages/com.unity.test-framework.performance@3.1/manual/index.html
  - Referencie `Unity.PerformanceTesting` no asmdef de testes, deixe um só nível de qualidade e desligue o VSync.
- Entities 1.4: https://docs.unity3d.com/Packages/com.unity.entities@1.4/changelog/CHANGELOG.html
  - `Entities.ForEach` e Aspects são obsoletos. Use `IJobEntity` e `SystemAPI.Query`.
- Coletor na Unity 7000.0: IL2CPP usa Boehm, incremental por padrão. Com CoreCLR, o coletor é outro, e conselho antigo sobre modo incremental não vale.
  https://docs.unity.com/en-us/engine/7000.0/manual/programming-environment/overview-of-dot-net-in-unity/csharp-compiler

"Onde costuma estar" e os comandos `stat` vêm de conhecimento geral das engines. Use como lista de suspeitos, nunca no lugar da medida.
