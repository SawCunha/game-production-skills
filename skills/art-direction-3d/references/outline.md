# Outline and flat shading in the engine

Three ways to draw the line. Choose by what must have it, then test in motion.

| Way | How it works | Good for | Watch out |
|---|---|---|---|
| Inverted hull | A second copy of the mesh, pushed out along the normals, shows only its back faces | Few chosen pieces, thickness per piece | Hard edges open gaps: use smooth normals saved for the line. Doubles the drawing of the piece |
| Edges on the screen | A full screen pass compares depth, normals or color between neighboring pixels | The whole scene at once, with inner lines | Far away and at low angles it gets noisy. Does not know which piece is which, unless you give it a mask |
| Mask by object | Pieces write an id, and the pass draws where the id changes | Highlight, selection, only allies or enemies | Two pieces with the same id have no line between them |

## Unity, URP

- **Edges on the screen:** Full Screen Pass Renderer Feature, with the depth and normals requirements on, and a material made in Shader Graph of the Fullscreen type.
- **Inverted hull:** Render Objects Renderer Feature, with a layer or a rendering layer and the line material, or a second pass in the shader.
- Look in the renderer asset before creating anything: someone may have added one already.

## Unreal

- **Edges on the screen:** post process material, reading scene depth and world normal.
- **Mask by object:** Custom Depth-Stencil Pass on "Enabled with Stencil" in the project settings, and Render CustomDepth Pass on the mesh, with a value per role.
- **Inverted hull:** overlay material on the mesh, two-sided or masked by back face, with World Position Offset along the normal.

Names change between versions: confirm in the documentation of the project's version (`game-researcher`).

## Shadow in tones

- 2 or 3 tones, with a hard border, from a ramp texture. A soft gradient of 5 tones already looks like common shading.
- The shadow has a hue. Warm light, cold shadow, or the opposite.
- Give the important pieces a minimum of light of their own, so that they do not vanish in the shadow.
- Many lights break the tones: choose one main light, and let the others only add color.

## Choose the thickness

- **In pixels:** the same at every zoom. From far away, small pieces turn into a blot.
- **In meters:** shrinks with distance, and disappears on the smallest zoom.
- With zoom in the game, test both ends. A limit between a minimum and a maximum in pixels solves most cases.
