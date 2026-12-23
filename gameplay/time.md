# Pause and speed

> **Available since:** 0.2.0 · **Platforms:** Windows x64

A game has its own clock. Its code stops it for a menu, and makes it slower or faster.

## A pause menu

The menu is a `UiCanvas` with a script. The `Script` component has **`when_paused`** turned on, so this script goes on while everything else stands:

```zescript
fn on_update(dt: float) {
    if input.key_pressed("Escape") {
        show(!time.paused());
    }
}

// The button "Go on" sends this message.
fn on_message(name: string, value: float, from: entity) {
    if name == "go on" {
        show(false);
    }
}

fn show(open: bool) {
    time.pause(open);
    self.UiCanvas.visible = open;
}
```

## Slow motion

```rust
use zovex_sdk::*;

/// Slows the game down while its entity is in the air.
pub struct SlowJump;

impl Behaviour for SlowJump {
    const NAME: &'static str = "SlowJump";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(SlowJump)
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, _dt: f32) -> Result<()> {
        let speed = if ctx.is_colliding(entity)? { 1.0 } else { 0.4 };
        ctx.set_speed(speed)
    }
}

export_module!(behaviours = [SlowJump]);
```

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| Stop the clock, let it go on | `time.pause(true)`, `time.pause(false)` | `pause(true)`, `pause(false)` |
| Whether it stands | `time.paused()` | `is_paused()` |
| Change the speed | `time.set_speed(0.3)` | `set_speed(0.3)` |
| The speed | `time.speed()` | `speed()` |
| The time since the last frame for the player | `time.real_delta()` | `real_delta()` |

The command `game_time` does the same from the CLI, MCP and the console of the editor ([Commands](../core/commands.md)).

## What stands and what goes on

| | In a pause | At another speed |
|---|---|---|
| `on_update` | Runs only for a `Script` or `NativeBehaviour` with `when_paused`, and gets the time of the player as `dt` | `dt` follows the speed |
| `on_fixed_update`, physics, collisions | Stand | Follow the speed |
| Animators, particles, `time.elapsed()` | Stand | Follow the speed |
| [Interface](game-ui.md) | Works, with mouse, keyboard and gamepads | In the time of the player |
| [Messages](messages.md), [input actions](input.md), [saved games](saved-games.md), [change of scene](scenes.md) | Work, for every entity | Work |
| [Sounds](audio.md) | An `AudioSource` waits, unless it has `when_paused`; `play_sound` plays | As recorded: change `pitch` for more |
| Motors of the gamepads | Rest | Run |

## Rules

- **From the next frame on:** the frame that asks for a pause or a speed is played to its end. `time.paused()` and `time.speed()` give what was asked for last.
- **Speeds** go from 0 to 10; 1 is the usual one. Another value is an error and changes nothing. At 0 nothing moves either, but every script keeps running, with 0 as `dt`.
- **Slow motion is as smooth as the usual speed:** the fixed steps get shorter, not rarer, so `on_fixed_update` gets a smaller `dt`. Above 1 there are more steps of 1/60 s in a frame.
- **Every scene starts unpaused at speed 1**, and so does every start of the game.
- **Pause in the toolbar of the editor** is something else: it holds everything, the menu too. The status bar tells the two apart.

## Limitations

- There is one clock for the whole game. One entity cannot have a speed of its own.
- Sounds do not follow the speed.
