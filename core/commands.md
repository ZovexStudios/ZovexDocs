# Commands

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Everything the engine can do from outside is a **command**: a name, a JSON schema for its arguments, a permission, and an optional `dangerous` flag.

## Running commands

| From | How |
|---|---|
| CLI | `zovex call <command> '<json>' --project <dir>`, for example `zovex call entity_find '{"name":"Player"}'`. Each call is a new process, so scene changes are not kept unless the same call saves them. |
| Editor | The Console tab's command line: `entity_find {"name": "Player"}` |
| MCP | Every allowed command is an MCP tool with the same name and schema ([MCP overview](../mcp/overview.md)) |
| Plugins | Plugins can register new commands ([Plugins](../plugins/overview.md)) |

`zovex commands` lists all commands with their permissions.

## Permissions

| Permission | Allows |
|---|---|
| `read` | Reading state: project, scene, entities, logs, profiler, screenshots |
| `scene.write` | Changing the open scene, undo and redo |
| `project.write` | Writing files in the project: scenes, assets, scripts, settings |
| `editor` | Editor actions: selection, play mode, game tests |
| `build` | Compiling scripts and shaders, building native code and games |

The editor and the CLI are trusted callers. MCP callers get only the permissions the project grants ([Permissions and safety](../mcp/permissions.md)).

**Dangerous** commands write outside the project or load code. MCP callers cannot run them unless the project allows it.

## Entity ids

Entity ids in JSON are 64-bit integers that contain an index and a generation. A deleted entity's id is never given to another entity; undoing the deletion brings the entity back with its id.

## Built-in commands

The table is generated from the engine's command registry (`zovex commands`).

