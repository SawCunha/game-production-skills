---
name: unreal-editor-world
description: Organizes maps in Unreal Editor 5 with World Partition, Data Layers, Level Instances, Packed Level Actors, One File Per Actor and HLOD, for large worlds and teamwork. Use when the user mentions World Partition, open world, streaming, Data Layer, Level Instance, Packed Level Actor, OFPA, HLOD, prefabs in Unreal or a map that is slow to open. Not for sculpting terrain (unreal-editor-landscape) or streaming in C++ (partner ue-world-level-streaming).
---

# World organization in Unreal

**Single goal:** decide what loads, when and who edits it, so the map fits memory and the team.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject` and whether the level already uses World Partition (*World Settings*).
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** map size, the player's top speed and how far they can see.

## Decide the structure

| Game | Structure |
|---|---|
| Arena or small levels | One level each. World Partition can have streaming off |
| Connected medium levels | One level with Data Layers per state |
| Open world | World Partition with streaming, HLOD and Data Layers |

World Partition on a small map adds work without gain. Tell the user so.

## Steps

1. **Create:** *File > New Level > Open World* already brings World Partition, one file per actor, Data Layers, HLOD and a 2 km terrain. Existing level: *Tools > Convert Level...*, starting with **Report Only**.
2. **Adjust the grid** in *World Settings > World Partition Setup > Runtime Settings*. Default: 128 m cell and 256 m range. Range formula:

       range ≥ top speed × loading time + distance at which the object must be seen

3. **Load only what will be edited:** *Window > World Partition > World Partition Editor*, drag the region, right-click, *Load Region from Selection*. Create named **Location Volumes** for each person's areas.
4. **Mark what can never vanish:** turn off **Is Spatially Loaded** on managers, sky and main light.
5. **Data Layers by world state**, not by object type: `DL_Bridge_Whole` and `DL_Bridge_Destroyed`. To organize by type in the editor, use editor-only Data Layers.
6. **Repeated sets become instances:** select, right-click, *Level > Actor Selection*:
   - **Create Level Instance** for a house, camp or encounter with gameplay.
   - **Create Packed Level Actor** for facades and visual-only decoration, because it groups meshes and draws faster.
7. **HLOD** for the horizon: generate it from the *Build* menu once content stabilizes.
8. **Test streaming by playing** at top speed, not only walking.

## Check

- Show the cells: `wp.Runtime.ToggleDrawRuntimeHash2D`.
- Cross the map at top speed: nothing pops in front of the player and the floor is never missing.
- Turn off HLOD (`wp.Runtime.HLOD 0`) and compare: does the horizon depend on it?
- Two people edited different areas and saved without conflict.
- Memory measured at the fullest point.

## Pitfalls

- **A Level Instance is not a Unity prefab.** All copies change together. Per-copy variation only with Actor Filters and Property Overrides.
- **A Packed Level Actor stores only Static Meshes.** Light, sound and logic are left out, with a warning in the Output Log.
- **Breaking a Level Instance cannot be undone.**
- **Entering an instance's edit mode clears the undo history.** Save first.
- **A large actor occupies the cell of its center** and may vanish when it unloads. Split it or turn off Is Spatially Loaded.
- **Old Streaming Volumes do not work** with World Partition. Use Data Layers or a streaming source.
- **An unfiltered Data Layer, in an online game, obeys only the server.**

## Code skills to combine

`ue-world-level-streaming`, `ue-networking-replication`, `ue-testing-debugging`, `unreal-mcp`.
