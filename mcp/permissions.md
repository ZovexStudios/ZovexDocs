# Permissions and safety

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The project's `mcp` section decides what MCP clients may do:

```json
"mcp": {
  "allow_dangerous": false,
  "permissions": ["read", "scene.write", "project.write", "editor", "build"]
}
```

- **Permissions.** The five permissions above are the default. Remove some to restrict MCP, for example `["read"]` for read-only access. See [Commands](../core/commands.md#permissions).
- **Dangerous commands** are refused unless `allow_dangerous` is `true`:
  - `project_create` writes outside the project;
  - `asset_delete` deletes files;
  - `plugin_load` loads native code.
- **File access** stays inside the project folder:
  - `..`, absolute paths and drive letters are rejected;
  - the project file and the `.zovex` folder cannot be written or deleted through asset commands, whatever the spelling or letter case of the path;
  - text writes accept only known text file types.
- **No arbitrary programs.** No tool runs shell commands or programs chosen by the caller. The only external program an MCP tool can start is the official `dxc` shader compiler, on one `.hlsl` file in the project (`shader_compile`, permission `build`). Game builds are CLI-only.
- **Audit.** Every call, allowed or refused, is appended to `.zovex\audit.log` with the caller `mcp`. The editor's MCP tab shows the latest records.

{% hint style="danger" %}
Allowing dangerous commands lets an MCP client delete project files and load native plugins, which run with full access to your computer. Enable it only for clients and plugins you trust.
{% endhint %}
