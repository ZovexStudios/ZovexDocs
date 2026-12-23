# Limits and safety

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Rule | Detail |
|---|---|
| Instruction budget | Every call into a script has a budget. The [resource profile](../resources/profiles.md) sets it, from 1 million (`minimum`) to 50 million (`maximum`) instructions. An endless loop stops with an `instruction limit` error instead of freezing the game. |
| Recursion depth | Deep recursion stops with an error. |
| No system access | Scripts cannot use the network, start processes or open files. They can only ask the engine for scenes and prefabs of the project, and for the [saved games](../gameplay/saved-games.md) of their own game, which are in a folder the engine chooses. |
| Numbers | Infinity and "not a number", from a division by zero for example, do not get into components: writing them is an error of the script that names the field. Since 0.2.0 this counts for vectors, rotations and colors as it did for single numbers. |
| Project-confined imports | `import` paths are resolved inside the project. |
| Script plugins | Run with only `log` available; see [Script plugins](../plugins/script.md). |

## The size of a script

> **Available since:** 0.2.0

A script that is too large in one of these ways is refused with its place when it is compiled. So what compiles in the editor can also be built into a game.

| What | At most |
|---|---|
| Blocks, parentheses and the parts of one value inside each other | 64 levels |
| Structs in structs | 64 levels |
| Lists in lists | 16 levels |
| Values in a list that is written out (`push` adds more: 1,048,576) | 1,024 |
| Parameters of a function | 255 |
| Fields of a struct or component | 4,096 |
| A name | 255 characters |
| A text in the source (16 MB when it is put together at run time) | 1 MB |

## When a script fails

A run-time script error (an instruction limit, a `throw` that is not caught, …) is logged with the entity name. The game keeps running, but that entity's script is disabled until the script file changes. `script_errors` lists the current errors.
