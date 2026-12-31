---
name: art-tools-3d
description: Chooses, sets up and operates free programs for the textures and materials of a 3D game, such as TextureCraft and MaterialCraft from ArtCraft, Material Maker, ArmorPaint and Krita, by command line and MCP, with the game's approved colors taken into them and a script that dresses ready models in new, used and wrecked states. Use when the user mentions TextureCraft, MaterialCraft, Material Maker, painting a texture on a 3D model, PBR maps, rust, wear, dirt, repeating materials, baking maps, exporting textures to Unity or Unreal, or setting up art programs for a 3D game. Not for what the textures should look like (art-direction-3d), checking and importing models (art-import-3d), 2D drawing programs (art-tools-2d), or modeling, which this set does not do.
---

# Art programs for 3D

**Single goal:** the look approved on paper reaching the engine as texture files, without redoing by hand what a command repeats.

**Team:** one `game-artist` per kind of piece, and `game-art-reviewer` looks at it in the running game. Installing asks the **user** first. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

**No modeling, no Blender, no picture made by AI.** These programs dress models that already exist, and create surfaces by layers and formulas. In the ArtCraft site, the *Craft Apps* are these programs; the main ArtCraft application generates images with AI and is not used here.

## 1. Does it need any of them?

| Approved family of materials (`art-direction-3d`) | Need |
|---|---|
| Flat color, one palette texture | **None.** The palette is a small image: `color-game` and Krita |
| Toon with outline, few stains | TextureCraft for the stains, or decals drawn in Krita |
| Hand-painted | Krita on the unwrapped texture, or TextureCraft on the model |
| Stylized PBR | TextureCraft, and MaterialCraft or Material Maker for ground and walls |
| Realistic PBR | Ready libraries first: `../art-direction-3d/references/libraries.md` |

## 2. Choose, and write it down

Read `[art]` in the configuration. If it is filled, use what is there. If not, propose **one per need**, and write the answer in `.skills-jogo/config.toml`:

| Key | First choice | Others |
|---|---|---|
| `textures_3d`: paint on the model | **TextureCraft** | ArmorPaint: about US$ 19 ready, free if you compile it. Material Maker paints too, as an experiment |
| `materials`: what repeats | **Material Maker**, stable, hundreds of ready materials | **MaterialCraft**, which the agent operates by command |
| `draw_2d`: stains, signs, palette | **Krita** | `art-tools-2d` |

The Craft Apps change every week and say so themselves: keep the exported PNGs in git, and not only the file of the program. Versions tested and commands: `references/commands.md`.

## 3. Set up

1. The user installs from the official page, or allows you to. ArtCraft Launcher installs and updates the Craft Apps.
2. **Colors first:**

   ```bash
   uv run scripts/textures.py palette --root .
   ```

   It joins `palette.json` from `color-game` (copy it to `docs/design/art/palette.json`, or say where it is in `art.palette`) and the tables of `docs/design/art.md`, and writes `art/palette.gpl`, which Krita, GIMP and Inkscape open. Changed a color? Run it again.
3. **Folders:** originals in `art/`, in Git LFS (`art.sources`), and only the exported maps in `Assets/Art` or `Content/Art`.
4. **Connected to the agent,** if the person wants to work together in the program: `references/commands.md`, "MCP". With locked folders.

## 4. Dress ready models

```bash
texturecraft-cli info art/models/pickup.glb        # the names of the parts
uv run scripts/textures.py paint art/models/pickup.glb --base "Contramão" --part Tire=#26242a --part Glass=skip \
  --dust "Chão" --state used --hard --out Assets/Art/Vehicles --root .
```

- `--base`, `--rust` and `--dust` take a hex or **the name of the color in the game's table**.
- **`--part NAME=COLOR`** for each material that is not the body: it receives dust, and not rust, because rubber and glass do not rust. `NAME=skip` for what stays as it is (glass). Without it, everything receives the color of the body.
- **`--name pickup_cacambeiros`**: the same model in the colors of another gang.
- `--state`: `new`, `used` or `wrecked`. The three of the same model, for damage in stages.
- `--hard`: stains with a hard edge, for comic. Without it, soft.
- It discovers the engine and exports in the right packing: URP, HDRP, Unreal. `--out` is the folder of the engine; without it, the maps stay in `art/textures/export`. It leaves a picture to look at, and a `.tcraft` project to paint over by hand.
- What already exists is not redone without `--replace`: there may be painting in it.
- Experiment without a model: `builtin:crate`.

**One model first.** Put it in the test scene, with the game's camera, light and outline. Approved, then the others with the same line.

**The model has to arrive with** unwrapped texture coordinates, one material per part that changes color (body, glass, tire) and correct normals: `check_model.py` of `art-import-3d`. Everything in one material comes out in one color.

## 5. Ground, wall, road

In Material Maker or MaterialCraft: start from a ready example, exchange the colors for those of the game, take away detail until it stops shining from afar, export, and see it **repeated 10 times** in the game's camera. A strong stain shows the repetition.

## Output

In `docs/design/art.md`, "Materials": program and version, the exact line used for each family, size, states. Then anyone redoes it.

## Check

- [ ] In the game's camera, each color is still the one approved (`color-check` on the screenshot)
- [ ] Rust and dirt do not cover what tells friend from enemy
- [ ] The three states can be told apart in the size of the game
- [ ] Normal map with the right side: raised looks raised
- [ ] Originals and exported files in git, with LFS

## Pitfalls

- **Judging in the program,** beautiful and close. The player sees 60 pixels.
- **Wear in everything, equal.** It loses the story of who takes care of the car.
- **4096 for a small car.** Pixels per meter are in `art-direction-3d`.

## Next

`art-import-3d` to put it in the engine, `unity-editor-lighting` or `unreal-editor-lighting`, `art-animation-3d`.
