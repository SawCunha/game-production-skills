---
name: art-ui-2d
description: Draws the interface art of a 2D game, with icons, buttons, panels that stretch without distortion (nine-slice), bars, cursor, font and controller buttons. Use when the user mentions HUD art, icons, buttons, frames, panels, nine-slice, the game font or a cursor. Not for deciding screens and navigation (partner game-ui-ux) or programming the interface (create-ui, ue-ui-umg-slate).
---

# Interface art

**Single goal:** readable interface pieces that stretch and belong to the game's world.

**Team:** references and program versions with `game-researcher` (Haiku). Independent pieces go to one `game-programmer` (Sonnet) each, after the style is approved. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before drawing

1. **How it works:** does the list of screens and states exist? Without it, use `game-ui-ux`.
2. **How it is applied:** 3 games of the genre. What stays on screen all the time?
3. **What is expected:** smallest screen and greatest distance: phone in hand, console on the couch.

## Steps

1. **Icons** on a single grid (16, 24 or 32), with the same line weight and light. One idea per icon. Test at 1× and in grayscale.
2. **Nine-slice panel:** fixed corner, repeating side, filling middle. Draw small: a 24×24 panel with 8-pixel corners becomes any size. No detail on the side that stretches.
3. **Buttons with every state:** normal, focused, pressed, disabled. Focus is the most forgotten, and with a controller it matters most.
4. **Bars:** frame, background and fill as separate pieces. Change shape or number together with color.
5. **Font:** must include `ã ç é õ Ü` and punctuation. Long text in a pixel font is tiring: use it for titles. Check the license for **games**.
6. **Controller buttons:** one set per device (keyboard, Xbox, PlayStation, Switch). Kenney's pack is CC0. Stores require showing the right one.
7. **Text stays out of images.** Drawn text cannot be translated.

## Starting sizes

| Where | Text | Touch target |
|---|---|---|
| PC, 1080p | 18 px or more | |
| TV | 28 px or more | |
| Phone | 14 pt or more | 9 mm |
| Steam Deck | at least 12 px at 1280×800 | |

German takes about 30% more space: leave slack.

## Check

- [ ] Panel stretched to 3 sizes without distorting corners
- [ ] Readable over the lightest and darkest scenes
- [ ] Health, danger and items understood in grayscale
- [ ] The focus can be located without reading
- [ ] 5% margin at the edges, for TV

## Pitfalls

- **A frame prettier than the game.** The interface stays quiet until needed.
- **A new icon for each thing.** If it needs a caption, use the word.

## Skills to combine

`color-check` (contrast and color blindness) and `typography` (fonts and text sizes), if installed, `game-ui-ux`, `create-ui` (Unity), `ue-ui-umg-slate` (Unreal), `art-import-2d`.

Text and target sizes are a common starting point in the field. Check the guidelines of the store where the game will be published.
