# Profiler and benchmarks

> **Available since:** 0.1.0 · **Platforms:** Windows x64

## Profiler

| Data | Source |
|---|---|
| CPU scopes | Nested engine scopes with call counts. Since 0.1.2, native code adds `native`, `native.fixed` and one `native:<Behaviour>` entry per behaviour. Since 0.1.8 there are `audio`, `ui` (the buttons of the [game UI](../gameplay/game-ui.md)) and `ui.draw` (the making of its picture). Since 0.1.9 there are `particles` (moving them) and `render.scene` (what is collected from the world for a picture) |
| GPU time per pass | Timestamp queries on Direct3D 12 and Vulkan |
| Counters | Entities, draw calls, triangles and more |
| History | 600 frames, with average, minimum, maximum, p95, p99 and FPS |

View it in the editor's **Profiler** tab under **Live**, or read it with the `profiler_get` command.

## Memory

Since 0.2.0 the memory of a program is counted by what it is for: the world, scripts, physics, animation, drawing, textures, sound, the interface, the editor and other. The memory of the graphics card is counted by textures, meshes, render targets, the data of each frame and other. The Profiler tab, `profiler_get` and recordings show both.

An allocation counts for the step that made it. `process_bytes` is what Windows counts for the whole program. It also has the graphics driver, and what native modules and plugins allocate, which the engine cannot see.

## Recordings

> **Available since:** 0.2.0

A recording keeps when each part of a frame ran, on every thread and on the graphics card. It answers what made one frame slow, and what changed between two versions of a game.

### Making one

- **Editor:** **Record** and **Stop** in the Profiler tab. The list beside it chooses what is kept: every frame, or only those over 17, 33 or 50 ms.
- **Command:** `profile_record` with `name`, `frames` (1 to 3,600, 300 when left out) and `over_ms`. It ends by itself, or with `{"stop": true}`.
- **CLI:** `zovex run --profile NAME` in a window and `zovex bench --profile NAME` offscreen, with `--profile-over MS` for slow frames only.
- **A built game** (Debug, Development and Test): `<game>.exe --profile FILE`, with `--profile-over MS`. The file is written when the game ends.

With a limit, shorter frames are only counted. So a long session can be recorded to catch the few frames that jerk.

The files lie in `.zovex\profiles\<name>.zxprofile` of the project. A file of a built game can be copied there.

### Looking at one

Choose the recording from the list in the Profiler tab:

- **Above:** a bar for each frame. Bars over 33 ms are red; a click goes to the frame.
- **The timeline:** a row for each thread and for the graphics card, with parts inside parts below each other. The wheel zooms, dragging moves, and a click names a part and marks it wherever else it ran. Files and uploads stand out in color, waiting is pale.
- **Beside it:** the ten longest frames, each with what took longer than usual, and every part of the chosen frame with its own time and the time it takes in an average frame.
- **Compared with** another recording, the tab shows what an average frame needs in each and the difference, what changed most first, and the memory of both.

`profile_list`, `profile_show` and `profile_compare` give the same as JSON, also over MCP. `profile_delete` removes a recording. It is a dangerous command, because it cannot be undone.

```powershell
zovex run --project C:\Games\MyGame --profile before --profile-over 33
zovex call profile_show '{"name": "before", "over_ms": 33}' --project C:\Games\MyGame
zovex call profile_compare '{"a": "before", "b": "after"}' --project C:\Games\MyGame
```

### Names in a recording

| Name | What it is |
|---|---|
| `load <file>` | A file of the project was read and unpacked |
| `upload <what>`, `make <what>` | Data went to the graphics card; a buffer or texture was made |
| `pipeline <name>` | A pipeline was compiled, which happens once for each kind of surface |
| `gpu.wait` | The processor waits for the graphics card. With VSync that is the wait for the screen, and most of a short frame |
| `present` | The picture is shown |
| `jobs.wait` | The main thread waits for the last jobs of a step; the jobs are on the lines of the `worker` threads |
| `write save <slot>`, `read save <slot>` | A [saved game](../gameplay/saved-games.md) |
| `letters`, `walls of a tile map` | New letters of a font; the collision shapes of a tile map |
| `<script>`, `native:<Behaviour>` | The time of a script or a Rust behaviour, added up over all entities. It is only in the lists, not in the timeline |

What no part stands for is listed as "(not named)".

### Limits

- A recording ends at 2,000,000 parts, so a forgotten one does not fill the memory.
- While one is made, a frame takes longer. Compare its times only with those of another recording.
- A Rust behaviour is one part, and all plugins together are one; there are no parts inside them.
- Where a Vulkan driver cannot compare its clock with that of the processor, its passes are in the lists but not in the timeline.

## Graphics debuggers

Since 0.2.0 each pass of a frame is a section with its name, and buffers, textures and pipelines have names, on Direct3D 12 and Vulkan, for programs such as PIX and RenderDoc.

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
- since 0.1.2: the median time per profiler scope (`scopes`, for example `scripts` or `native`) and the number of script and native errors during the run;
- since 0.2.0: how long the project took to open (`open_ms`) and the first frame (`first_frame_ms`).

The scope `render` contains the wait for the GPU, when the GPU takes longer than the CPU. `zovex bench` opens no sound device, so the mixing of the sounds is in the scope `audio`; in a running game the thread of the device does that work.

Values the system cannot provide are reported as `"unavailable"`.

{% hint style="info" %}
`zovex bench` measures engine overhead on the scene you give it. The template scenes are tiny, so their numbers do not predict the cost of a real game.
{% endhint %}
