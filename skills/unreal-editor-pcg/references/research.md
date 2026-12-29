# Research: PCG

Checked on 2026-12-28 in the UE 5.9 documentation.

## How it works
Level data (terrain, splines, volumes) enters the graph and becomes **points**. Nodes filter and change those points, and the remaining ones become meshes or actors. The result shows in the viewport while editing.

| Term | Is |
|---|---|
| Point | A place with position, bounds, color, density, steepness and seed |
| Density | A value normally between 0 and 1, used as weight and in filters |
| Attribute | An extra value you create |
| $Name | A fixed attribute, such as `$Position` |
| @Last | The last attribute written by the previous node |
| Tag | A label on a data set |
| Bounds | Occupied space; not exact collision |

Ten points in one group differ from ten groups of one point: some nodes act once per group.

Palette categories designers use most: Sampler, Spatial, Density, Filter, Point Ops, Spawner, Subgraph, Debug and Control Flow.

Useful tabs in the graph editor: Attributes (point values), Find, Profiling, Graph Parameters. Under *Window* are Log and Determinism.

A graph can become a **template** (*Graph Settings > Is Template*) for the next ones to start from.

The component's generation triggers: on load, on demand and at runtime.

There are also PCG Editor Mode, Shape Grammar (facades and structures), PCG Biome and the Procedural Vegetation Editor, each with its own documentation page.

## How it is applied
- Exclusion of the play area first, mass next, detail last.
- Unity's e-book makes the same recommendation for large environments: procedural for filling, by hand at the important moments.

## What to expect
- Changing the trail's route creates no vegetation rework.
- The artist adjusts 5 parameters, not 5 thousand trees.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-overview-for-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/pcg-development-guides
- The node names in the steps table come from general UE 5 knowledge: confirm in your version's palette.
