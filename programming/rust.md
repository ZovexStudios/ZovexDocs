# Rust native code

> **Available since:** 0.1.2 · **Platforms:** Windows x64 · game module ABI 1.0 · Rust SDK 0.1.2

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

4. Build: **Project → Native → Build Native Code**, or `zovex native build --project C:\Games\MyRustGame`. The editor builds in the background and loads the module when the build succeeds.
5. Press Play. In the 3D template, `Rotator` spins the cube and `Kicker` kicks the ball when you press Space.

## The `native` folder

```
native\Cargo.toml         the crate: a cdylib named <project>_native
native\src\lib.rs         your behaviours
native\sdk\zovex_sdk\     the Rust SDK (a copy made when the project was created)
native\sdk\zovex_sys\     the ABI definitions the SDK uses
native\target\            build output (ignored by Git)
```

The SDK copy belongs to the project. **Project → Native** shows the engine's SDK version next to the project's.

## Versions

| Version | In 0.1.2 | Meaning |
|---|---|---|
| Engine | 0.1.2 | The Zovex Engine release |
| Rust SDK | 0.1.2 | The engine release the SDK came with |
| Game module ABI | 1.0 | The binary interface between the engine and a native module. It changes only when that interface changes, not with every engine release. |

- **Loading:** whether a built module loads depends only on the ABI version. The major versions must match, and the module's minor version must not be newer than the engine's.
- **Projects:** a project keeps the SDK copy it was created with. The engine does not update it.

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
| `on_fixed_update(ctx, entity, dt)` | Every fixed step while playing (before physics) |
| `on_stop(ctx, entity)` | Once, when play stops or the component is disabled, removed or changed. Not called when the entity itself was destroyed. |

The instance is dropped after `on_stop`. Pause stops all callbacks. Stop restores the scene as it was before Play, as for ZovexScript.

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
| Entities | `create_entity`, `find_entity`, `is_alive`, `destroy`, `name`, `entity_count`, `query(component)` |
| Transform | `transform`, `set_transform`, `position`, `set_position`, `translate`, `rotation`, `set_rotation`, `rotate`, `scale`, `set_scale` |
| Input | `key_down`, `key_pressed`, `mouse_down`, `mouse_position` |
| Physics (with the physics module) | `velocity`, `set_velocity`, `apply_impulse`, `is_colliding`, `gravity`, `set_gravity` |

Entities are handles that can go stale: once an entity is destroyed, calls with its handle return `NotFound`, never another entity's data. Positions, rotations and scales must be finite numbers.

Math types: `Vec2`, `Vec3` (with `+`, `-`, `*` and `/` by a number, `dot`, `cross`, `length`, `normalize_or_zero`), `Quat` (`from_rotation_x/y/z`, `from_axis_angle`, `*`, `rotate`) and `Transform`. Keys are `Key::A`…`Key::Z`, `Key::Num0`…`Key::Num9`, `Key::F1`…`Key::F12`, arrows, `Key::Space`, `Key::Shift` and the other names in `Key::ALL`, the same names ZovexScript uses.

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

- **Editor:** **Project → Native → Build Native Code** runs cargo in the background, so you can keep working. The section shows the result, the build time and the end of the build log.
  - In edit mode, the new module is loaded at once.
  - While playing, it is loaded when play stops: there is no reload during play.
  - If the build fails, the module that is loaded stays loaded.
- **CLI:** `zovex native build` builds; `zovex native status` prints the state as JSON.
- **Reload** (edit mode) loads the trusted library again, for example after building it outside the editor.

The build runs `cargo build --release` in `native\`, without a shell, and writes the whole output to `.zovex\native_build.log`.

## In game builds

`zovex build` builds the native code too (only with trusted builds) and ships the module next to the game. See [Game builds](../building/game-builds.md).

## Profiling

The profiler shows native time as `native` (frame update) and `native.fixed` (fixed steps), with one entry per behaviour, `native:<Behaviour>`, holding the time and the number of calls. **Project → Native** shows the same per-behaviour times during play. See [Profiler and benchmarks](../resources/profiler.md).

## Limitations

- Not sandboxed; see [Native code trust](native-trust.md).
- Behaviours only: no native systems, resources or custom components.
- No reload during play.
- The engine calls `on_fixed_update` even when a behaviour does not define it, and its per-entity overhead is larger than the time spent in simple callbacks.
- Native modules are not code-signed.
- The SDK is available only inside Rust and mixed projects; it is not distributed separately.
