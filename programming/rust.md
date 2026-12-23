# Rust native code

> **Available since:** 0.1.2 · **Platforms:** Windows x64 · game module ABI 1.6 · Rust SDK 0.2.0

Rust and mixed projects contain a Rust crate in `native\`. It is built into a DLL (a *native module*) that the engine loads, after you trust it. Its gameplay code is written as **behaviours**: Rust types attached to entities with a `NativeBehaviour` component.

{% hint style="danger" %}
**Native code is not sandboxed.** It runs inside the engine process with your user rights and can read and write your files, use the network and start programs. Build and trust only code you wrote or reviewed. See [Native code trust](native-trust.md).
{% endhint %}

## Requirements

- A Rust toolchain (`stable-x86_64-pc-windows-msvc`, Rust 1.88 or newer; tested with 1.99.1) on `PATH`, or the `CARGO` environment variable pointing to `cargo.exe`.
- Nothing else: the project contains its own copy of the SDK, so it builds without the engine source.

## Getting started

1. Create a Rust or mixed project in the editor's start screen, or:

   ```powershell
   zovex new C:\Games\MyRustGame --template 3d --language rust
   ```

2. Review the code in `native\src\lib.rs`.
3. Trust builds of this project: in the editor, **Project → Native → Trust builds of this project**, or:

   ```powershell
   zovex native trust --builds --project C:\Games\MyRustGame
   ```

4. Build: **Project → Native → Build native code**, or `zovex native build --project C:\Games\MyRustGame`. The editor builds in the background and loads the module when the build succeeds.
5. Press Play. In the 3D template, `Rotator` spins the cube and `Kicker` kicks the ball when you press Space.

To add Rust to an existing ZovexScript project, use **Project → Native → Add Rust code to this project**, or:

```powershell
zovex native add --project C:\Games\MyGame
```

It creates `native\` with the engine's SDK copy and makes the project mixed. Existing scripts and modules stay as they are.

## The `native` folder

```
native\Cargo.toml         the crate: a cdylib named <project>_native
native\src\lib.rs         your behaviours
native\sdk\zovex_sdk\     the Rust SDK (a copy made when the project was created)
native\sdk\zovex_sys\     the ABI definitions the SDK uses
native\.cargo\config.toml static C runtime (projects created since 0.1.3)
native\target\            build output (ignored by Git)
```

The SDK copy belongs to the project. **Project → Native** shows the engine's SDK version next to the project's.

## Versions

| Version | In 0.2.0 | Meaning |
|---|---|---|
| Engine | 0.2.0 | The Zovex Engine release |
| Rust SDK | 0.2.0 | The engine release the SDK came with |
| Game module ABI | 1.6 | The binary interface between the engine and a native module. It changes only when that interface changes, not with every engine release. |

- **Loading:** whether a built module loads depends only on the ABI version. The major versions must match, and the module's minor version must not be newer than the engine's. Engine 0.2.0 (ABI 1.6) loads modules built for ABI 1.0 to 1.6. Older engines refuse newer modules: 0.1.9 loads up to ABI 1.5, 0.1.8 up to 1.4, 0.1.6 and 0.1.7 load up to ABI 1.3, 0.1.5 up to 1.2, 0.1.3 and 0.1.4 up to 1.1.
- **Projects:** a project keeps the SDK copy it was created with, until you [take it over](../getting-started/upgrading.md) to a newer engine or replace the copy alone with `zovex native update-sdk` (since 0.2.0). Build the code again afterwards. What 0.1.5 added needs its SDK or a newer one: component fields, scenes, prefabs, messages, input actions, gamepads and saved games. What 0.1.6 added needs its SDK or a newer one: collision callbacks, rays, overlaps and the character controller. What 0.1.8 added needs its SDK or a newer one: [sound](../gameplay/audio.md) and the buttons of the [game UI](../gameplay/game-ui.md). What 0.1.9 added needs its SDK or a newer one: [animators](../gameplay/animation.md), and [tile maps and particles](../gameplay/2d.md). What 0.2.0 added needs its SDK: [pause and speed](../gameplay/time.md), random numbers and [the mouse of a camera](../gameplay/input.md#the-mouse-of-a-camera). Everything else about materials, sounds and the interface are component fields ([Component fields](#component-fields)).
- **Checking:** `zovex native compat` compares the project's SDK copy with the engine:

```powershell
zovex native compat --project C:\Games\MyRustGame
```

```json
{
  "engine": "0.2.0",
  "engine_sdk": "0.2.0",
  "engine_abi": "1.6",
  "project_sdk": "0.1.9",
  "project_abi": "1.5",
  "verdict": "compatible_older_sdk",
  "loads": true,
  "note": "SDK 0.1.9 is older than this engine's 0.2.0: modules load; newer SDK API needs an updated copy"
}
```

| Verdict | Meaning |
|---|---|
| `compatible` | The project has this engine's SDK. |
| `compatible_older_sdk` | An older SDK: its modules load, but API added later is missing until you update the copy. |
| `incompatible` | The copy builds a newer ABI than the engine implements: such modules are refused. |

## A behaviour

```rust
use zovex_sdk::*;

