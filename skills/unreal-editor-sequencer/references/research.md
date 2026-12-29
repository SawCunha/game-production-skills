# Research: Sequencer

Checked on 2026-12-28 in the UE 5.9 documentation and the `ue-sequencer-cinematics` skill (5.8).

## How it works
A **Level Sequence** is an asset with tracks and keys. In the level, a **Level Sequence Actor** binds it to the actors. Sequencer is the nonlinear editor where everything is assembled.

| Element | Role |
|---|---|
| Shots Track | Assembles shots in a main sequence |
| Camera Cut Track | Chooses the active camera |
| Transform and Animation | Movement |
| Event Track | Calls game logic |
| Audio | Sound and music |

Level Sequences use Restore State by default when they end.

## Changes in 5.9
- Clicking or dragging on the timeline while playing continues playing from the new point. There is a preference to pause.
- Sequencer no longer reevaluates on undo by default.
- Simple View shows component channels.
- Movie Render Graph gained Quick Render with a ready basic configuration.

## How it is applied
- A short in-game scene: one Level Sequence with 3 to 6 cuts and an event at the end.
- A long scene: one sequence per shot, with several people working at once.

## What to expect
- The player regains control looking where they should go.
- Changing one shot does not break the others.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes
- https://github.com/quodsoler/unreal-engine-skills
