# Plugins overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Plugins add engine commands. A command added by a plugin works everywhere a built-in command works: the CLI, the editor console and MCP, under the same permissions and audit log.

| Kind | Runs as | Trust |
|---|---|---|
| [Native](native.md) | A DLL loaded into the engine process (C ABI) | **Full trust.** Runs with all the rights of the engine process. Loads only after you trust the exact file. |
| [Script](script.md) | ZovexScript in the sandboxed VM | Sandboxed: only `log`, instruction budget, `read` permission |

## Where plugins live

`<project>\plugins\<id>\plugin.zxplugin`, next to the plugin's DLL or script.

When a project opens (editor, CLI, `zovex mcp`, game builds), the engine loads the plugins in its `plugins` folder:

- **script plugins** load automatically;
- **native plugins** load only if you trusted that exact DLL for this project (since 0.1.2). Before 0.1.2 they loaded automatically.

A game build packs only the native plugins you trust, and the game loads only those listed in its `build.json` with a matching SHA-256 ([Building a game](../building/game-builds.md#native-plugins)). Script plugins are not packed.

`plugin_load` loads a plugin again after `plugin_unload`.

{% hint style="danger" %}
Trusting a native plugin lets it run with your user rights. Trust plugins only from sources you trust, in **Project → Plugins → Trust and load** or with `zovex native trust --plugin <id>`; see [Native code trust](../programming/native-trust.md). MCP clients cannot add a DLL to a project (asset commands write only text files) and cannot grant trust.
{% endhint %}

| Command | Permission | Notes |
|---|---|---|
| `plugin_list` | read | Lists plugins and any problems; for native plugins also the library, its SHA-256 and whether it is trusted |
| `plugin_load` | project.write, **dangerous** | Refused for MCP unless `allow_dangerous`; a native plugin must also be trusted |
| `plugin_unload` | project.write | Removes the plugin and its commands |

The editor's **Project → Plugins** section shows the same information, whether each plugin is sandboxed, Load and Unload buttons, and **Trust and load** for an untrusted native plugin.

## Manifest checks

A plugin is refused, and `plugin_list` says why, when:

- its `engine` version requirement does not match the running engine, or `abi` is not 1;
- a dependency is missing;
- it registers a command that is not listed in `mcp_tools`;
- it registers a command with a permission not listed in `permissions`, or uses an unknown permission;
- its library or script path leaves the plugin folder, or the file is missing.

Commands are registered only after every check passes. A refused plugin leaves nothing behind.