/// Spins its entity around the Y axis.
pub struct Spinner {
    degrees_per_second: f32,
}

impl Behaviour for Spinner {
    const NAME: &'static str = "Spinner";
    const FIELDS: &'static [Field] = &[Field::number("degrees_per_second", 90.0)];

    fn create(config: &Config) -> Result<Self> {
        Ok(Spinner { degrees_per_second: config.f32("degrees_per_second").unwrap_or(90.0) })
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, dt: f32) -> Result<()> {
        ctx.rotate(entity, Quat::from_rotation_y(self.degrees_per_second.to_radians() * dt))
    }
}

export_module!(behaviours = [Spinner]);
```

- `NAME` is what a `NativeBehaviour` component refers to. Names must be unique in the module.
- `FIELDS` declares the behaviour's settings with their defaults: `Field::number`, `Field::boolean`, `Field::vec3` and `Field::text`.
- `create` builds one instance per entity from its `Config`. `Config::f32`, `number`, `boolean`, `vec3` and `text` read the values.
- `export_module!` lists every behaviour. Add `requires = [Physics]` if the module cannot work without physics: it then refuses to load in projects without the physics module.

## Attaching a behaviour to an entity

Add a **NativeBehaviour** component in the inspector and pick the behaviour from the list. The inspector shows the declared fields with their types (checkbox, number, vector, text). Values you change are stored in the component's `properties`, and fields you leave alone keep the default.

The component's fields:

| Field | Meaning |
|---|---|
| `module` | Empty means the project's own module |
| `behaviour` | The behaviour's `NAME` |
| `enabled` | Unticked: no instance is created |
| `properties` | JSON object that overrides field defaults, for example `{"degrees_per_second": 180}` |

Unknown keys and values of the wrong type are reported, and the default is used.

## Callbacks

| Callback | When |
|---|---|
| `create(config)` | When play starts, or when the component is added or changed during play |
| `on_start(ctx, entity)` | Once, in the first frame of the instance |
| `on_update(ctx, entity, dt)` | Every frame while playing |
| `on_message(ctx, entity, message)` | For every [message](../gameplay/messages.md) sent to the entity, after the updates of the frame (since 0.1.5) |
| `on_fixed_update(ctx, entity, dt)` | Every fixed step while playing (before physics) |
| `on_collision_enter(ctx, entity, collision)` | After the physics step in which a solid body began to touch the entity. `Collision` has `other`, `normal` and `speed` (since 0.1.6, [Physics](../physics/overview.md#collision-events)) |
| `on_collision_exit(ctx, entity, other)` | When that touch ended, or the other entity was destroyed (since 0.1.6) |
| `on_trigger_enter(ctx, entity, other)`, `on_trigger_exit(ctx, entity, other)` | When the entity and a trigger began or stopped overlapping (since 0.1.6) |
| `on_stop(ctx, entity)` | Once, when play stops, the game goes on in another scene, or the component is disabled, removed or changed. Not called when the entity itself was destroyed. |

The instance is dropped after `on_stop`. **Pause** in the editor stops all callbacks. While the game [pauses itself](../gameplay/time.md), only `NativeBehaviour` components with `when_paused` get `on_update`; messages still arrive (since 0.2.0). Stop restores the scene as it was before Play, as for ZovexScript.

Only `create` must be written. Since SDK 0.1.3 (ABI 1.1), a callback you leave out answers "not implemented", and the engine stops calling it for that behaviour, so unused callbacks cost nothing. Modules built with an older SDK (ABI 1.0) get every callback, as before. Modules built for ABI 1.2 or older get no collision callbacks.

## Errors and panics

Every callback returns `Result<()>`. If a callback returns an error, or panics:

- that instance stops: it gets no more callbacks until play restarts or its component changes;
- other instances keep running;
- the error is reported with the behaviour, the entity and the callback, in the console and in **Project → Native**.

`Error::new("message")` creates your own error. Engine calls return errors such as `NotFound` (the entity no longer exists), `MissingComponent` (for example no `RigidBody`) or `Unsupported` (for example physics in a project without the physics module); see `Error::kind`.

## The `Context`

Every callback receives a `Context`. It is valid only during that callback; the engine refuses calls made with an old one.

| Area | Functions |
|---|---|
| Log | `log`, `warn`, `error_log` |
| Time and engine | `time` (`delta`, `fixed_delta`, `elapsed`, `frame`), `engine_version`, `abi_version`, `has(capability)` |
| [Pause and speed](../gameplay/time.md) (since 0.2.0) | `pause`, `is_paused`, `set_speed`, `speed`, `real_delta` |
| [Random numbers](../gameplay/overview.md#random-numbers) (since 0.2.0) | `random`, `random_range` |
| Entities | `create_entity`, `find_entity`, `is_alive`, `destroy`, `name`, `entity_count`, `query(component)` |
| Transform | `transform`, `set_transform`, `position`, `set_position`, `translate`, `rotation`, `set_rotation`, `rotate`, `scale`, `set_scale` |
| Components (since 0.1.5) | `get`, `set`, `has_component`, `add_component`, `remove_component` ([below](#component-fields)) |
| Hierarchy (since 0.1.5) | `parent`, `set_parent`, `child` |
| Input | `key_down`, `key_pressed`, `mouse_down`, `mouse_position`; since 0.2.0 [the mouse of a camera](../gameplay/input.md#the-mouse-of-a-camera): `mouse_delta`, `mouse_wheel`, `capture_mouse`, `mouse_captured` |
| [Input actions](../gameplay/input.md) (since 0.1.5) | `action`, `action_down`, `action_pressed`, `action_released` |
| [Gamepads](../gameplay/input.md#gamepads) (since 0.1.5) | `pad_connected`, `pad_down`, `pad_pressed`, `pad_axis`, `pad_rumble` |
| [Scenes](../gameplay/scenes.md) and [prefabs](../gameplay/prefabs.md) (since 0.1.5) | `load_scene`, `current_scene`, `quit`, `spawn_prefab` |
| [Messages](../gameplay/messages.md) (since 0.1.5) | `send`, `send_all` |
| [Saved games](../gameplay/saved-games.md) (since 0.1.5) | `save_set`, `save_get`, `save_has`, `save_remove`, `save_clear`, `save_write`, `save_read`, `save_exists`, `save_delete` |
| [Sound](../gameplay/audio.md) (since 0.1.8, with the audio module) | `play_audio`, `stop_audio`, `audio_playing`, `play_sound`, `play_sound_at`, `bus_volume`, `set_bus_volume` |
| [Buttons of the interface](../gameplay/game-ui.md) (since 0.1.8, with the ui module) | `focus_button`, `focused_button`, `hovered_button` |
| [Animators](../gameplay/animation.md) (since 0.1.9) | `play_animation`, `stop_animation`, `animation`, `set_animation_float`, `set_animation_bool`, `trigger_animation`, `animation_value` |
| [Tile maps and particles](../gameplay/2d.md) (since 0.1.9) | `tile`, `set_tile`, `tile_at`, `tile_center`, `emit_particles`, `clear_particles`, `particle_count` |
| Physics (with the physics module) | `velocity`, `set_velocity`, `apply_impulse`, `is_colliding`, `gravity`, `set_gravity`; since 0.1.6 `raycast`, `overlap_sphere`, `overlap_box` and `move_character` ([Physics](../physics/overview.md#queries)) |

Entities are handles that can go stale: once an entity is destroyed, calls with its handle return `NotFound`, never another entity's data. Positions, rotations and scales must be finite numbers.

Math types: `Vec2`, `Vec3` (with `+`, `-`, `*` and `/` by a number, `dot`, `cross`, `length`, `normalize_or_zero`), `Quat` (`from_rotation_x/y/z`, `from_axis_angle`, `*`, `rotate`) and `Transform`. Keys are `Key::A`…`Key::Z`, `Key::Num0`…`Key::Num9`, `Key::F1`…`Key::F12`, arrows, `Key::Space`, `Key::Shift` and the other names in `Key::ALL`, the same names ZovexScript uses.

## Component fields

Since 0.1.5 a behaviour reads and writes the fields of every [component](../core/components.md), on every entity, by their names:

```rust
use zovex_sdk::*;

