# Research: lighting in Unreal

Checked on 2026-12-28 in the UE 5.9 documentation and the 5.8 notes.

## How it works
The **Environment Light Mixer** gathers the environment's light components in one window:

| Component | Role |
|---|---|
| Atmosphere Light | Directional acting as the sun, with Atmosphere Sun Light on |
| Sky Light | Light from the sky, fills shadows |
| Sky Atmosphere | Sky color according to the sun's angle |
| Volumetric Cloud | Clouds |
| Exponential Height Fog | Fog |

Only those that do not yet exist in the level appear for creation.

- **Lumen**: real-time indirect light and reflections.
- **Lumen Lite** (beta in 5.8): medium quality, about twice as fast as high, targeting 60 frames on PlayStation 5. It is the default on current handhelds.
- **MegaLights**: many shadow-casting lights through sampling. Production-ready in 5.8, with less noise. Enabled in the project or through a Post Process Volume.
- **Nanite** became faster in 5.9 in dense scenes.

## How it is applied
| Mood | Sun | Fog | Contrast |
|---|---|---|---|
| Calm morning | Low, warm | Light | Medium |
| Tension | Hidden, cool side light | Dense in the distance | High |
| Post-apocalyptic | Low, dusty | Dense and warm | Medium, low saturation |
| Playable night | Cool moon, warm lights on the path | Light | High, with a lit path |

## What to expect
- A screenshot without interface already shows where to go.
- Frames per second hold at the worst point, not on average.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes
- https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available
- Exposure, light leaks and `stat` commands come from general UE 5 knowledge: confirm in the project's version.
