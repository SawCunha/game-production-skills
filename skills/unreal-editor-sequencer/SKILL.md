---
name: unreal-editor-sequencer
description: Builds cutscenes and gameplay sequences in Unreal Editor 5 with Sequencer, Level Sequence, cameras, tracks, events and the return of control to the player. Use when the user mentions Sequencer, Level Sequence, a cutscene, cinematic, Cine Camera, Camera Cut, event track or rendering a video of the game in Unreal. Not for the gameplay camera (partner ue-gameplay-cameras), writing the story (gd-narrative) or playing a sequence through C++ (partner ue-sequencer-cinematics).
---

# Sequences in Unreal with Sequencer

**Single goal:** arrange in time what happens in a scripted scene and return control to the player smoothly.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject`. 5.9 changed how playing and dragging the cursor behave.
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** the scene script in `docs/design/story/scenes/`, or the beat in `narrative.md` if there is no script, and the frames in `docs/design/story/storyboards/`, if there are any (`gd-storyboard`): framing, camera, line and seconds are decided there. If it can be shown through play, do not make a cutscene.

## Steps

1. **Sketch on paper:** shot, duration, what is seen, sound.
2. **Create:** cinematics icon on the main toolbar, **Add Level Sequence**, or Content Browser, *Cinematics > Level Sequence*. A double-click opens Sequencer.
3. **One sequence per shot**, assembled in a main one with the Shots track. A single-shot scene does not need it.
4. **Camera:** create a Cine Camera from Sequencer itself. The **Camera Cut Track** decides which camera shows.
5. **Choose how each actor enters:**
   - **Possessable**: already exists in the level and stays there afterwards.
   - **Spawnable**: the sequence creates and destroys it. Good for extras and props.
6. **Animate:** Transform, skeletal animation and property tracks. Few keys first, curves later.
7. **Sound** in an Audio Track. Cut on the beat of the sound.
8. **Notify the game** with an **Event Track**: open a door, release an enemy, return control.
9. **Decide the end of each track:** **Restore State** returns to what it was; **Keep State** keeps it.
10. **Start it:** *Auto Play* on the Level Sequence Actor, for the opening, or a call to *Play* on its player from a trigger or event.
11. **Skipping:** it must leave the world in the same state as watching.

## Taking and returning control

- On the Level Sequence Actor, set the options that disable input and hide character and interface during the scene.
- End near where the gameplay camera will pick up the character, and blend instead of cutting.
- Return control by event, not by a wait counted in another Blueprint.

## Render video

For a trailer, use **Movie Render Graph**. Screen capture loses frames; it renders each one with care.

## Check

- Watched in full and skipped at 3 moments: the final state is the same.
- The camera returns to the player. If not, the cut is on Keep State.
- Nothing stays locked: input, interface, music.
- Tested in Play with the real character, not only in the editor.
- In an online game, tested with two players.

## Pitfalls

- **Editing a Possessable changes the level's actor** if the state is not restored. Check before saving.
- **Skipping leaves an actor mid-pose.** Force restoration on stop, or apply the final state.
- **Camera cuts do not replicate by themselves** over the network. See the partner skill.
- **Too many keys.** If the curve looks like a saw, delete half.

## Code skills to combine

`ue-sequencer-cinematics`, `ue-gameplay-cameras`, `ue-animation-system`, `dialogue-systems`.
