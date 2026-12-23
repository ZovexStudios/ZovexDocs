# Gameplay overview

> **Available since:** 0.1.5 · **Platforms:** Windows x64

Games of several scenes, prefabs, messages between entities, input actions, gamepads, saved games, sound, an interface, animation, tile maps and particles. All of it works from [ZovexScript](../zovexscript/overview.md) and from [Rust](../programming/rust.md), in the editor, through [commands](../core/commands.md) and in [game builds](../building/game-builds.md).

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| [Go on in another scene, end the game](scenes.md) | `scene.load`, `scene.current`, `game.quit` | `load_scene`, `current_scene`, `quit` |
| [Place a prefab](prefabs.md) | `scene.spawn_prefab` | `spawn_prefab` |
| [Send a message](messages.md) | `entity.send`, `scene.send_all` | `send`, `send_all` |
| [Get a message](messages.md) | `on_message` | `Behaviour::on_message` |
| [Input actions](input.md) | `input.action`, `input.action_down`, `input.action_pressed`, `input.action_released` | `action`, `action_down`, `action_pressed`, `action_released` |
| [Gamepads](input.md#gamepads) | `input.pad_connected`, `input.pad_down`, `input.pad_pressed`, `input.pad_axis`, `input.pad_rumble` | the same names without `input.` |
| [Saved games](saved-games.md) | `save.set_int`, `save.get_int`, `save.write`, `save.read`, … | `save_set`, `save_get`, `save_write`, `save_read`, … |
| [Sound](audio.md) (since 0.1.8) | `audio.play`, `audio.play_sound`, `audio.play_sound_at`, `audio.set_bus_volume`, … | `play_audio`, `play_sound`, `play_sound_at`, `set_bus_volume`, … |
| [The interface of the game](game-ui.md) (since 0.1.8) | `on_message` for its buttons; `ui.focus`, `ui.focused`, `ui.hovered` | `on_message`; `focus_button`, `focused_button`, `hovered_button` |
| [Animation](animation.md) (since 0.1.9) | `anim.play`, `anim.set`, `anim.trigger`, `anim.state`, … | `play_animation`, `set_animation_float`, `trigger_animation`, `animation`, … |
| [Tile maps](2d.md#tile-maps) (since 0.1.9) | `tilemap.get`, `tilemap.set`, `tilemap.cell_x`, `tilemap.cell_y`, `tilemap.center` | `tile`, `set_tile`, `tile_at`, `tile_center` |
| [Particles](2d.md#particles) (since 0.1.9) | `particles.emit`, `particles.clear`, `particles.count` | `emit_particles`, `clear_particles`, `particle_count` |
| [Pause and speed](time.md) (since 0.2.0) | `time.pause`, `time.paused`, `time.set_speed`, `time.speed` | `pause`, `is_paused`, `set_speed`, `speed` |
| [The mouse of a camera](input.md#the-mouse-of-a-camera) (since 0.2.0) | `input.capture_mouse`, `input.mouse_dx`, `input.mouse_dy` | `capture_mouse`, `mouse_delta` |
| [Random numbers](#random-numbers) | `random.float`, `random.range` | `random`, `random_range` (since 0.2.0) |
| Components of any entity | `target.Light.range`, `entity.has`, `entity.add`, `entity.remove` | `get`, `set`, `has_component`, `add_component`, `remove_component` |
| Hierarchy | `entity.parent`, `entity.child` | `parent`, `set_parent`, `child` |

The [Engine API](../zovexscript/engine-api.md) lists every ZovexScript function with its arguments.

## The order of a frame

While a game runs, each frame goes through these steps:

1. A scene that gameplay code asked for in the last frame replaces the running one.
2. The input actions are read from the keyboard, the mouse and the gamepads, and the buttons of the interface react to them.
3. The [animators](animation.md) set their poses. Then ZovexScript `on_update`, then Rust `on_update`.
4. The messages sent until now: ZovexScript `on_message`, then Rust `on_message`.
5. For each fixed step: ZovexScript `on_fixed_update`, Rust `on_fixed_update`, then physics and the [collision events](../physics/overview.md#collision-events) of that step, ZovexScript first.
6. The game ends here when gameplay code asked for it.

Both languages work on the same entities, so a value that one of them writes is what the other reads in its next callback.

While the game is [paused](time.md), `on_update` runs only for the scripts and behaviours with `when_paused`, and the fixed steps do not run at all.

## Random numbers

`random.float()` gives a number from 0 up to 1, `random.range(from, to)` one between two others. In Rust they are `ctx.random()` and `ctx.random_range(from, to)`. Scripts and Rust code draw from the same row of numbers.

Since 0.2.0 a game gets other ones every time somebody starts it. `zovex test`, `zovex bench` and `play_step` give it the same ones in every run, so that a test which passed once passes again.

## Limitations

- Prefabs do not contain other prefabs.
- A message carries a name and one number.
- A scene loads in one go, so a large one can cause a short pause.
- Saved games are neither encrypted nor signed.

The pages of this section name the limits of each feature.
