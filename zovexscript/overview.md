# ZovexScript overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · module `zovex.script`

ZovexScript is the engine's own statically typed scripting language for gameplay code. Scripts are compiled to bytecode and run in a sandboxed virtual machine.

The engine API (host functions and component layouts) is known to the compiler. A misspelled component field or a wrong argument type is therefore a **compile error with a line and column**, not a crash in play mode.

## A first script

`scripts/rotator.zescript`:

```zescript
// Spins the entity around Y and bobs it up and down.
component Rotator {
    degrees_per_second: float = 90.0,
    bob_height: float = 0.25,
    time: float,
}

fn on_update(dt: float) {
    self.time += dt;
    let spin = quat_euler(0.0, self.degrees_per_second * dt, 0.0);
    self.Transform.rotation = quat_mul(spin, self.Transform.rotation);
    self.Transform.position.y = 1.0 + sin(self.time * 2.0) * self.bob_height;
}
```

Attach it to an entity with a `Script` component: `path` = `scripts/rotator.zescript`. The `component` block declares per-entity state; an entity overrides its defaults through the Script's `properties`, for example `{"degrees_per_second": 180}`.

## Lifecycle hooks

| Function | Called |
|---|---|
| `on_start()` | When play mode starts, or when the script is attached while playing |
| `on_update(dt: float)` | Every frame while playing |
| `on_message(name: string, value: float, from: entity)` | For every [message](../gameplay/messages.md) sent to the entity, after the updates of the frame (since 0.1.5) |
| `on_fixed_update(dt: float)` | Every fixed physics step |
| `on_collision_enter(other: entity, normal: vec3, speed: float)`, `on_collision_exit(other: entity)` | After the physics step in which a solid body began or stopped touching the entity (since 0.1.6, [Physics](../physics/overview.md#collision-events)) |
| `on_trigger_enter(other: entity)`, `on_trigger_exit(other: entity)` | After the physics step in which the entity and a trigger began or stopped overlapping (since 0.1.6) |
| `on_stop()` | When play mode stops, when the game goes on in another scene, or when the script is switched off or taken off the entity. Not when the entity itself is destroyed |

## Tools

| Tool | What it does |
|---|---|
| `zovex script check <file>…` | Compiles and prints `file:line:col: message` diagnostics |
| `zovex script run <file> [--verbose]` | Runs the script's `main()` against the main scene |
| `script_compile` command | Returns the functions, component fields and instruction count, or the diagnostics |
| Editor **Script** tab | Checks while you type and highlights error lines |

## Next

- [Language reference](language.md)
- [Engine API](engine-api.md)
- [Gameplay overview](../gameplay/overview.md): scenes, prefabs, messages, input, saved games
- [Limits and safety](limits.md)
