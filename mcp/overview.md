# MCP overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Zovex Engine includes a [Model Context Protocol](https://modelcontextprotocol.io) server, so an AI assistant such as Claude Code can inspect and edit a project through the same commands as the editor.

```powershell
zovex mcp --project C:\Games\MyGame
```

The server speaks JSON-RPC 2.0 over stdio.

| Feature | Detail |
|---|---|
| Protocol versions | 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 (negotiated). Batches are read where the protocol has them, in the last two (since 0.2.0) |
| Tools | Every engine [command](../core/commands.md) the project's policy allows, with its JSON schema. Commands of loaded plugins too. |
| Errors | Returned as tool results with `isError: true` and an error kind such as `[permission_denied]` |
| Images | The `screenshot` tool returns a PNG image |
| Resources | `zovex://project`, `zovex://scene`, `zovex://log` |

## Two modes

| Mode | When | Effect |
|---|---|---|
| Headless | No editor is open on the project | The server opens the project itself |
| Live editor | The editor is open on the project | Calls go to the running editor, so changes appear on screen at once and join the editor's undo history ([Live editor bridge](live-editor.md)) |

When the mode changes, the server tells the client that the tool list changed.

## Good first calls

1. `engine_info`: version, modules, hardware.
2. `scene_info`: the entities of the open scene.
3. `component_types`: every component and field.
4. `script_api`: the ZovexScript engine API.
5. `screenshot`: see the result.
6. `play_step`: play some frames, with keys, mouse and gamepad if you want (since 0.2.0, [Test specs](../cli/test-specs.md)).

## Next

- [Setting up Claude Code](claude-code.md)
- [Permissions and safety](permissions.md)
