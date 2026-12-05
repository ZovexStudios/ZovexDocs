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
| `on_fixed_update(dt: float)` | Every fixed physics step |
| `on_stop()` | When play mode stops, or when the entity is destroyed |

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
- [Limits and safety](limits.md)