<!-- generated:commands:begin -->
| Command | Permission | Dangerous | Description |
|---|---|---|---|
| `engine_info` | read |  | Engine version, compiled and running modules, project, scene, play state and hardware. |
| `project_info` | read |  | The open project's settings and validation problems. |
| `project_create` | project.write | yes | Creates a new project directory from a template (writes outside the open project, so it is a dangerous command). |
| `project_validate` | read |  | Checks the project file, main scene and scripts; returns problems. |
| `project_set` | project.write |  | Changes a project setting: name, main_scene, backend (auto\|dx12\|vulkan), vsync, window_title, window_width, window_height, language (zovexscript\|rust\|mixed; also enables the modules it needs, takes effect when the project is reopened). |
| `native_add` | project.write |  | Adds native Rust code to the open project: creates native/ (Cargo project, an example behaviour, the SDK copy), sets the language to mixed (ZovexScript projects) and enables zovex.native. Scenes and scripts are kept; an existing native/ folder is never overwritten. Nothing is built or loaded: building needs the user's trust decision, and native code is not sandboxed. |
| `module_list` | read |  | All registered modules with state, dependencies and whether the project enables them. |
| `module_set_enabled` | project.write |  | Enables or disables an optional module in the project (takes effect when the project is reopened). |
| `scene_info` | read |  | Open scene: name, path, unsaved changes and the entity list. |
| `scene_new` | scene.write |  | Replaces the open scene with an empty one. |
| `scene_load` | scene.write |  | Opens a scene file from the project. |
| `scene_save` | project.write |  | Saves the open scene (to its current path or the given one). |
| `entity_create` | scene.write |  | Creates an entity with a Name and Transform, optionally parented, positioned and with extra components. |
| `entity_delete` | scene.write |  | Deletes an entity and its children. |
| `entity_get` | read |  | All components (with field values) of an entity, plus its running script state. |
| `entity_find` | read |  | Entities whose name contains the text (case-insensitive). |
| `entity_rename` | scene.write |  | Renames an entity. |
| `entity_set_parent` | scene.write |  | Re-parents an entity (parent -1 makes it a root). Cycles are rejected. |
| `entity_duplicate` | scene.write |  | Duplicates an entity with its children. |
| `component_types` | read |  | Every registered component type with its fields, types and JSON schemas. |
| `component_add` | scene.write |  | Adds a component (default values, then the given fields). |
| `component_remove` | scene.write |  | Removes a component from an entity. |
| `component_set` | scene.write |  | Sets fields of a component, e.g. {"id": 3, "component": "Transform", "fields": {"position": [0, 2, 0]}}. |
| `undo` | scene.write |  | Undoes the last scene edit. |
| `redo` | scene.write |  | Redoes the last undone scene edit. |
| `undo_history` | read |  | The undo and redo steps (oldest undo step first, next redo step last): label, caller and how many entities each changed. |
| `selection_set` | editor |  | Sets the editor selection. |
| `selection_get` | read |  | The editor selection. |
| `play_start` | editor |  | Enters play mode (scripts and physics run; the scene is restored on stop). |
| `play_pause` | editor |  | Pauses or resumes play mode. |
| `play_stop` | editor |  | Leaves play mode and restores the edited scene. |
| `play_step` | editor |  | Simulates frames (works without a window): enters play mode if needed, runs `frames` updates of `dt` seconds. |
| `game_test` | editor |  | Runs the scene in play mode for N frames, evaluates assertions on component fields, then restores the scene. Assertion: {"entity": "Name", "component": "Transform", "field": "position", "op": "changed\|eq\|gt\|lt", "value": ...}. |
| `profiler_get` | read |  | Frame timing summary (avg/min/max/p95/p99 ms, FPS, GPU ms) and the latest frame's CPU scopes, counters and GPU passes. Unmeasured values are null. |
| `log_tail` | read |  | Recent engine log lines. |
| `asset_list` | read |  | Project files by kind (texture, mesh, scene, script, shader, ...). |
| `asset_read_text` | read |  | Reads a text file inside the project (max 1 MiB). |
| `asset_write_text` | project.write |  | Writes a text file inside the project. Allowed extensions: zescript, hlsl, hlsli, zxscene, zxmat, json, md, txt, obj. |
| `asset_delete` | project.write | yes | Deletes a file inside the project. |
| `folder_create` | project.write |  | Creates a folder inside the project. |
| `plugin_list` | read |  | Loaded plugins and plugins discovered in the project's plugins folder. |
| `plugin_load` | project.write | yes | Loads a plugin from the project's plugins folder (native plugins run unsandboxed code). |
| `plugin_unload` | project.write |  | Unloads a plugin and removes its commands. |
| `resources_info` | read |  | Adaptive Resource Manager: active profile, budgets derived from the measured hardware, current usage (heap, working set, GPU memory). Unmeasurable values are reported as unavailable. |
| `resources_set_profile` | project.write |  | Sets the resource profile (minimum, balanced, quality, maximum, battery_saver, server, custom, adaptive), applies it now and saves it in the project. |
| `screenshot` | read |  | Renders the scene camera's view offscreen (or with the attached renderer) and returns it as a PNG image; optionally saves it under .zovex/screenshots. |
| `render_info` | read |  | GPU, backend, driver, queried features (ray tracing, mesh shaders, ...), memory and last-frame statistics. |
| `shader_compile` | build |  | Compiles an HLSL file in the project with the official DXC compiler to DXIL and/or SPIR-V. |
| `script_create` | project.write |  | Creates a .zescript file (from `source`, or a commented template with a component and on_update). |
| `script_compile` | build |  | Compiles a script file or source text and returns diagnostics (file:line:col), functions and component fields. |
| `script_list` | read |  | Scripts in the project with their compile status. |
| `script_errors` | read |  | Recent script compile and runtime errors (with locations). |
| `script_api` | read |  | Host functions and components available to scripts. |
| `physics_info` | read |  | Gravity, step count and the contacts of the last physics step. |
| `physics_set_gravity` | editor |  | Sets the gravity vector. |
| `native_status` | read |  | Native Rust code: language, SDK and ABI versions, toolchain, module state (loaded, not_built, untrusted, no_native_code), artifact hash and trust, behaviours and their fields, instances, errors and callback timings. Native code is not sandboxed. |
| `native_reload` | project.write | yes | Loads the project's built native module again (edit mode only). The library must be trusted on this machine; it loads code, so it is a dangerous command. On failure the loaded module stays. |
| `native_build` | build | yes | Builds native/ with cargo (release) and, in edit mode, loads the result. Only for projects whose builds the user trusts on this machine (editor or `zovex native trust --builds`; MCP cannot grant it). Building runs the project's code, so it is a dangerous command. A failed build keeps the loaded module. |
| `build_runtimes` | read |  | Lists the precompiled game runtimes the build can use (catalog folders, configurations, verification status). |
| `build_report` | read |  | The report of the project's last game build: stages with status, time and messages, output, cache statistics. |
| `build_plan` | read |  | What a game build would pack: assets reached from the startup scene and build.include, native modules, unused files, problems. |
| `build_inspect` | read |  | A game build inside the project: its build.json and the result of checking every file against it and its package (what `zovex package verify` does). Builds outside the project can be checked with the CLI only. |
| `build_cache_info` | read |  | Size and entry count of the project's build cache (.zovex/build-cache). |
| `build_cache_clear` | project.write |  | Deletes the project's build cache (.zovex/build-cache) and nothing else. |
| `game_build` | build | yes | Builds the standalone game from a precompiled runtime (no engine source needed). Native code is built only when the user trusts the project's builds. |
<!-- generated:commands:end -->
