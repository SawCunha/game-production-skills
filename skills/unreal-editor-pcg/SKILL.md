---
name: unreal-editor-pcg
description: Scatters content by rule in Unreal Editor 5 with PCG, in graphs that generate forests, rocks, fences and details respecting paths and play areas. Use when the user mentions PCG, Procedural Content Generation, PCG Graph, Surface Sampler, scattering trees, generating a city, a procedural forest or a spline with a fence in Unreal. Not for sculpting relief (unreal-editor-landscape), generating a dungeon by algorithm (partner procedural-gen) or C++ nodes (partner ue-procedural-generation).
---

# Rule-based content in Unreal with PCG

**Single goal:** fill space following the designer's rules, and redo everything automatically when the map changes.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject`. PCG changes a lot between versions: check node names in this editor's palette.
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** write the rules in plain words before the graph: "trees on flat ground, 5 m away from the trail, closer together near water".

## Steps

1. **Enable the plugin** *Procedural Content Generation Framework*. To sample Static Meshes, also enable PCG's *Geometry Script Interop*.
2. **Create the graph:** Content Browser, *Procedural > PCG > PCG Graph*.
3. **Place it in the level** by dragging the graph or with a **PCG Volume**, and link the graph in the PCG component.
4. **Build in order: read, generate, filter, vary, create.**

   | Stage | Typical nodes |
   |---|---|
   | Read the world | Get Landscape Data, Get Spline Data |
   | Generate points | Surface Sampler, Spline Sampler |
   | Filter by terrain | Normal To Density and Density Filter for slope |
   | Remove from play areas | Difference with volumes and trail splines |
   | Avoid overlap | Self Pruning |
   | Vary | Transform Points (rotation, scale, position) |
   | Create | Static Mesh Spawner with weights per mesh |

5. **Protect gameplay first.** Trail, arena and line of sight enter as exclusions before any decoration.
6. **Expose parameters** on the graph (density, distance from the trail, meshes) to tune per instance without opening it.
7. **Seed:** change it to vary and note the chosen one. Same seed and same input give the same result.
8. **Split into subgraphs:** trees, rocks, grass. Nobody can repair a giant graph.
9. **Choose when it generates:** on demand in the editor is the safe default. On load or at runtime only if the game needs it.
10. **Large map:** enable the component's partitioning, to generate by cells.

## Check

- Debug node by node: turn on the node's debug mode and look at the points. The tone shows density.
- Move the trail and generate again: it stays clear.
- Nothing floats or sinks on slopes.
- The critical path stays free, including for AI navigation.
- Generation time and frames per second measured at the final density.

## Pitfalls

- **Hand adjustments vanish** on the next generation. Hand-made parts stay outside PCG, with an exclusion there.
- **Bounds are not the mesh.** The overlap check uses boxes, so a tree with a wide canopy may disappear too much.
- **Density has two meanings:** how many points the sampler creates and each point's 0 to 1 value used in filters.
- **A perfect rule looks fake.** Leave clearings and clusters; nature is not uniform.
- **Points of interest by rule.** The places that tell a story are made by hand.

## Code skills to combine

`ue-procedural-generation`, `procedural-gen`, `ue-testing-debugging`.
