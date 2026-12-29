---
name: gd-story
description: Builds a game's story from scratch, with idea, theme, protagonist, conflict, twist, ending, scenes per level and short lines, at the size of a small 2D game. Use when the user mentions creating a story, plot, character, villain, game script, dialogue, ending, or having the mechanic but not the story. Not for tying a finished story to mechanics, choices and environment (gd-narrative) or designing the level (gd-levels-2d).
---

# Building the story

**Single goal:** a story with a beginning, a turn and an end, split into scenes that fit the game.

**Team:** research goes to `game-researcher` (Haiku), one per question, at the same time. The design decision stays in the conversation with the user. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

1. **How it works:** `concept.md` and `loop.md`. What the player does every minute is the story's language.
2. **How it is applied:** 2 small 2D games with a memorable story. How much text do they have? Count the lines in one hour.
3. **What is expected:** the game's length, and how much time there is to write, draw and translate.

A real era, place or people: research with sources before inventing.

## How much fits

| Length | Story | Speaking characters | Text |
|---|---|---|---|
| 10 to 20 min | One situation and one twist | 1 to 2 | up to 300 words |
| 1 to 2 h | 3 acts | 3 to 5 | 1,500 to 3,000 |
| 4 to 6 h | 3 acts with smaller stories | 5 to 8 | 6,000 to 12,000 |

These are starting points. Each line will be drawn, tested and translated: write half of what fits.

## Steps

1. **One sentence:** *[Who], who [lack or flaw], needs [concrete goal] before [loss], but [obstacle].* Write five and choose.
2. **Want and need.** The protagonist **wants** something outside and **needs** to change something inside. The story is the distance between the two.
3. **Theme as a question**, without a ready answer: "is it right to lie to protect someone?". Each character answers differently.
4. **The opponent has a point.** From their view, they are the hero. If they cannot be defended in one sentence, there is work left.
5. **The ending first.** Decide the last image and work back. It answers the theme's question.
6. **The seven turns:**

   | # | Turn | Question |
   |---|---|---|
   | 1 | Normal world | What is missing, without anyone saying it? |
   | 2 | Break | What makes staying put impossible? |
   | 3 | Entry | What is done for the first time, with no way back? |
   | 4 | Middle | Which truth changes the goal? |
   | 5 | Rock bottom | What is lost because of the character's own flaw? |
   | 6 | Choice | What is done now that would not have been done at the start? |
   | 7 | Final image | What changed compared with the first? |

7. **A turn becomes a level.** Each happens **while playing**. Fill in the output table: what is done, seen and understood. A scene that is only read is a candidate for cutting.
8. **Lines last**, once the levels exist as gray blocks.

**Humor:** the same structure, with a character who takes an absurd thing seriously and a situation that gets worse in the most logical way possible. The good joke comes from the game's rule, not from the text.

## Telling without stopping the game, in 2D

- **The background tells:** the distant city lit in level 1 and dark in level 5.
- **The same place, changed.** Returning to the start under another light says more than a dialogue, and costs little art.
- **Pose and silhouette:** the character hunched after the loss, in the idle animation.
- **A missing mechanic:** taking away a jump, or a friend who helped.
- **Short balloons** while walking, without locking the controls.

## Lines

- Up to 12 words per balloon and 3 balloons per conversation. Beyond that, it is a scene.
- Each one speaks differently. Cover the names: can you still tell who it is?
- Nobody explains what both know. Nobody states their feelings outright.
- Read aloud. Cut the first sentence.
- Always a button to advance and to skip.

Write the lines in the game's language, not the language of this skill.

## Output: `docs/design/story.md`

```markdown
# Story
Sentence: / Theme question: / First image: / Last image:
## Characters
| Name | Wants | Needs | Flaw | How they speak | Function in the game | Answer to the theme |
## Turns by level
| Turn | Level | What is done | What is seen | What is understood | Text (words) |
## Scenes
### 3. [name], level 2
Enters knowing: / Changes: / Leaves knowing: / Lines:
```

## Check

- The story can be told in 30 seconds, and the listener asks "and then?".
- Something changes in every scene. If nothing changes, cut it.
- Someone who skips all text still understands the goal.
- The ending comes from the protagonist's choice, not luck.
- A person who played tells it back. What they got wrong is what is confusing.

## Pitfalls

- **Starting with the map and the family tree.** Start with a person who has a problem.
- **A twist nobody could foresee.** Plant two clues first.
- **Saving the best for the sequel.** Put it in this game.

## Next

`gd-narrative` (choices and environment), `gd-levels-2d`. Partners: `dialogue-systems`, `visual-novel`.

Sources in `references/research.md`.
