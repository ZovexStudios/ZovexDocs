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
  - `plugin_load` loads native code;
  - `native_reload` loads the project's Rust module, and `native_build` builds and loads it (since 0.1.2).
- **Native code also needs your trust.** No MCP command can grant it. `native_build` and `native_reload` are refused until you trust the project in the editor or with `zovex native trust`, even with `allow_dangerous` ([Native code trust](../programming/native-trust.md)).
- **File access** stays inside the project folder:
  - `..`, absolute paths and drive letters are rejected;
  - the project file and the `.zovex` folder cannot be written or deleted through asset commands, whatever the spelling or letter case of the path;
  - text writes accept only known text file types.
- **No arbitrary programs.** No tool runs shell commands or programs chosen by the caller. Two tools start a fixed program with fixed arguments: the official `dxc` shader compiler on one `.hlsl` file in the project (`shader_compile`, permission `build`), and `cargo build` in the project's `native` folder (`native_build`, permission `build`, dangerous, trusted builds only). Game builds are CLI-only.
- **Audit.** Every call, allowed or refused, is appended to `.zovex\audit.log` with the caller `mcp`. The editor's MCP tab shows the latest records.

{% hint style="danger" %}
Allowing dangerous commands lets an MCP client delete project files and load or build native code that you trusted, which runs with full access to your computer. Enable it only for clients and plugins you trust.
{% endhint %}
