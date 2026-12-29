---
name: gd-narrative
description: Ties a game's story to what the player does, with premise, structure, channels, environmental storytelling and choices with consequences. Use when the user mentions the game's story, lore, plot, quests, environmental storytelling, choices and endings, lines or a story that does not match the game. Not for creating the plot from scratch (gd-story), programming branching dialogue (partner dialogue-systems) or scripts for anime or film.
---

# Game narrative

**Single goal:** tell the story through what the player does and sees, without fighting the loop.

**Team:** research goes to `game-researcher` (Haiku), one per question, at the same time. The design decision stays in the conversation with the user. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before writing

Read `concept.md`, `loop.md` and `references/research.md`. Look for:

1. **How it works:** how does the genre usually tell stories, and how much do players tolerate without playing?
2. **How it is applied:** 1 example in which the mechanic tells the story. What does the player do there?
3. **What is expected:** what should they know, feel and decide at the end?

If the story uses a real era, place or people, research with sources before inventing.

## Steps

1. **Write the premise tied to the verb:** "As the player [loop verb], they discover that ___." If the verb can be swapped without changing the sentence, the story is loose.
2. **Look for the contradiction.** A story of compassion with a loop of killing hundreds denies itself. Change the story, the loop, or use the clash on purpose.
3. **Define three facts about the world that change gameplay.** The rest of the lore exists only if it appears in the game.
4. **Choose the structure:** linear, branches that rejoin, a spine with detours, open. Branches that never rejoin multiply content cost: do the math with `gd-scope`.
5. **Choose the channel for each piece of information**, from cheapest to most expensive for the player: environment, action, lines during play, optional object, cutscene.
6. **Build environmental vignettes:** who was here, what happened, which clue remained. The player joins the pieces.
7. **Give each character:** what they want, what they hide, how they speak and their function in gameplay.
8. **For choices:** show that there is a choice, keep the options defensible and return a consequence the player notices.

## Output: `docs/design/narrative.md`

```markdown
# Narrative
Premise: / Theme as a question: / Structure:
## World facts that change the game
## Characters
| Name | Wants | Hides | Way of speaking | Function in the game |
## Story beats
| Beat | Where in the game | What the player does | What they discover | Channel |
## Environmental vignettes
| Place | What happened | Visible clues | Expected reading |
## Choices
| Choice | Options | Immediate consequence | Late consequence |
```

## Lines

- Read aloud. Cut the first and last sentence and see if it still works.
- A line during action: up to about 10 words, never with essential information, because the player is busy.
- Characters do not explain what both already know.
- Write with translation in mind: avoid building sentences from pieces.

## Check

- The essentials are understood even when skipping every cutscene.
- Each beat says what the player *does*.
- No essential fact lives only in an optional item.
- Every branch has an estimated cost.

## Pitfalls

- **Lore before the game.** Twenty pages of world do not repair a weak loop.
- **False choice.** If both sides lead to the same scene, at least acknowledge the choice in the next line.

## Next

Scenes: `unity-editor-timeline` or `unreal-editor-sequencer`. Partners: `dialogue-systems`, `visual-novel`.
