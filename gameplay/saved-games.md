# Saved games

> **Available since:** 0.1.5 · **Platforms:** Windows x64

Gameplay code keeps named values: booleans, whole numbers, numbers and texts. They stay while the [scenes change](scenes.md). Writing puts them into a **slot**, a file in the player's profile, and reading brings them back.

## From ZovexScript

```zescript
fn on_message(name: string, value: float, from: entity) {
    if name == "coin" {
        save.set_int("coins", save.get_int("coins", 0) + 1);
    }
}

fn on_update(dt: float) {
    if input.key_pressed("F5") {
        save.set_string("scene", scene.current());
        save.write("slot1");
    }
    if input.key_pressed("F9") && save.read("slot1") {
        scene.load(save.get_string("scene", "scenes/main.zxscene"));
    }
}
```

| Function | What it does |
|---|---|
| `save.set_bool`, `set_int`, `set_float`, `set_string` | Keeps a value under a name |
| `save.get_bool`, `get_int`, `get_float`, `get_string` | The value, or the second argument when there is none of this name and type |
| `save.has(key)`, `save.remove(key)`, `save.clear()` | Whether a value is kept; forget one value; forget all. Files stay |
| `save.write(slot)` | Writes the values to a slot |
| `save.read(slot)` | Replaces the values with those of a slot; false when the slot does not exist |
| `save.exists(slot)`, `save.delete(slot)` | Whether a slot exists; remove a slot |

## From Rust

```rust
use zovex_sdk::*;

/// Counts "coin" messages and writes the count after each one.
pub struct Purse;

impl Behaviour for Purse {
    const NAME: &'static str = "Purse";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(Purse)
    }

    fn on_message(&mut self, ctx: &mut Context, _entity: Entity, message: &Message) -> Result<()> {
        if message.name == "coin" {
            let coins: i64 = ctx.save_get("coins").unwrap_or(0);
            ctx.save_set("coins", coins + 1)?;
            ctx.save_write("slot1")?;
        }
        Ok(())
    }
}

export_module!(behaviours = [Purse]);
```

## Rules

- The values start empty when play starts.
- A slot name has 1 to 64 of the characters `A`–`Z`, `a`–`z`, `0`–`9`, `-` and `_`. It can never name a file somewhere else.
- Whole numbers are exact up to 2^53. A file holds at most 16 MB.
- A damaged file is an error and leaves the kept values as they are.
- The engine writes a temporary file first, so a crash leaves the old file or the new one, never half of one.

## Where the files are

| The game runs from | Folder |
|---|---|
| A [game build](../building/game-builds.md) | `%LOCALAPPDATA%\ZovexGames\<game>\saves\` |
| Its project (editor, `zovex run`) | `.zovex\saves\` in the project |
| `zovex test` (since 0.2.0) | `.zovex\test-saves\` in the project, empty at the start of every test |

`<game>` is the `name` of the project. Two games with the same name share the folder, and renaming a project leaves the old saved games behind.

A slot is the file `<slot>.zxsave`, in JSON, with the version of its format. A file of a newer version is refused with that reason.

The commands `save_list` and `save_delete` show and remove the slots of a project ([Commands](../core/commands.md)). `save_delete` is a dangerous command, because it cannot be undone: MCP callers can run it only when the project allows [dangerous commands](../mcp/permissions.md).

## Limitations

- Saved games are neither encrypted nor signed: a player can read and change them.
- Only the values you keep are saved, not the entities of the scene.
- There is no synchronisation between computers.
