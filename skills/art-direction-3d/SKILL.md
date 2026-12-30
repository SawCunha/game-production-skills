---
name: art-direction-3d
description: Defines the art direction of a 3D game on one page, with style, camera, scale, texture density, triangle and material limits, outline and shading in the engine, light, roles for color and an asset list with hours, and tests it with a real scene. Use when the user mentions the visual style of a 3D game, low poly, cartoon or toon look, outline, poly count, texel density, materials, how many triangles, 3D models that do not match each other or a fixed camera seen from above. Not for 2D or pixel art games (art-direction-2d), making the 3D models, lighting one scene (unity-editor-lighting, unreal-editor-lighting) or writing the shader (partner shader-programming).
---

# 3D art direction

**Single goal:** decide, before modeling, the rules that make every model look like the same game and run on the target machine.

**Team:** references go to `game-researcher`. The test scene and independent pieces go to one `game-programmer` each, after the style is approved. `game-reviewer` looks at the pictures. Whoever made it does not check it. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

This skill decides and tests. It does not model, and it does not use a generator of images or models. Who makes the models is asked in step 1.

## Research before deciding

1. **How it works:** read `game.md` or `concept.md`, and `docs/design/story/bible.md` if there is one. Who will make the models, in which program, and with how many hours a week? Buying or downloading a pack is an answer too, and then the style comes from the pack.
2. **How it is applied:** 5 games with **the same camera distance**, not only the same mood. What identifies a piece from there: outline, color, size, movement?
3. **What is expected:** the weakest machine it must run on, the frame rate, and how many things are on screen at the worst moment.

## The camera comes first

It decides everything else. Lock height, angle, field of view (or orthographic size) and the smallest and largest zoom.

- **Measure on the screen, not in the model.** How many pixels tall is the main character, or the most common enemy, at 1080p? That number says how much detail exists for the player.

| Height on screen, at 1080p | Detail that is seen |
|---|---|
| Up to 60 px | Silhouette and one or two colors. A face, bolts and text do not exist |
| 60 to 200 px | Big forms, color blocks, one mark that identifies |
| Over 200 px | Secondary forms, material, expression |

These ranges are a starting point: confirm with your own scene.

- **Seen from above, the roof is the face.** Cars, towers and people are recognized by the top: hood, hat, shoulders. Put the mark there.
- **Exaggerate** what identifies: wheels, weapon, head. Real proportions vanish from far away.

## Rules to lock

1. **Unit and scale:** 1 unit is 1 meter in Unity and 1 centimeter in Unreal. Write the height of a person, a door and a car, and put a 1.8 m doll in the test scene.
2. **Forward axis and pivot:** pivot on the ground, in the center, except for what turns (wheel, turret, door).
3. **Style of the form:** edge bevel, how round, how straight. One sentence and two pictures: right and wrong.
4. **Texture density:** one number of pixels per meter for the whole game, higher only for what gets close to the camera. Calculate from the camera: pixels the object takes on screen, divided by its size in meters. More than about twice that is memory nobody sees. **Flat color?** Then the rule is another: one shared palette texture, and no unwrapping to argue about.
5. **Triangles:** a limit per kind of piece, decided by the scene at the worst moment, not by a table from the internet. See "Test".
6. **Materials:** how many per piece (1 is the goal), which shader, which maps. One shader for almost everything keeps the look and the cost together.
7. **Outline and shading:** if there is an outline, which pieces have it, color, and thickness in pixels or in meters. How many tones of shadow. How to do it in each engine: `references/outline.md`.
8. **Light:** where the sun comes from, its color, and the shadow's. Never pure black. Same direction in every reference picture.
9. **Color by role:** one for the player, one for the enemy, one for what is picked up, and none of the three in the scenery. If installed, `color-palette` to offer 3, `color-game` to build and `color-check` on a screenshot.
10. **Fonts:** `typography`, if installed.

## The tests

In a scene **inside the engine**, with the game's camera, not in the modeling program:

- **Silhouette from the game camera:** everything in flat black. Can you tell enemy from ally, and one enemy from another?
- **Grayscale:** without color, does the piece pop from the ground?
- **Real size:** 1 meter from the screen, or at the distance of a console on a sofa. Then the smallest zoom.
- **In motion:** the outline flickers? The thin parts shimmer?
- **In the shadow:** the piece still reads when it is in the dark side.
- **The worst moment:** as many copies as the fullest wave, with effects. Measure the milliseconds with `code-performance`. This is where the triangle limit comes from: passed with room to spare, the limit is good.

Do the **one-piece test** before the list: one character, one enemy and one piece of scenery, finished, in this scene. Count the hours. Multiplied by the list, does it fit the schedule in `scope.md`?

## Options to choose

Show 3 styles that differ from each other, in the **same scene and camera**, drawn or built with simple forms. Save them in `.skills-jogo/evidence/`. Only the chosen one enters `docs/design/art/` (`../game-maestro/references/templates.md`, "Images").

## Asset list

```markdown
| Piece | Triangles | Materials | Moving parts or animations | Priority | State | Author and license | Hours |
```

Start with **blocks of the right size**, in the color of their role. The game is proven without art. Count variations that come cheap: the same car with another roof and color is another enemy.

## Origin and license

Every piece that is not yours enters the list with author, address, license and date. NC does not work for a sold game, and "free" without a written license does not either. Real cars, brands and logos are not free to use because the model was. Generative AI is the user's decision, made beforehand, and must be declared in the store (`store-steam`).

## Output: `docs/design/art.md`

```markdown
# Art
Feeling in three words: / References and what to take from each:
Camera: height, angle, field of view, zoom / Character on screen: ___ px at 1080p
Scale: / Pivot and axis: / Form:
Texture density: / Triangles by kind: / Materials and shader:
Outline: / Shadow tones: / Light:
Color by role:
Never:
## Pieces
## Origin and license
```

Record who made and who checked: `../game-maestro/scripts/work.py add`.

## Check

- Two pieces made on different days look like the same game, side by side, in the game's camera.
- The fullest moment holds the frame rate on the target machine.
- The listed hours fit. If not, cut pieces, then variations, and only last change the style.

## Pitfalls

- **Judging the model up close**, in the modeling program. The player never sees it from there.
- **Copying a triangle table from another game.** The camera and the number of copies are different.
- **An outline to fix pieces that do not stand out.** First color and light. The outline comes after.
- **Mixing packs** with another bevel, another texture density and another light painted on the texture.

## Next

`unity-editor-blockout` or `unreal-editor-blockout`, then `unity-editor-lighting` or `unreal-editor-lighting`. Partners: `game-visuals`, `shader-programming`, `create-game-assets`. The interface's art is still 2D: `art-ui-2d`.