/// Makes the light of its entity flicker.
pub struct Flicker {
    base: f32,
}

impl Behaviour for Flicker {
    const NAME: &'static str = "Flicker";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(Flicker { base: 1.0 })
    }

    fn on_start(&mut self, ctx: &mut Context, entity: Entity) -> Result<()> {
        if !ctx.has_component(entity, "Light")? {
            ctx.add_component(entity, "Light")?;
            ctx.set(entity, "Light", "color", [1.0, 0.7, 0.4, 1.0])?;
        }
        self.base = ctx.get(entity, "Light", "intensity")?;
        Ok(())
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, _dt: f32) -> Result<()> {
        let seconds = ctx.time().elapsed as f32;
        ctx.set(entity, "Light", "intensity", self.base * (1.0 + 0.2 * (seconds * 9.0).sin()))
    }
}

export_module!(behaviours = [Flicker]);
```

| Field type | Rust type |
|---|---|
| whole number | `i64`, `i32` or `u32` |
| other number | `f32` or `f64` |
| text, asset path, enum value | `String` |
| `vec2`, `vec3` | `Vec2`, `Vec3` |
| `color` | `[f32; 4]` |
| `quat` | `Quat` |
| `entity` | `Entity` |

`FieldValue` takes all of them. A component or a field that does not exist, and a value of another type, are errors.

## A second example: input and physics

```rust
use zovex_sdk::*;

