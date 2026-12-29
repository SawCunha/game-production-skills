---
name: gd-level-design
description: Plans a level on paper before the blockout, with character metrics, critical path, beats, pacing, landmarks and encounters, and checks the pacing with a script. Use when the user mentions level design, planning a map or level, layout, pacing, beats, encounters, players getting lost or a level that feels slow. Not for 2D tile levels (gd-levels-2d), building the geometry (unity-editor-blockout, unreal-editor-blockout) or sculpting terrain.
---

# Level design on paper

**Single goal:** decide a level's sequence of experiences and the space that produces it, while changing it still costs a sketch.

**Team:** research goes to `game-researcher` (Haiku), one per question, at the same time. The design decision stays in the conversation with the user. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

Read `loop.md`, `difficulty.md` and `references/research.md`. Look for:

1. **How it works:** 5 to 10 references of the place (photo, floor plan, map) and of similar levels.
2. **How it is applied:** the plan of an admired level of the genre: where are the landmark, the rest and the shortcut?
3. **What is expected:** length, what the player learns and what they tell afterwards?

## Steps

1. **Measure the character in the running game:** speed, jump (height and distance), height, width, weapon range, enemy detection distance. If the controls are not ready, note assumptions and measure later. Camera and controls are part of the level: if one changes, measure again.
2. **Write the intention in one sentence** and what is new here.
3. **List the beats:** each has a type (learn, explore, combat, puzzle, rest, vista, climax), an intensity from 0 to 1 and the distance to the next.
4. **Check the pacing:**

   ```bash
   uv run scripts/check_pacing.py assets/example-level.json
   ```

   The script computes duration, empty stretches and peaks without rest.
5. **Draw the plan** with the critical path (shortest), the golden path (what most people will do), detours that return to the path, landmarks and lines of sight.
6. **Guide without walls:** light, contrast, lines that point, motion, a landmark visible from afar. At each fork, say what attracts to the right side.
7. **Write the encounters:** where the player enters, what they see first, which options they have, where they take cover, how it ends.
8. **Test the locks:** is every key reachable before its door? From every point of no return, can the level be finished?

## Output: `docs/design/levels/[name].md`

```markdown
# Level: [name]
Intention: ___ | Novelty: ___ | Target length: ___ min
## Metrics used
| Measure | Value | Measured or assumed |
## Beats
| # | Place | Type | Intensity | Distance | What the player sees, decides and learns |
## Plan
[drawing or diagram with critical path, golden path and detours]
## Encounters
## Locks and keys
| Lock | Key | Where it is | Can the player get stuck? |
## Blockout list
[pieces with measures, in meters]
```

## Starting measures

Only while there is no real measurement. Replace soon.

| Element | Start |
|---|---|
| Door | 1.5 times the character's width and 1.25 times the height |
| Combat corridor | 3 times the character's width, or more |
| Mandatory gap | up to 70% of the maximum jump distance |
| Optional gap | up to 95% |

A third-person camera needs more space than the character: ceiling and walls must fit the camera.

## Check

- The script flags no peak without rest and no empty stretch, or each warning has a written reason.
- Each fork has an identified attraction.
- All measures in the list come from the metrics table.
- Someone else can build the blockout with only this document.

## Pitfalls

- **Floor plan realism.** Real buildings are confusing to play. Copy the impression of the place, not its plan.
- **Symmetry by reflex.** Equal sides remove orientation. Give each side a landmark.
- **The exception to blockouts.** If the appeal comes from mood and conversation, not movement, gray boxes answer nothing: test a short stretch with art, as Firewatch did.

## Next

Blockout: `unity-editor-blockout` or `unreal-editor-blockout`. Partners: `level-design` (lock checks in code), `procedural-gen`.
