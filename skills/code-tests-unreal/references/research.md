# Sources, checked on 2026-12-28

- Command line runs: https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine
- Low-Level Tests: https://dev.epicgames.com/documentation/en-us/unreal-engine/types-of-low-level-tests-in-unreal-engine
- Running all of them: https://dev.epicgames.com/documentation/unreal-engine/build-and-run-lowlevel-tests-in-unreal-engine
- Gauntlet: https://dev.epicgames.com/documentation/en-us/unreal-engine/running-gauntlet-tests-in-unreal-engine
- GoogleTest: https://github.com/google/googletest

## Low-Level Tests
An explicit test needs a `.Build.cs` with `TestModuleRules` and a `.Target.cs` with `TestTargetRules`. Catch2 is the default. All at once: `RunUAT BuildGraph -Script="Engine/Build/LowLevelTests.xml" -Target="Run Low Level Tests"`.

The cost table, `-nullrhi`, `-unattended` and the small-team advice are general knowledge. The C++ example was not compiled. Epic's pages were read through an automatic summary.
