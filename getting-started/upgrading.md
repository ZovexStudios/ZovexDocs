# Projects of an older engine

> **Available since:** 0.2.0 · **Platforms:** Windows x64

`project.zxproject` names the engine that a project was made for, such as `"engine": "^0.1.9"`. While the first number is 0, that means 0.1.9 or a later 0.1, and not 0.2.0. The project still opens in 0.2.0, and its scenes, scripts and Rust modules work. But `zovex validate` reports the engine as a problem, and a [game build](../building/game-builds.md) refuses the project until it is taken over.

## Taking a project over

- **Editor:** it asks when it opens such a project. **Not now** leaves the project as it is; the question comes again the next time.
- **CLI:** the first line only tells what would change, the second does it:

  ```powershell
  zovex upgrade --check --project C:\Games\MyGame
  zovex upgrade --project C:\Games\MyGame
  ```

- **MCP:** `project_upgrade`, with `{"check": true}` for a look only.

| File | What happens |
|---|---|
| `project.zxproject` | It asks for this engine. Everything else in it stays. |
| `native\sdk\` | The SDK copy of the [Rust code](../programming/rust.md) becomes the one of this engine. Files of your own in that folder stay. |

Scenes, prefabs, materials, scripts and your Rust code keep their form. A project that asks for a newer engine is refused.

## The old files

Before anything changes, the files are copied to `.zovex\backup\before-0.2.0\`, with a list in `changes.json`. To go back, close the editor and copy them over the new ones.

- When a file cannot be written, the ones before it are put back, and the project is as it was.
- The engine knows the SDK files of every release since 0.1.2. It names a file that was changed by hand: the new one does not have that change, the old one is among the copied files.

## Afterwards

- **Rust code:** build it again (**Project → Native**, or `zovex native build`). A module that was built before keeps loading.
- **Plugins** whose manifest asks for another engine are named and not changed. They do not load until their `plugin.zxplugin` accepts this engine.
- **Claude Code:** `.mcp.json` names the `zovex.exe` of the old engine. `zovex mcp-config` of the new one writes it again.
- What is different in a version stands under **Compatibility** in its [release notes](../releases/README.md).

## Only the SDK copy

A project can take this engine and still have the SDK copy of an older one. Its module works, but newer functions of the SDK are missing. `zovex native update-sdk`, the command `native_sdk_update` or the button in **Project → Native** replaces the copy in the same way, and keeps the old files.
