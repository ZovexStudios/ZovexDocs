# Changing scenes

> **Available since:** 0.1.5 · **Platforms:** Windows x64

A game starts in the startup scene of its project and can go on in any other scene of the project.

## From ZovexScript

```zescript
// On a door: the player walks in, the next level starts.
component Door {
    reach: float = 1.5,
}

fn on_update(dt: float) {
    let player = scene.find("Player");
    if entity.valid(player)
        && distance(player.Transform.position, self.Transform.position) < self.reach
    {
        scene.load("scenes/level2.zxscene");
    }
    if input.key_pressed("Escape") {
        game.quit();
    }
}
```

| Function | What it does |
|---|---|
| `scene.load(path)` | Goes on in another scene from the next frame |
| `scene.current()` | The file of the running scene; loading it starts it again |
| `game.quit()` | Ends the game after the frame |

## From Rust

```rust
use zovex_sdk::*;

/// Starts the running scene again when the entity falls.
pub struct FallGuard {
    floor: f32,
}

impl Behaviour for FallGuard {
    const NAME: &'static str = "FallGuard";
    const FIELDS: &'static [Field] = &[Field::number("floor", -10.0)];

    fn create(config: &Config) -> Result<Self> {
        Ok(FallGuard { floor: config.f32("floor").unwrap_or(-10.0) })
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, _dt: f32) -> Result<()> {
        if ctx.position(entity)?.y < self.floor {
            let scene = ctx.current_scene();
            ctx.load_scene(&scene)?;
        }
        Ok(())
    }
}

export_module!(behaviours = [FallGuard]);
```

## What happens

- The new scene is read and checked at once. A scene that is missing or does not load is an error of the code that asked for it, and the running scene stays.
- The change happens at the start of the next frame: `on_stop` runs everywhere, the old entities go, the new scene loads, and its code starts.
- Nothing of the old scene stays, except the values kept for [saved games](saved-games.md).
- `game.quit()` closes the window of a game. In the editor it ends play mode.
- In the editor, **Stop** brings back the scene that was open, however many scenes the game went through ([Play mode](../editor/play-mode.md)).

The command `play_scene` does the same from outside, while a game plays in the editor or over MCP ([Commands](../core/commands.md)).

## In game builds

A build packs every scene whose whole path is written in a script, as in the example above. A path that is put together while the game runs, or that only Rust code names, has to be listed in `build.include` ([Assets and the build cache](../building/assets-and-cache.md#what-is-packed)).

## Limitations

- A scene loads in one go, so a large one can cause a short pause. There is no loading in the background.
- One scene runs at a time.
