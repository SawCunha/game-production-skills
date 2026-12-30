---
name: unreal-editor-lighting
description: Lights levels in Unreal Editor 5 with Environment Light Mixer, Lumen, MegaLights, fog and exposure, to set mood, guide the player and fit performance. Use when the user mentions lighting, light, Lumen, MegaLights, Sky Light, Sky Atmosphere, fog, exposure, a dark or blown-out scene, mood or time of day in Unreal. Not for materials and post-processing in C++ (partner ue-materials-rendering) or particle effects (partner unreal-niagara).
---

# Lighting in Unreal

**Single goal:** make light say where to go, what matters and what mood this is, within the platform's budget.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject`, target platform and frame rate target.
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** read `docs/design/art.md` if it exists (camera, colors by role, light, tone mapping: `art-direction-3d`), and follow it. Then 3 references of the mood and the plan with the critical path.

## Choose the strategy first

| Target | Starting strategy |
|---|---|
| Current PC and console | Lumen |
| 60 frames with less slack, or handheld | Lumen Lite (5.8 or newer, beta: check its state) |
| Many small shadow-casting lights | MegaLights (production-ready since 5.8) |
| Weak machine or mobile | Baked light or a simple solution; test early |

## Steps

1. **Lock exposure first.** Automatic exposure changes brightness while you work and misleads. In an unbounded Post Process Volume, set minimum and maximum equal, or use manual exposure.
2. **Open** *Window > Env. Light Mixer* and create what is missing: Atmosphere Light, Sky Light, Sky Atmosphere, Volumetric Cloud, Height Fog. The panel shows everything together, with Minimal, Normal and Normal+Advanced detail levels.
3. **Sun:** sideways to the path, to give volume. Overhead sun flattens.
4. **Sky Light** fills the shadow. If shadows are black, adjust it before adding extra lights.
5. **Fog** with Exponential Height Fog to separate planes. Volumetric only where it counts.
6. **Guide:** the goal is the lightest or differently colored point. One idea per screen.
7. **Local lights with a visible reason**, with an attenuation radius only as large as needed.
8. **Post-processing last:** contrast and color, with a light hand.
9. **Check in the game**, with the real character and camera.

## If the light is baked

1. Project Settings, *Rendering*: *Dynamic Global Illumination Method* and *Reflection Method* without Lumen, and *Allow Static Lighting* on. It recompiles shaders: decide at the beginning.
2. Lights as **Static** (all baked) or **Stationary** (bounce baked, own shadow in real time). What never moves, *Mobility* Static.
3. Each piece needs a lightmap UV without overlap, and a resolution that fits its size.
4. Place a **Lightmass Importance Volume** around the playable area, and reflection captures.
5. *Build > Build Lighting Only*, in low quality until the layout freezes. Changed the geometry, build again.
6. Things that move take the baked light from the volume: test one walking from light to shadow.

## Check

- **Squint test:** blur the screenshot. Is the lightest point the goal?
- **Gray test:** without color, do enemy and background still separate?
- Leaving a dark place for a light one does not blind for longer than decided.
- `stat unit` and `stat gpu` at the worst point, on a build similar to the final one.
- No light leaking through thin walls. If it leaks, thicken the wall.

## Pitfalls

- **Adjusting lights with automatic exposure on.** You correct the light, the camera corrects back, and nothing converges.
- **Lumen depends on simple, closed geometry.** A whole room in a single mesh lights worse than separate walls.
- **Unrealistic values mixed with realistic ones.** Choose one intensity reference and follow it across the project.
- **The editor is not the game.** Viewport quality may differ from the final.

## Code skills to combine

`color-game` (light and shadow colors that match the palette, if installed), `graphics-raytracing`, `ue-materials-rendering`, `game-visuals`, `ue-testing-debugging`, `performance-optimization`.
