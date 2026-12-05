# Limits and safety

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Rule | Detail |
|---|---|
| Instruction budget | Every call into a script has a budget. The [resource profile](../resources/profiles.md) sets it, from 1 million (`minimum`) to 50 million (`maximum`) instructions. An endless loop stops with an `instruction limit` error instead of freezing the game. |
| Recursion depth | Deep recursion stops with an error. |
| No system access | Scripts cannot read or write files, use the network or start processes. |
| Project-confined imports | `import` paths are resolved inside the project. |
| Script plugins | Run with only `log` available; see [Script plugins](../plugins/script.md). |

A run-time script error (an instruction limit, a `throw` that is not caught, …) is logged with the entity name. The game keeps running, but that entity's script is disabled until the script file changes. `script_errors` lists the current errors.
