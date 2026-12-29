# Research: blockout in Unreal

Checked on 2026-12-28.

## How it works
**CubeGrid** divides space into cells. Grid faces are chosen and whole blocks pulled or pushed, which keeps everything aligned effortlessly. Corner mode moves only some of the cell's vertices and makes ramps. The grid can be rotated, repositioned with the gizmo or aligned to an existing mesh, which allows continuing earlier work.

**Modeling Mode** is the set of mesh tools inside the editor.

| Output | When |
|---|---|
| Static Mesh | Default: reusable, exportable and replaceable by art |
| Dynamic Mesh | Lives in the actor, good for experimenting |
| Volume | Trigger, blocker, area |

## How it is applied
The process is the same as in Unity's e-book, because it does not depend on the engine: simple shapes, color by function, names with measures, notes in the space, art only after approval.

## What to expect
- A new room in minutes.
- Ramps and stairs the character climbs without getting stuck.

## Sources
- CubeGrid: https://dev.epicgames.com/documentation/unreal-engine/cubegrid-tool-in-unreal-engine
- Process: https://unity.com/pt/blog/games/e-book-for-level-designers
- CubeGrid's shortcuts and outputs were read in the documentation. The rest (PolyEdit, complex collision, export) comes from general UE 5 knowledge: confirm in the project's version.
