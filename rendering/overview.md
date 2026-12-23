# Rendering overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · Direct3D 12 and Vulkan 1.3

## Backends

| Backend | Notes |
|---|---|
| Direct3D 12 | DXGI adapter selection, VRAM budget queries, GPU timestamps |
| Vulkan 1.3 | Dynamic rendering, synchronization2, `VK_EXT_memory_budget` when available. The system Vulkan loader is used at run time. |

`auto` picks a backend for you. Choose one per project (`render.backend`) or per run (`--backend dx12|vulkan`). Both backends render the same scenes, and the engine's tests compare their output on real hardware.

## A frame

Since 0.1.7 a frame is drawn in these steps:

1. **Shadows:** the sun's shadow cascades. Since 0.2.0 see-through meshes cast none.
2. **Scene:** opaque meshes, the sky, see-through meshes from back to front, debug lines, then sprites, in high dynamic range.
3. **Bloom:** a glow around the brightest light, when the scene and the quality step turn it on.
4. **Tone mapping** with the exposure (ACES, Reinhard or none), then **FXAA** anti-aliasing when the quality step turns it on, the editor's overlay and the interface of the [game](../gameplay/game-ui.md) or the editor.

Passes whose output nothing uses are left out, and transient resources share memory.

## Features

- **Meshes:** the built-in cube, sphere, plane and cylinder, OBJ files and glTF 2.0 models ([Materials, textures and models](materials-and-models.md)).
- **Surfaces:** metallic-roughness shading with base color, normal, metallic-roughness, occlusion and emissive maps; opaque, cut-out and see-through surfaces; double-sided and unlit surfaces. A [material file](materials-and-models.md#material-files) holds them, or the fields of `MeshRenderer` do.
- **Textures:** PNG and JPEG images, with mipmaps, block compression and 8× anisotropic filtering, loaded in the background ([Textures](materials-and-models.md#textures)).
- **Sprites:** layers, pivot, tint and pixel-art filtering. Sprite textures are not compressed.
- **Lights:** the sun with cascaded shadows, point lights and spot lights ([Lights](#lights)).
- **Environment:** ambient light, a sky, fog and bloom ([Environment](#environment)).
- **Overlays:** debug lines and the editor UI.
- **Tools:** screenshots (`screenshot` returns a PNG), per-pass GPU timings, draw-call and triangle counters.

## Lights

`Light` has a `kind`:

| Kind | Light |
|---|---|
| `Directional` | The sun, shining along the entity's -Z. The first directional light of a scene is used; the others are not. With `shadows` on, it casts shadows in up to 4 cascades. |
| `Point` | Light in every direction, up to `range`. |
| `Spot` (since 0.1.7) | A cone along the entity's -Z, up to `range`. `angle` is the full angle of the cone in degrees, `inner_angle` the part that is fully lit; the light fades between them. |

Point and spot lights fade with distance and reach zero at `range`. Up to 16 of them are drawn in a frame: those whose reach comes nearest to the camera. They cast no shadows. The editor shows the cone of a spot light in the Scene view.

## Environment

The first entity of a scene with an `Environment` component sets:

| Fields | Meaning |
|---|---|
| `ambient_sky`, `ambient_ground`, `ambient_intensity` | Ambient light, from the sky color above to the ground color below |
| `exposure` | Multiplies the light before tone mapping |
| `sky`, `sky_zenith`, `sky_horizon`, `sky_ground` | A gradient sky with the sun's disc, in place of the camera's clear color (since 0.1.7) |
| `fog`, `fog_color`, `fog_density`, `fog_start` | Fog that thickens with distance from `fog_start` (since 0.1.7) |
| `fog_height_falloff`, `fog_height` | Above 0, the fog thins out with height above `fog_height` (since 0.1.7) |
| `bloom`, `bloom_intensity`, `bloom_threshold` | A glow around light brighter than the threshold (since 0.1.7) |

New 3D projects have an Environment with the sky on.

## Quality

The quality step of the [resource profile](../resources/profiles.md) sets the renderer:

| Step | Shadows | Shadow map | Shadow distance | Cascades | Bloom | FXAA |
|---|---|---|---|---|---|---|
| 0 | off | 512 | 20 | 1 | off | off |
| 1 | on | 1024 | 30 | 2 | off | on |
| 2 | on | 2048 | 60 | 3 | on | on |
| 3 | on | 4096 | 90 | 4 | on | on |

Bloom is drawn only where the scene's Environment turns it on too. `resources_info` reports the settings in use.

## Cameras

- **Perspective (3D):** field of view, near/far, clear color.
- **Orthographic (2D):** `ortho_height` sets the visible height in world units.

The scene's active `Camera` is used in play mode and in games. The editor has its own camera ([Viewport navigation](../editor/viewport-navigation.md)).

## A lost graphics device

> **Available since:** 0.2.0

A graphics driver can take its device away while a game or the editor runs: the driver is updated, Windows resets it because the card did not answer, or the card is gone.

- **Games, the editor and the Hub go on** with a new device in the same window. The world, the scripts, physics, sounds and the interface stay as they are; textures, meshes and fonts are read again.
- **A driver that restarts** needs a moment, so a new device is tried for about 5 seconds. The device of Windows that draws on the processor is taken only when nothing else came back by then.
- **The program ends with a message** when no device comes back, or when it is lost 4 times within 10 seconds. A game calls `on_stop` before that, so it can still save. The editor writes unsaved scenes and scripts to `.zovex\recovered\`.

## Honest status reporting

`render_info` reports what the GPU supports and what the engine actually uses:

| Feature | Status |
|---|---|
| Hardware ray tracing | Support is detected and reported. No ray-traced passes exist yet. |
| NVIDIA DLSS, AMD FSR, Intel XeSS | **Unavailable.** The official SDKs are not integrated. |

## Limitations

- No ray-traced rendering, global illumination, image-based lighting or reflection probes.
- No TAA or MSAA; FXAA is the only anti-aliasing.
- Only the first directional light in a scene is used. Point and spot lights cast no shadows, and at most 16 of them are drawn at once.
- A cut-out surface (`mask`) casts the shadow of its whole mesh, without the holes.
- The morph targets, colors of vertices, cameras and lights of glTF files are not read ([Materials, textures and models](materials-and-models.md#limitations)).
