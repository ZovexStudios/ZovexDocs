# Limits and safety

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Rule | Detail |
|---|---|
| Instruction budget | Every call into a script has a budget. The [resource profile](../resources/profiles.md) sets it, from 1 million (`minimum`) to 50 million (`maximum`) instructions. An endless loop stops with an `instruction limit` error instead of freezing the game. |
| Recursion depth | Deep recursion stops with an error. |
| No system access | Scripts cannot use the network, start processes or open files. They can only ask the engine for scenes and prefabs of the project, and for the [saved games](../gameplay/saved-games.md) of their own game, which are in a folder the engine chooses. |
| Project-confined imports | `import` paths are resolved inside the project. |
| Script plugins | Run with only `log` available; see [Script plugins](../plugins/script.md). |

A run-time script error (an instruction limit, a `throw` that is not caught, …) is logged with the entity name. The game keeps running, but that entity's script is disabled until the script file changes. `script_errors` lists the current errors.
