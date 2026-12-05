# Rendering overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · Direct3D 12 and Vulkan 1.3

## Backends

| Backend | Notes |
|---|---|
| Direct3D 12 | DXGI adapter selection, VRAM budget queries, GPU timestamps |
| Vulkan 1.3 | Dynamic rendering, synchronization2, `VK_EXT_memory_budget` when available. The system Vulkan loader is used at run time. |

`auto` picks a backend for you. Choose one per project (`render.backend`) or per run (`--backend dx12|vulkan`). Both backends render the same scenes, and the engine's tests compare their output on real hardware.

## Features

- **Render graph:** passes are ordered automatically, unused passes are culled, and transient resources are aliased.
- **Meshes:** the built-in cube, sphere, plane and cylinder, and OBJ files. Metallic/roughness parameters, emissive color, unlit mode and PNG textures.
- **Sprites:** layers, pivot, tint and pixel-art filtering.
- **Lights:** directional and point lights, a directional shadow map, and hemispheric ambient light from the scene's `Environment`.
- **Post-processing:** tonemapping with exposure.
- **Overlays:** debug lines and the editor UI.
- **Tools:** screenshots (`screenshot` returns a PNG), per-pass GPU timings, draw-call and triangle counters.

## Cameras

- **Perspective (3D):** field of view, near/far, clear color.
- **Orthographic (2D):** `ortho_height` sets the visible height in world units.

The scene's active `Camera` is used in play mode and in games. The editor has its own camera ([Viewport navigation](../editor/viewport-navigation.md)).

## Honest status reporting

`render_info` reports what the GPU supports and what the engine actually uses:

| Feature | Status |
|---|---|
| Hardware ray tracing | Support is detected and reported. No ray-traced passes exist yet. |
| NVIDIA DLSS, AMD FSR, Intel XeSS | **Unavailable.** The official SDKs are not integrated. |

## Limitations

- No ray-traced rendering, global illumination, skinned meshes or particles.
- Only the first directional light in a scene is used; point lights do not cast shadows.
- Only PNG textures and OBJ meshes can be imported.
