# Crashes in Unreal

Checked on 2026-12-29 in Epic's documentation and forums. Items marked (general) come from general UE 5 knowledge: confirm in the project's version.

## Contents
- Collect
- Read the stack
- What the message says
- Memory corruption
- Only in Shipping
- Be ready for the next one
- Check

## Collect

| Where it crashed | Where the report is |
|---|---|
| Editor | `Saved/Crashes` in the project |
| Packaged game on Windows | `%LOCALAPPDATA%/ProjectName/Saved/Crashes` on the player's machine |

Each folder usually has the game log, `CrashContext.runtime-xml` (version, message, stack and game data) and, on Windows, a `.dmp`. Start with the XML and the last lines of the log: they often answer alone.

A dump may hold personal data from memory: ask before sending it to anyone.

## Read the stack

1. **Symbols of that very build.** A `.pdb` from another compilation gives a convincing and wrong stack. For the engine's own functions, install the *Editor symbols for debugging* in the launcher. (general)
2. Open the `.dmp` in Visual Studio or Rider, point to the `.exe` and `.pdb` of the build and start debugging. In WinDbg, use `windbg-user-exception-triage`, if installed. With Rider connected, `ue-live-debugging`.
3. Go down to the **first function of the project**. The engine frame on top is where it hurt, rarely where it started.
4. Write what the stack proves and what is still a guess.

## What the message says

| Message | Look for |
|---|---|
| `Assertion failed` | A `check` or `verify` that did not hold: read the condition in the source line |
| `Ensure condition failed` | Does not stop the game, but the first one often announces the crash that comes later |
| `EXCEPTION_ACCESS_VIOLATION` at an address near zero | Null pointer: which one, on that line? |
| The same at `0xffffffffffffffff` or a strange address | Object already destroyed or collected: missing `UPROPERTY`, late lambda or timer (general) |
| `Array index out of bounds` | Array changed while being walked, or stored index |
| Out of memory | Growth across maps: `memreport -full` before and after (general) |
| GPU crash, device removed | Driver, shader or overload. It is not in the game's C++ stack (general) |

## Memory corruption

Suspect it when the stack **changes every time**, or the crash is inside the allocator or the collector.

1. Run with **`-stompmalloc`** (or `-stomp2malloc`). The engine swaps the main allocator for one that stops at the moment of the bad access. It is very slow: use a small scene that repeats the defect.
2. **Address Sanitizer** on Linux: `-EnableASan` in UBT. On Android, ASan has been deprecated since version 14: use `-EnableHWASan`, and test first, because there are reports of it failing with statically linked libraries.
3. For the collector, force it often: `gc.CollectGarbageEveryFrame 1`. A pointer without `UPROPERTY` breaks fast. (general)
4. Change one thing at a time and repeat the same number of tries. "It did not crash twice" proves nothing in a rare defect.

## Only in Shipping

(general)

- `check` does not run in Shipping. If the condition also **did** something, that something vanished. Use `verify`, or separate the call.
- Uninitialized variable: other configurations may hide it. Initialize every member in the header.
- Content that was not cooked: a path loaded by text. Add it to the folders to cook or use a soft reference.
- Try **Test** before Shipping: almost the same optimization, with logs and profiling.

## Be ready for the next one

1. Package with **Include Crash Reporter** and with debug files.
2. Store the `.pdb` files and the `.exe` of each published version.
3. Add game context to the report: `FPlatformCrashContext::SetGameData(TEXT("Map"), MapName)`. It appears in `CrashContext.runtime-xml`.
4. If reports will be sent to a service, tell the player what is sent (`game-release`).

## Check

- The defect is repeated before the fix and gone after it, **in the same configuration** where it happened.
- The cause explains the whole stack, not only the last line.
- Added a null check? Say why the pointer was null. Otherwise the defect only moved.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/crash-reporting-in-unreal-engine
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-clang-sanitizers-in-unreal-engine-projects
- https://forums.unrealengine.com/t/stompmalloc-best-practices/2656264
- https://forums.unrealengine.com/t/memory-crash/2602477
- https://forums.unrealengine.com/t/not-possible-to-use-hwasan-to-track-down-memory-issues-on-android/2568695
