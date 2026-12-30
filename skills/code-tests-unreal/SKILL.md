---
name: code-tests-unreal
description: Chooses the right type of automated test in Unreal and writes it in C++, among Low-Level Tests, Automation, Spec, CQTest, Functional Test and Gauntlet, with command line and CI runs. Use when the user mentions testing Unreal C++, an automation test, CQTest, functional test, Gauntlet, Catch2, GoogleTest or a test report. Not for testing the running game (game-test-rounds), tests with players (gd-playtest), measuring performance (code-performance) or Unity (code-tests-unity).
---

# Automated tests in Unreal

**Single goal:** the cheapest test that proves the behavior.

**Team:** `game-programmer` (Sonnet) writes, following a plan from `game-planner` (Opus). Work that splits goes to several at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

1. **How it works:** the macros of **this** version. They changed during 5.x, and many examples online are old.
2. **How it is applied:** tests in the project and in the engine's plugins.
3. **What is expected:** what hurts if it breaks?

## Choose

Start at the top and go down only if needed:

| Need | Use | Cost |
|---|---|---|
| Math and rules in a module without `UObject` | **Low-Level Tests** (Catch2) | Seconds, no editor. Laborious setup |
| Ordinary math and rules | **Automation**, `IMPLEMENT_SIMPLE_AUTOMATION_TEST` | Seconds, with the editor |
| Several cases with the same setup | **CQTest** or **Spec** | Same |
| Actor, collision, world | **CQTest** with a test world | Medium |
| A stretch of a level | **Functional Test**, in its own map | High |
| The whole packaged game | **Gauntlet** | Very high |

Small team: Automation or CQTest for rules, **one** Functional Test that opens the main level, and that is all. Gauntlet and Low-Level Tests only when a real pain justifies them.

GoogleTest works for a C++ library separate from the engine.

## Steps

1. Take the rule out of the actor: a function or `struct` that receives data and returns a result.
2. A dedicated test module, of the type that does not go into the final build.
3. Watch the test fail before the fix.

```cpp
#include "Misc/AutomationTest.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FSellReturnsHalf, "MyGame.Economy.SellReturnsHalf",
    EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FSellReturnsHalf::RunTest(const FString& Parameters)
{
    TestEqual(TEXT("selling for 100 returns 50"), FEconomy::SellValue(100), 50);
    return true;
}
```

   In old versions the mask is written `EAutomationTestFlags::ApplicationContextMask`. Follow what this engine's own tests use.
4. Dotted name, `MyGame.System.Case`: that is how a group is run.
5. Waiting in an async test is by condition with a limit, not by seconds.

## Fast and slow

Put the speed in the name: `MyGame.Fast.Economy.SellReturnsHalf` and `MyGame.Slow.Level.FirstWave`. **Whatever runs the game, the interface or a map is slow**, and so is what takes 2 seconds or more. Functional Tests always count as slow, whatever their name. Then each group runs alone, with `Automation RunTest MyGame.Fast` or `MyGame.Slow`. Existing tests keep their names until someone touches them: run them by their own prefix.

`../game-maestro/scripts/testruns.py due` says which group to run now, and `testruns.py report` reads the `.json` that `-ReportExportPath` leaves in the folder: it records the result, keeps the time of each test and names the ones in the wrong group. Without the file, `testruns.py record auto-fast pass --seconds 12`.

## Run

```bash
UnrealEditor-Cmd "$PWD/MyGame.uproject" -unattended -nullrhi -nosplash \
  -ExecCmds="Automation RunTest MyGame;Quit" -ReportExportPath="$PWD/Saved/Tests"
```

- It outputs JSON and HTML. `-ResumeRunTest`, with the same path, continues from the first one that did not run.
- `-nullrhi` does not draw: remove it for tests that compare images.
- Check the **report**, not only whether the program closed.

Gauntlet, with the editor:

```bash
RunUAT RunUnreal -project=MyGame.uproject -build=editor -test=UE.EditorAutomation -runtest=MyGame
```

For a packaged game, the test is `UE.TargetAutomation`.

## Check

- Fails without the change, passes with it.
- The report lists the test by name. A wrong filter runs zero tests and looks like success.
- The test module does not enter Shipping.

## Skills to combine

`ue-testing-debugging` (the most current, for 5.8), `unreal-automation-system` (Automation Driver and CI), `cpp-testing` (C++ outside the engine).

Sources in `references/research.md`.