/// Moves its entity with W/A/S/D; Space applies an upward impulse.
pub struct Mover {
    speed: f32,
    jump: f32,
}

impl Behaviour for Mover {
    const NAME: &'static str = "Mover";
    const FIELDS: &'static [Field] = &[Field::number("speed", 4.0), Field::number("jump", 5.0)];

    fn create(config: &Config) -> Result<Self> {
        let speed = config.f32("speed").unwrap_or(4.0);
        if speed < 0.0 {
            return Err(Error::new("speed must not be negative"));
        }
        Ok(Mover { speed, jump: config.f32("jump").unwrap_or(5.0) })
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, dt: f32) -> Result<()> {
        let mut direction = Vec3::ZERO;
        if ctx.key_down(Key::W) {
            direction.z += 1.0;
        }
        if ctx.key_down(Key::S) {
            direction.z -= 1.0;
        }
        if ctx.key_down(Key::A) {
            direction.x -= 1.0;
        }
        if ctx.key_down(Key::D) {
            direction.x += 1.0;
        }
        ctx.translate(entity, direction.normalize_or_zero() * (self.speed * dt))?;
        if ctx.key_pressed(Key::Space) && ctx.has(Capability::Physics) {
            // Needs a RigidBody: without one this returns MissingComponent and stops this instance.
            ctx.apply_impulse(entity, Vec3::new(0.0, self.jump, 0.0))?;
        }
        Ok(())
    }
}

export_module!(behaviours = [Mover]);
```

## Building and reloading

- **Editor:** **Project → Native → Build native code** runs cargo in the background, so you can keep working. The section shows the result, the build time and the end of the build log.
  - In edit mode, the new module is loaded at once.
  - While playing, it is loaded when play stops: there is no reload during play.
  - If the build fails, the module that is loaded stays loaded.
- **CLI:** `zovex native build` builds; `zovex native status` prints the state as JSON.
- **Reload** (edit mode) loads the trusted library again, for example after building it outside the editor.

The build runs `cargo build --release` in `native\`, without a shell, and writes the whole output to `.zovex\native_build.log`.

## Static C runtime

Projects created since 0.1.3 have `native\.cargo\config.toml`, which builds the module with the static C runtime, like the engine's own executables. A game's module then imports only Windows libraries, and players need no Visual C++ Redistributable. Each side has its own C runtime, which is safe because memory never changes hands between the module and the engine.

For a project created before 0.1.3, create the file yourself:

```toml
# Static C runtime: players need no Visual C++ Redistributable (the game runtime is built
# the same way). Memory never changes hands between this module and the engine (instances
# are freed by the module that created them, strings are copied), so each side having its
# own C runtime is safe.
[target.x86_64-pc-windows-msvc]
rustflags = ["-C", "target-feature=+crt-static"]
```

Without it, `zovex build` warns that the module imports `VCRUNTIME140.dll`.

## In game builds

`zovex build` builds the native code too (only with trusted builds), checks its ABI and that it is a Windows x64 DLL, and ships it as `native\<module>.dll` with its SHA-256 in `build.json`. A Rust toolchain is needed only on the computer that builds the game. See [Building a game](../building/game-builds.md#a-rust-or-mixed-game).

## Profiling

The profiler shows native time as `native` (frame update) and `native.fixed` (fixed steps), with one entry per behaviour, `native:<Behaviour>`, holding the time and the number of calls. **Project → Native** shows the same per-behaviour times during play. See [Profiler and benchmarks](../resources/profiler.md).

When native code ends the program, a [crash report](../resources/crash-reports.md) names the function and the line (since 0.2.0). A panic that the program survives leaves a report too.

## Limitations

- Not sandboxed; see [Native code trust](native-trust.md).
- Behaviours only: no native systems, resources or custom components.
- No reload during play.
- Modules built with an SDK older than 0.1.3 get every callback, including those they do not define. For simple callbacks, the engine's per-entity work is still larger than the time spent in your code.
- Native modules are not code-signed.
- The SDK is available only inside Rust and mixed projects; it is not distributed separately.
