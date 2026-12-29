# Research: world organization

Checked on 2026-12-28 in the UE 5.9 documentation.

## How it works
World Partition keeps the world in a single level, divided into cells. Each cell loads when a **streaming source** (by default, the player) comes within range.

| Setting | Default | Effect |
|---|---|---|
| Cell Size | 12,800 cm | Smaller: more cells and finer loading |
| Loading Range | 25,600 cm | Larger: fewer surprises and more memory |
| Is 2D | On | Turn off for a vertical world |

Epic suggests starting with a single partition: several can hurt performance.

**One file per actor (OFPA)** saves each actor separately, which lets two people edit the same level.

**When an actor loads**

| Is Spatially Loaded | Depends on |
|---|---|
| On | Distance and Data Layer |
| Off | Data Layer only |

**Level Instance and Packed Level Actor**

| | Level Instance | Packed Level Actor |
|---|---|---|
| Content | Any actor | Static Mesh only |
| Use | Points of interest, encounters | Buildings and visual decoration |
| Per-copy variation | Actor Filters, Property Overrides | No |
| Loading | By cell | As a single actor: keep it smaller than a cell |

Editing: Alt + double-click the instance in the Outliner, or *Level > Edit*. Only one at a time. Shift + L releases the selection restriction.

Tip from the documentation: build each instance in an editor-only level with the project's lighting.

## Useful commands
- `wp.Runtime.ToggleDrawRuntimeHash2D` and `3D`: cells
- `wp.Runtime.ToggleDrawStreamingSources`: sources
- `wp.Runtime.ToggleDrawStreamingPerfs`: performance
- `wp.Runtime.HLOD 0`: hides HLOD

## How it is applied
Epic used Level Instances for houses and points of interest and Packed Level Actors for hand-made buildings in the City Sample demo.

## What to expect
- Opening the map takes seconds, because only your region loads.
- The player never sees the world assembling itself.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/level-instancing-in-unreal-engine
