---
name: unreal-editor-landscape
description: Creates and sculpts terrain in Unreal Editor 5 with Landscape, including valid sizes, non-destructive edit layers, splines, patches, painting and heightmap import. Use when the user mentions Landscape, terrain in Unreal, heightmap, Edit Layers, Landscape Spline, a road on terrain, painting grass and rock or Mesh Terrain. Not for scattering objects by rule (unreal-editor-pcg) or map streaming (unreal-editor-world).
---

# Terrain in Unreal with Landscape

**Single goal:** make a terrain that guides the player and stays editable until the end of production.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject`. Read that version's Landscape pages.
2. **How it works and is applied:** `references/research.md`, with the size table.
3. **What is expected:** the plan in `docs/design/levels/` and references of real relief. If the map was not played in gray yet, `../gd-level-design/references/map-prototype.md` first.

## Steps

1. **Choose the size first.** Only some dimensions are valid. At default scale each quad is 1 m, so 1009 gives about 1 km. Start with the smallest that serves.
2. **Create:** **Landscape** mode, **Manage** tab, **New**. Fill in sections, components and scale from the table.
3. **Build the edit layers** (on by default in a new Landscape). One per type of decision:
   - `Base`: large masses.
   - `Detail`: fine relief.
   - `Paint`: textures.
   - A **Splines** layer: roads and rivers.
   - A **Patches** layer: building plateaus.

   Lock the ones not in use.
4. **Sculpt from large to small** and **play at each stage** with the real character.
5. **Roads by spline**, not by hand: when the road moves, the terrain adjusts itself.
6. **Paint with few layers**, each with one message. Let slope and height decide rock and snow inside the material.
7. **Vegetation last:** by hand with Foliage mode in the places that count, by rule with `unreal-editor-pcg` elsewhere.

**A real place:** elevation data with a license that allows selling, registered in `art.md`; 16 bits, in a size from the table; height scale calculated from the data. Then shrink and simplify for the game: `../gd-level-design/references/map-prototype.md`, "Map of a real place".

## Check

- *Lit > Visualizers > Layer Contribution* shows each layer has only what it should.
- Hiding the `Detail` layer still leaves a playable terrain.
- The character neither slides nor gets stuck on the critical path.
- The next goal is visible from high points.
- Performance measured from the worst viewpoint.

## Pitfalls

- **Default limit of 8 edit layers** per Landscape (it is not the number of paint layers), adjustable in Project Settings, Landscape. Plan their use.
- **Collapse All Layers is destructive** and removes Blueprint Brushes. Copy the level first.
- **Deleting a layer deletes what is on it**, brushes included. Prefer hiding.
- **Splines and Patches layers do not accept a brush.** If the brush does not work, check the active layer.
- **Mesh Terrain is experimental.** It allows shapes Landscape cannot make, but do not bet production on it without testing.
- **A heightmap of invalid size** is adjusted and loses alignment. Export at a size from the table, in 16 bits.

## Code skills to combine

`ue-procedural-generation`, `ue-materials-rendering`, `ue-world-level-streaming`.
