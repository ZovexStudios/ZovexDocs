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
  - `save_delete` deletes a saved game of the project (since 0.1.5), and `profile_delete` a [recording](../resources/profiler.md#recordings) (since 0.2.0);
  - `plugin_load` loads native code;
  - `native_reload` loads the project's Rust module, and `native_build` builds and loads it (since 0.1.2);
  - `game_build` writes a game build, possibly outside the project, and builds the project's Rust code when it has some (since 0.1.3).
- **Native code also needs your trust.** No MCP command can grant it. `native_build`, `native_reload` and a `game_build` of a project with Rust code are refused until you trust the project in the editor or with `zovex native trust`, even with `allow_dangerous` ([Native code trust](../programming/native-trust.md)).
- **File access** stays inside the project folder:
  - `..`, absolute paths and drive letters are rejected;
  - the project file and hidden files and folders (`.zovex`, `.git`, `.claude`, `.vscode`, `.mcp.json` and every other name that starts with a dot; before 0.1.7 only `.zovex`) cannot be written, deleted or moved through asset commands, whatever the spelling or letter case of the path. Other tools take commands from such files;
  - `asset_move` keeps a file's extension, and does not move the project folder, `native` or `plugins` (since 0.1.7);
  - text writes accept only known text file types.
- **No arbitrary programs.** No tool runs shell commands or programs chosen by the caller. Two tools start a fixed program with fixed arguments: the official `dxc` shader compiler on one `.hlsl` file in the project (`shader_compile`, permission `build`), and `cargo build` in the project's `native` folder (`native_build`, permission `build`, dangerous, trusted builds only). `game_build` (permission `build`, dangerous) runs the same build as `zovex build`, with a verified precompiled runtime. The read-only build commands `build_plan`, `build_report`, `build_runtimes`, `build_inspect` and `build_cache_info` need only `read`; `build_cache_clear` needs `project.write` and deletes nothing but the build cache.
- **Audit.** Every call, allowed or refused, is appended to `.zovex\audit.log` with the caller `mcp`. The editor's MCP tab shows the latest records. Since 0.2.0 the log has an end: with 32 MB, about 300,000 calls, it becomes `.zovex\audit.old.log`, in place of the one before. Copy that file if you have to keep all of them.
- **Unknown arguments** are an error since 0.2.0. Before, a command passed over them and reported success.

{% hint style="danger" %}
Allowing dangerous commands lets an MCP client delete project files and load or build native code that you trusted, which runs with full access to your computer. Enable it only for clients and plugins you trust.
{% endhint %}
