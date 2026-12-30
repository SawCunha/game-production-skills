---
name: code-tests-unity
description: Decides what to test and writes automated C# tests in Unity with the Unity Test Framework, in EditMode and PlayMode, with coverage and CI runs. Use when the user mentions unit tests, NUnit, EditMode, PlayMode, UnityTest, TDD, coverage, a flaky test or testing the game's C#. Not for testing the running game (game-test-rounds), tests with players (gd-playtest), measuring performance (code-performance) or Unreal (code-tests-unreal).
---

# Automated tests in Unity

**Single goal:** tests that warn when the game breaks, and that nobody wants to turn off.

**Team:** `game-programmer` (Sonnet) writes, following a plan from `game-planner` (Opus). Work that splits goes to several at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

1. **How it works:** the version of `com.unity.test-framework` in `manifest.json`. 1.x and 2.x differ.
2. **How it is applied:** tests that already exist in the project.
3. **What is expected:** what hurts if it breaks? Test that.

## What is worth testing

| Well worth it | Sometimes | Not worth it |
|---|---|---|
| Rules and math: damage, cost, economy | A scene flow: open, win, return | Looks and feel |
| Saving and loading, with old and corrupted files | Physics with a clear result | Unity's code |
| Every fixed defect | Main interface | A balancing number that changes weekly |

Small game: 20 good tests on the first two rows of the left column are worth more than 80% coverage.

## EditMode or PlayMode

- **EditMode**: fast, without running the game. Most tests live here. It requires rules in plain C# classes.
- **PlayMode**: runs the game. Only for what depends on frames, physics or a scene.

If everything requires PlayMode, the problem is code separation, not the test.

## Steps

1. Create `Tests/EditMode` and `Tests/PlayMode`, each with a test asmdef referencing the game's.
2. Write the test **before** the fix and watch it fail. A test that never failed proved nothing.
3. One behavior per test, with a name that tells the story: `Sell_FrozenTower_ReturnsHalf`.

```csharp
public class WalletTests
{
    [TestCase(100, 50)]
    [TestCase(0, 0)]
    public void Sell_ReturnsHalf(int cost, int expected)
    {
        var wallet = new Wallet();
        wallet.Sell(cost);
        Assert.AreEqual(expected, wallet.Balance);
    }
}
```

4. In PlayMode, wait for the **condition** with a time limit, not a fixed number of seconds. Destroy what was created in `TearDown`.
5. Async code: `[Test] public async Task`. Do not use `[UnityTest]` with `Task`, nor `Assert.ThrowsAsync`, which can freeze the editor: catch the exception and check it afterwards.
6. Randomness: a fixed seed, passed from outside.

## Fast and slow

Mark whatever takes more than a second or two, and everything that opens a scene, with `[Category("Slow")]`. The fast ones run at every wave, the slow ones from time to time: `../game-maestro/scripts/testruns.py due` says when.

```bash
Unity -batchmode -projectPath . -runTests -testPlatform EditMode -testCategory "!Slow" -testResults fast.xml -logFile -
Unity -batchmode -projectPath . -runTests -testPlatform PlayMode -testCategory "Slow" -testResults slow.xml -logFile -
```

- Opening Unity costs more than the fast tests. With the editor open and connected, run them there.
- After each run: `testruns.py record auto-fast pass --seconds 12`, or `auto-slow`.
- `auto-fast` counts EditMode and the PlayMode tests without the mark. Record `pass` only if both passed.

## Run

With the CLI, use the `unity-cli` skill. Directly, with the editor closed:

```bash
Unity -batchmode -projectPath . -runTests -testPlatform EditMode -testResults resultado.xml -logFile -
```

Do not combine `-quit` with `-runTests`: the editor may close before finishing.

**Coverage** (package `com.unity.testtools.codecoverage`) takes three runs:

```bash
Unity -batchmode -projectPath . -runTests -testPlatform editmode -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "assemblyFilters:+Game.*;dontClear"
Unity -batchmode -projectPath . -runTests -testPlatform playmode -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "assemblyFilters:+Game.*;dontClear"
Unity -batchmode -projectPath . -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "generateHtmlReport;assemblyFilters:+Game.*" -quit
```

Use coverage to find important rules **without** a test, not as a target.

## CI for one person

EditMode on every push; PlayMode and the build once a day or before a version. Unity licensing on a server has its own rules: check yours.

## Check

- The new test fails without the change and passes with it.
- The EditMode suite runs in under a minute.
- Ran ten times with the same result.

## Flaky tests

Fix or delete within a day. Common causes: order between tests, a static that was not reset, waiting by time, a loose seed. Retrying until it passes hides real defects.

## Skills to combine

`unity-tests-write`, `unity-testing`, `unity-test-framework`, `test-review`, `unity-cli`.

Sources in `references/research.md`.
