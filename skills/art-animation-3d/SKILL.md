---
name: art-animation-3d
description: Plans and judges 3D animation for games without modeling or keyframing, from the list of clips each character needs and where to get them, to the weight of a hit, response time, transitions, feet that do not slide and performance. Use when the user mentions 3D character animation, walk or attack animation, Mixamo, mocap, retargeting, root motion, blend tree, a hit without weight, sliding feet or stiff movement in 3D. Not for sprites (art-animation-2d), camera and film scenes (gd-storyboard), creating models or keyframes in Blender, or wiring the Animator or Anim Blueprint (partners unity-animation, ue-animation-system).
---

# 3D animation

**Single goal:** the character obeys the button at once, and still seems to weigh something.

**Team:** `game-artist` chooses and judges, `game-programmer` wires. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

This set does not model or keyframe. It decides what is needed, finds it, tunes it in the engine and says what is wrong.

## 1. Does it need a skeleton?

The cheapest that works, from first to last: move and tilt by code (cars, towers, boxes, birds far away); a few poses exchanged in steps, which is also a style; **ready clips**; clips ordered from an animator. A tower defense with cars may need none of the last ones.

## 2. The list

Only what the player will **see from the game's camera**. One line per clip in `docs/design/animation.md`:

```markdown
| Clip | Who | Loops | Seconds | Hits at | Can leave at | Source, license | State |
```

| Character | Starts with | Comes later |
|---|---|---|
| Player on foot | idle, walk, run, main action, hit, death | turn, stop, fall and land, idle variations |
| Enemy | move, **warning**, attack, hit, death | second attack, getting up |
| Extra in the scene | one loop, started at a random point | another loop |

**One skeleton for all humans.** Each new skeleton multiplies the list. Decide it before the second character.

## 3. Where to get it

`../art-direction-3d/references/libraries.md` has addresses and licenses. Then: humanoid **retargeting** in the engine, same pack for the same character (mixed packs look like different people), and the license written in the row. Ordering from someone: send the list, the camera, a reference video and the seconds (`game-business`).

## 4. Response and weight

Every action has three parts: **preparation**, **contact**, **recovery**.

| Whose | Preparation | Why |
|---|---|---|
| Player | Very short: 2 to 5 frames in 60 | The wait between the button and the result is felt as delay |
| Player's heavy blow | 8 to 15 | Weight, if the risk is part of the choice |
| Enemy | 20 to 60, with a clear pose | It is the warning. The player needs time to answer |

- **Weight is after.** Follow-through, body that takes time to return, foot that settles. Leave it long, and **allow the player to leave it early**: mark "can leave at" in the clip.
- **At the contact:** 2 to 5 stopped frames, reaction of who was hit in the direction of the blow, sound, particle and a small camera shake. The animation alone never gives weight. `game-feel` guide and `audio-direction` have the rest.
- **The hit follows the drawing**, by an event in the clip, and not by a loose timer.
- **Who is light** starts and stops at once. **Who is heavy** takes time to do both, and the head arrives late.

## 5. Movement

- **Feet do not slide:** speed of the character = distance of the stride ÷ time of the cycle. Adjust the playback speed, within about 20%, or use the clip whose speed is right.
- **Root motion** (the clip moves the character) for blows, climbing and scenes. **Movement by code** for what the player drives. Choose per action, and write it.
- **Transitions:** 0.1 to 0.2 s. For urgent actions (dodge, hit), near zero. If two clips do not join, make one leave on the same foot the other starts with.
- **Layers:** legs walk while the torso aims.
- Feet on slopes and look at the target (IK) last, and only if it is seen.

## 6. Judge

1. **Black silhouette**, at the size of the game: can each action be told apart in a stopped image?
2. **Slow**, at a quarter of the speed, and then normal, 20 times in a row.
3. **With the button in the hand**, and not watching the clip. Film the hand and the screen together to count frames.
4. All together: 20 enemies not walking in step (random start and small speed variation).

## 7. Cost

Few bones for whoever is far. Animation off when not on the screen, updated less often in the distance. For crowds, animation baked in texture. Measure with `code-performance`.

## Check

- [ ] The list has no clip that the camera never shows
- [ ] Every clip has a source and a license
- [ ] The main action answers in up to 0.1 s
- [ ] The enemy's warning is understood with the sound off
- [ ] Feet do not slide at the three speeds

## Pitfalls

- **Beautiful clip, dead control.** The start is cut without mercy.
- **State machine with everything connected to everything.** Draw it before.
- **Animating before the mechanic is approved** in the prototype with boxes.

## Next

`art-direction-3d`, `audio-direction`, `game-task`.

Sources, checked in December 2026: Jonathan Cooper's chapter on the 12 principles in games (GameDeveloper), an article on gameplay animation from CADA and others. The numbers of frames and seconds are starting points gathered from them and from practice, to be tested with the control in hand.
