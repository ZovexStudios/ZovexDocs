# Materials, textures and models

> **Available since:** 0.1.7 · **Platforms:** Windows x64

Meshes can take their look from **material files**, images can be PNG or JPEG, and models can come from other tools as **glTF 2.0** files. All of this works in the editor, through commands, from ZovexScript and Rust (as component fields) and in game builds.

## MeshRenderer

`MeshRenderer` draws a mesh:

| Field | Meaning |
|---|---|
| `mesh` | `builtin:cube`, `builtin:sphere`, `builtin:plane` or `builtin:cylinder`, an OBJ file, or a glTF model ([below](#gltf-models)) |
| `material` | A material file (`.zxmat`). When it is set, the material gives the surface, and `color` tints it |
| `texture`, `color`, `metallic`, `roughness`, `emissive`, `unlit` | The surface of a mesh without a material |
| `visible` | Hides the mesh |

Gameplay code changes the material like any other field:

```zescript
fn on_start() {
    self.MeshRenderer.material = "materials/red.zxmat";
}
```

In Rust: `ctx.set(entity, "MeshRenderer", "material", "materials/red.zxmat")?`. A material that only Rust code names has to be listed in `build.include` to be packed ([What is packed](../building/assets-and-cache.md#what-is-packed)).

## Material files

A material file is JSON with the extension `.zxmat`. Make one with **New material** in the editor's Assets panel or with the command `material_create`, change it in the Assets panel or with `material_set`, and read it with `material_get`.

```json
{
  "format": "zovex.material",
  "version": 1,
  "base_color": [1.0, 0.5, 0.2, 1.0],
  "base_texture": "textures/crate.png",
  "metallic": 0.0,
  "roughness": 0.6,
  "normal_texture": "textures/crate_n.png",
  "alpha_mode": "opaque"
}
```

| Field | Value | Meaning |
|---|---|---|
| `base_color` | sRGB `[r, g, b, a]` | Multiplied with the base texture |
| `base_texture` | image path | The base color map |
| `metallic`, `roughness` | 0 to 1 | Multiplied with the metallic-roughness map |
| `metallic_roughness_texture` | image path | Green is roughness, blue is metallic (as in glTF) |
| `normal_texture` | image path | Tangent-space normal map |
| `normal_scale` | -10 to 10 | Strength of the normal map |
| `occlusion_texture` | image path | Red darkens the ambient light |
| `occlusion_strength` | 0 to 1 | Strength of the occlusion map |
| `emissive` | sRGB `[r, g, b]` | Light the surface gives off |
| `emissive_strength` | 0 to 1000 | Multiplies `emissive` |
| `emissive_texture` | image path | Multiplied with `emissive` |
| `alpha_mode` | `opaque`, `mask`, `blend` | `mask` cuts out what is below `alpha_cutoff`; `blend` is see-through |
| `alpha_cutoff` | 0 to 1 | |
| `double_sided` | `true` or `false` | Draws the back faces too |
| `unlit` | `true` or `false` | Color and texture without light |

Fields that are left out keep their defaults: white, metallic 0, roughness 0.6, no emission, scales and strengths 1, cutoff 0.5. Unknown fields are reported as warnings and dropped when the file is written again. A file of a newer version is refused, never misread. Texture fields must name a PNG or JPEG file of the project.

## Textures

How an image is used decides how it is stored for the GPU:

| Use | Images | Stored as |
|---|---|---|
| Color | `MeshRenderer.texture`, base color and emissive maps | BC7, sRGB |
| Data | metallic-roughness and occlusion maps | BC7, linear |
| Normal | normal maps | BC5 |
| Exact | sprites, sprite sheets, particles and pictures of the game UI | uncompressed RGBA8, sRGB |

- Every texture has mipmaps. Block compression needs a width and a height that are multiples of 4; other images stay uncompressed. A compressed texture is close to its image, but not identical to it.
- PNG and JPEG (baseline and progressive) images are read, up to 16384 × 16384 pixels.
- Textures load in the background: a mesh is drawn without its texture until the texture is ready. Screenshots wait for the textures they show.
- The editor and the CLI keep the converted textures in `.zovex\textures\` in the project, so an image is converted once. A changed image is converted again. The folder can be deleted; it is made again when needed.
- Game builds convert every texture once for each use and pack the result in place of the image ([Cooking](../building/assets-and-cache.md#cooking)).

## glTF models

`.gltf` and `.glb` files (glTF 2.0) are read by the engine's own reader.

- `mesh` names one part of a model, as `models/robot.glb#2.0` (primitive 0 of mesh 2), or the whole model, as `models/robot.glb`: every mesh of its default scene, placed by its nodes and merged into one mesh.
- **Read:** positions, normals, texture coordinates, tangents (made when missing), the node tree, skeletons and animations (since 0.1.9, [Animation](../gameplay/animation.md)), materials (with `KHR_materials_emissive_strength` and `KHR_materials_unlit`) and images (PNG or JPEG, in files or embedded).
- **Buffers** come from the `.glb` file, from `data:` URIs or from files next to the model in the project. Web addresses are refused.
- **Refused with a message:** files that need an extension (Draco compression, for example), sparse accessors, primitives other than triangles, and data that runs past its buffers.
- **Not read, with a warning at the import** (since 0.2.0 for all of them): a second set of texture coordinates, `KHR_texture_transform` and every other extension, morph targets (shape keys), colors of vertices, cameras, lights, and more than four joints for a vertex.
- **Leaves and fences from Blender:** a material whose alpha comes straight from an image is exported as see-through. See-through meshes are sorted as a whole and cast no shadow, so leaves that cross each other look wrong. With a *Math* node set to *Round* or *Greater Than* between the image and the alpha, the exporter writes a cut-out surface.
- **Mirrored nodes** (a negative scale, as *Mirror* leaves it in Blender) are drawn and lit as the mirror image (since 0.2.0).

### Importing a model

`model_import` turns a model into files of the project:

- a material file for each of its materials, and its embedded images as image files, in a folder named after the model;
- a prefab next to the model with its node tree: every node with a mesh gets a `MeshRenderer` with its part of the model and its material. A model with a skeleton or animations also gets an `Animator` with its first clip (since 0.1.9).

```powershell
zovex call model_import '{"path": "models/robot.glb"}' --project C:\Games\MyGame
```

In the editor, drag the model into the Scene view: the first time, it is imported, and an instance of its prefab is placed where the mouse points. **Import again** in the model's details writes its files again.

## In game builds

A build packs the material files that scenes, prefabs and scripts name, with their textures, and the models with their buffer files. Textures are converted for their use and packed in place of their images ([Assets and the build cache](../building/assets-and-cache.md#cooking)).

## Limitations

- glTF: no morph targets, colors of vertices, cameras or lights; one set of texture coordinates; `KHR_texture_transform` is not applied; no Draco, meshopt or KTX2 compression.
- FBX files are not read.
- Images whose width or height is not a multiple of 4 are not compressed.
- In the editor, moving a file and changing a material file are not undo steps.
- Point and spot lights cast no shadows ([Rendering overview](overview.md#limitations)).
