# Plugins overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Plugins add engine commands. A command added by a plugin works everywhere a built-in command works: the CLI, the editor console and MCP, under the same permissions and audit log.

| Kind | Runs as | Trust |
|---|---|---|
| [Native](native.md) | A DLL loaded into the engine process (C ABI) | **Full trust.** Runs with all the rights of the engine process. |
| [Script](script.md) | ZovexScript in the sandboxed VM | Sandboxed: only `log`, instruction budget, `read` permission |

## Where plugins live

`<project>\plugins\<id>\plugin.zxplugin`, next to the plugin's DLL or script.

**Every plugin in the project's `plugins` folder is loaded automatically when the project opens:** in the editor, the CLI, `zovex mcp` and game builds. `plugin_load` is only needed to load a plugin again after `plugin_unload`.

{% hint style="danger" %}
Because native plugins load automatically, **opening a project runs the native plugins inside it**. Only open projects from sources you trust. MCP clients cannot add a DLL to a project: asset commands write only text files.
{% endhint %}

| Command | Permission | Notes |
|---|---|---|
| `plugin_list` | read | Lists plugins and any problems |
| `plugin_load` | project.write, **dangerous** | Refused for MCP unless `allow_dangerous` |
| `plugin_unload` | project.write | Removes the plugin and its commands |

The editor's **Project → Plugins** section shows the same information, with Load and Unload buttons.

## Manifest checks

A plugin is refused, and `plugin_list` says why, when:

- its `engine` version requirement does not match the running engine, or `abi` is not 1;
- a dependency is missing;
- it registers a command that is not listed in `mcp_tools`;
- it registers a command with a permission not listed in `permissions`, or uses an unknown permission;
- its library or script path leaves the plugin folder, or the file is missing.

Commands are registered only after every check passes. A refused plugin leaves nothing behind.
