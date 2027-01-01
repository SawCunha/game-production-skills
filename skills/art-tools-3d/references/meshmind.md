# MeshMind inside the flow of the game

MeshMind (partner skills `meshmind-*`, version 0.5.0 or newer) makes the file. This set decides what it should be, and puts it in the game. This page is the joint between the two. How to use each tool is in the partner skills.

## Contents

- Which path
- From the idea to the game
- Who does what
- What goes into the sheet, without asking again
- What comes back
- AI, and the decision of the user
- The computer
- What has no tool

## Which path

| The piece | Leads | Skeleton? |
|---|---|---|
| **Hard piece that stays still:** barrier, sign, furniture | `meshmind-asset` | No |
| **Piece with parts that turn or slide:** turret, wheel, door, chest | `meshmind-asset`, and `meshmind-character` only for the pivots (`moving-objects.md`) | No: a part with its own pivot |
| **What bends:** person, animal, creature, rope, tentacle | `meshmind-character` | Yes |
| **Clothes, fur, accessory** of a character | `meshmind-character` | The one of the body |
| **A model that arrived**, bought or from an artist, and needs UV, LODs, clothes or another skeleton | `meshmind-finish`, or `meshmind-character` | Depends |
| **Only a shape to test** in a prototype or blockout | `meshmind-shape`, stopping at the draft | No |

Organic and **without AI**? MeshMind does not sculpt a body. The body comes from the user, an artist or a library with a license; from there on, skeleton, clothes, fur and clips need no AI.

## From the idea to the game

| Stage | In this set | In MeshMind |
|---|---|---|
| 1. Who and why | `gd-story-bible` for the character, `naming.md` for the name | |
| 2. Look and budget | `art-direction-3d`, and the sheet of the piece in `art.md` | |
| 3. Movement | `art-animation-3d`: the list of clips in `docs/design/animation.md` | |
| 4. Task | `game-task`: **one piece, one task.** A character is several (below) | |
| 5. Sheet and form | The user approves the form, turning it in the page of `model_viewer` | `meshmind-asset` or `meshmind-character` |
| 6. UV, texture | One place for the color: bake there, or `textures.py` here | `meshmind-finish`, `texture_create` |
| 7. Skeleton, clothes, clips | `game-art-reviewer` looks at each sheet | `rig_create`, `rig_pose_test`, `clip_preview` |
| 8. Check | `check_model.py` of `art-import-3d` | `rig_inspect`, `asset_validate` |
| 9. Into the engine | `art-import-3d`, `unity-animation` or `ue-animation-system` | `meshmind-unity` |
| 10. In the game | Test scene, `game-art-reviewer`, `game-tester` | |
| 11. Store | `check_model.py --origins`: credits and what to declare | The `.provenance.json` of each file |

**A character as tasks**, each one seen and approved before the next, because each copies the one before:

1. Body with its final shape, UV and texture, standing still in the test scene
2. Skeleton, with the sheet of poses approved
3. The first three clips, walking in the game
4. Each piece of clothing that is swapped, and fur
5. The other clips, and the far versions

Order the body in gray first, and prove the mechanic with it. Clothes and fur for a character whose size still changes are thrown away.

## Who does what

MeshMind speaks of subagents of its own. Installed by this set, ours do it:

| Role there | Here | Rule |
|---|---|---|
| Coordinator | The main conversation | Asks the user, keeps the sheet |
| `asset-shaper`, `asset-finisher` | `game-artist` | One per piece: two do not write in the same `.blend` |
| `asset-reviewer` | `game-art-reviewer` | Did not make it. Opens the pictures before reading the numbers |
| Import and code: outfit exchange, springs, doors | `game-programmer` | Receives `delivery/` and the `.joints.json` |

Different pieces go in parallel, **except for AI models: one at a time on the whole computer.**

## What goes into the sheet, without asking again

| Question of the sheet | Answer is in |
|---|---|
| Engine, pipeline, weakest machine | `docs/technical/architecture.md`, `docs/design/art.md` |
| Camera, distance, how many together | `art.md`: "Character on screen" and budget |
| Style, colors, wear | `art.md`, `palette.json`. `texture_create` takes the hex of the role |
| Who it is, clothes, what it carries | `docs/design/story/bible.md` |
| Clips, which ones loop | `docs/design/animation.md` |
| Triangles | The budget of `art.md` is the start of the conversation. What the user agrees goes in `tris_max` and `part_limits` |
| Names | The standard of the project (`../../art-import-3d/references/delivery.md`): `SM_`, `SK_` |

Ask only for what is missing. What the user answers goes **also** into `art.md` or `animation.md`, or the next piece asks it again.

## What comes back

- `art/<Piece>/` holds the originals; only `delivery/` goes into the engine.
- **`docs/design/art.md`**, table of pieces: triangles measured, agent, hours, state, license.
- **`docs/design/animation.md`**: source and license of each clip, and the seconds after the cut.
- **`<asset>.joints.json`**: pivots, axis and limits for whoever programs doors, wheels and turrets. Blender is Z up: X stays, Y and Z change places in Unity.
- **What was not checked**, copied from `not_checked`, in the task. MeshMind opens nothing in an engine: bending, springs and LODs are approved in the game.

## AI, and the decision of the user

`art.generative_3d` in the configuration:

| Value | Model from a picture (`neural_generate_asset`) | Skeleton (`neural_rig_mesh`), movement (`neural_make_motion`) |
|---|---|---|
| `ask` | The user decides first | The user decides first |
| `no` | No | No |
| `rig` | No | Yes |
| `yes` | Yes | Yes |

Put on the table before the answer: the store asks for it to be declared (`store-steam`), it needs a video card and a program installed apart, and the result is a **draft**, which goes through `mesh_rebuild` and the rest of the path. Then write the value. Everything else in MeshMind works without AI.

- **Several pictures of the same character make one model:** `views`, with front, back and sides. Open arms, hands away from the body.
- **Only what may be sold:** never `accept_restricted_license` to get past an error.
- **One at a time.** `gpu_status` before, and `run_prefix` for a program without a tool. `state: waiting` means call again, and not another way.

## The computer

- Blender 5.2 LTS, and the server that the installer turns on. Check: `uv run ../game-tools/scripts/tools.py --root .`, and `blender_status` of MeshMind.
- UniRig and Kimodo are optional, and point to folders of this computer: `MESHMIND_UNIRIG_CWD`, `MESHMIND_KIMODO_CMD` and others, in the guide of MeshMind (`docs/character.md`). Put them in the **variables of the system**, and not in `.mcp.json`, which goes to git. Claude Code and OpenCode pass them on. For Antigravity, the installer copies them into its file: run it again after changing one.
- The server costs about 12 thousand tokens in the agent that loads every tool on opening.

## What has no tool

Faces with expressions, collars, pockets and folds, long hair, fur with transparency, simulated cloth, sculpting by hand. For those, a person in Blender (`game-business` for the contract), or the cheap way of the engine: `../../game-systems-3d/references/physics-characters.md`. Say it when planning, and not at the delivery.
