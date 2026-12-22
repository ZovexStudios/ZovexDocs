# Profiler and benchmarks

> **Available since:** 0.1.0 · **Platforms:** Windows x64

## Profiler

| Data | Source |
|---|---|
| CPU scopes | Nested engine scopes with call counts. Since 0.1.2, native code adds `native`, `native.fixed` and one `native:<Behaviour>` entry per behaviour. Since 0.1.8 there are `audio`, `ui` (the buttons of the [game UI](../gameplay/game-ui.md)) and `ui.draw` (the making of its picture). Since 0.1.9 there are `particles` (moving them) and `render.scene` (what is collected from the world for a picture) |
| GPU time per pass | Timestamp queries on Direct3D 12 and Vulkan |
| Counters | Entities, draw calls, triangles and more |
| History | 600 frames, with average, minimum, maximum, p95, p99 and FPS |

View it in the editor's **Profiler** tab, or read it with the `profiler_get` command.

## Benchmark

```powershell
zovex bench --project C:\Games\MyGame --frames 600 --backend vulkan --width 1280 --height 720
```

`zovex bench` plays the scene offscreen (no window, no VSync) at a fixed time step and reports:

- CPU frame time: average, p95, p99;
- GPU time;
- draw calls and triangles;
- VRAM usage and budget, GPU allocations;
- tracked heap memory;
- the resource profile and build profile;
- since 0.1.2: the median time per profiler scope (`scopes`, for example `scripts` or `native`) and the number of script and native errors during the run.

The scope `render` contains the wait for the GPU, when the GPU takes longer than the CPU. `zovex bench` opens no sound device, so the mixing of the sounds is in the scope `audio`; in a running game the thread of the device does that work.

Values the system cannot provide are reported as `"unavailable"`.

{% hint style="info" %}
`zovex bench` measures engine overhead on the scene you give it. The template scenes are tiny, so their numbers do not predict the cost of a real game.
{% endhint %}
