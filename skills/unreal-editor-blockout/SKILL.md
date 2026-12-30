---
name: unreal-editor-blockout
description: Builds a level blockout in Unreal Editor 5 with CubeGrid and Modeling Mode, with grid, measures in centimeters, colors by function and collision ready to play. Use when the user mentions CubeGrid, Modeling Mode, blockout, greybox, whitebox, BSP, a level prototype or modeling walls and stairs in Unreal. Not for deciding the layout (gd-level-design), terrain (unreal-editor-landscape) or organizing a large map (unreal-editor-world).
---

# Blockout in Unreal

**Single goal:** turn the plan from `gd-level-design` into a playable gray level with correct measures.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version:** the `EngineAssociation` field in the `.uproject`. Open that version's documentation at `dev.epicgames.com/documentation/unreal-engine/`.
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** metrics and piece list in `docs/design/levels/`. **Unreal's unit is the centimeter:** 2 m in the plan is 200 in the editor.

## How to act

If the editor is connected through Epic's official plugin (`unreal-mcp`), execute and check with a screenshot. If not, deliver the step-by-step. Save and commit before long sessions.

## Prepare

1. Start from the closest template (Third Person, First Person or Top Down), to already have a character and camera.
2. Turn on grid snapping in the viewport. Use 100 for masses and 50 or 10 for adjustments. CubeGrid has a cell of its own: set it to the same value with Ctrl + E and Ctrl + Q.
3. Leave a mannequin in the scene as a ruler.

## Build with CubeGrid

1. Mode selector, **Modeling**, **Create** category, **CubeGrid**.
2. Choose the output in the panel: **Static Mesh** (default), **Dynamic Mesh** or **Volume**.
3. Select and pull:

   | Action | Command |
   |---|---|
   | Select an area | Click and drag, or Shift + click |
   | Pull | **E** |
   | Push | **Q** |
   | Pull or push by dragging | Ctrl + drag |
   | Larger or smaller cell | Ctrl + E, Ctrl + Q |
   | Move the selection one cell | Shift + E, Shift + Q |
   | Corner mode (ramps) | **Z**, choose corners, pull, **Z** again |
   | Show the grid gizmo | **R** |

4. **Accept** to create. One mesh per room or set, not the whole level in one piece: rooms will need to move.
5. **Play now**, with the critical path ready.
6. **Refine** with PolyEdit and the ready-made shapes in the same Create category (Box, Stairs and others).

## Colors by function

Create a master material with a color parameter and one Material Instance per function. Use the same colors across the project: gray static, blue interactive, red breaks or hurts, green critical path, yellow goal. These colors are for the **ground and walls**. Units, towers and items use the colors of their role in `art.md`. Add a signal besides color. A **Text Render Actor** can annotate the intention in the scene.

## Hand over to art

1. Freeze after the playtest.
2. Export the meshes to FBX from the Content Browser (*Asset Actions > Export*).
3. Replace piece by piece, keeping pivot and measure.
4. For repeated sets, move to a **Level Instance** (`unreal-editor-world`).

## Check

- Critical path played from start to finish in Play In Editor.
- Measures equal to the metrics table, in centimeters.
- Collision visible in the viewport (*Show > Collision*): nothing invisible on the path.
- The camera does not enter walls in tight places.
- An outsider found the exit without help.

## Pitfalls

- **Scattered assets.** Each Accept creates a Static Mesh. Set the destination folder at the start and name things immediately.
- **Simple collision on a mesh with a hole.** An open door in a single mesh may be blocked. Use complex collision as simple in the blockout and redo it in art.
- **BSP (Geometry Brushes) is the old path.** Prefer CubeGrid and Modeling Mode.
- **Small cells from the start.** Begin large; early detail blocks change.

## Code skills to combine

`unreal-blueprints`, `ue-physics-collision`, `ue-ai-navigation`, `level-design`.
