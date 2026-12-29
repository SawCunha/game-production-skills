# Research: Landscape

Checked on 2026-12-28 in the UE 5.9 documentation.

## How it works
A Landscape is divided into square **components** of equal size, the unit of drawing, visibility and collision. Each component has 1 or 4 (2×2) sections. Fewer, larger components cost less CPU; more, smaller ones switch detail faster. Epic recommends at most 1024 components.

    vertices = components × quads per component + 1
    example: 8 × 126 + 1 = 1009

Recommended sizes:

| Vertices | Quads per section | Sections | Components |
|---|---|---|---|
| 8129 | 127 | 2×2 | 1024 (32×32) |
| 4033 | 63 | 2×2 | 1024 (32×32) |
| 2017 | 63 | 2×2 | 256 (16×16) |
| 1009 | 63 | 2×2 | 64 (8×8) |
| 505 | 63 | 2×2 | 16 (4×4) |
| 253 | 63 | 2×2 | 4 (2×2) |
| 127 | 63 | 2×2 | 1 |

**Height**: with Z scale 100, it goes from −256 m to 256 m. For another total height:

    Z scale = total height in cm ÷ 512
    example: 1000 m = 100,000 cm → 195.3125

**Import**: 16-bit grayscale PNG, r16 and r8. The .raw format needs a JSON of the same name stating width, height and bits. Prefer 16 bits: at 8 the relief shows steps.

**Edit Layers**: a non-destructive stack. Each layer has its own opacity for height and for painting. Negative opacity on height subtracts. The order can change by dragging.

## How it is applied
- Masses at the base, detail separate, road and plateaus on their own layers. This is the hierarchy the documentation suggests as an example.
- Changing the map late is cheap, because the road is not baked into the relief.

## What to expect
- Moving a road takes minutes.
- One person works on relief and another on painting without disturbing each other.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/landscape-edit-layers-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/landscape-technical-guide-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/mesh-terrain-in-unreal-engine
