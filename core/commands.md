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

**Dangerous** commands write outside the project, delete files or load code. MCP callers cannot run them unless the project allows it.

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
| `project_upgrade` | project.write |  | Takes a project of an older engine over to this one: the engine it asks for, and the SDK copy of its Rust code (which then has to be built again). The files that change are copied to .zovex/backup/ first, and one that cannot be written leaves everything as it was. A project that this engine takes as it is stays untouched; one of a newer engine is refused. |
| `native_sdk_update` | project.write |  | Replaces the SDK copy of the project's Rust code (native/sdk/) with the one of this engine. The old files are kept in .zovex/backup/, and files that were changed by hand are named. It builds nothing: build the Rust code again afterwards. A copy of a newer engine stays. |
| `native_add` | project.write |  | Adds native Rust code to the open project: creates native/ (Cargo project, an example behaviour, the SDK copy), sets the language to mixed (ZovexScript projects) and enables zovex.native. Scenes and scripts are kept; an existing native/ folder is never overwritten. Nothing is built or loaded: building needs the user's trust decision, and native code is not sandboxed. |
| `module_list` | read |  | All registered modules with state, dependencies and whether the project enables them. |
| `module_set_enabled` | project.write |  | Enables or disables an optional module in the project (takes effect when the project is reopened). |
| `scene_info` | read |  | Open scene: name, path, unsaved changes and the entity list. |
| `scene_new` | scene.write |  | Replaces the open scene with an empty one. |
| `scene_load` | scene.write |  | Opens a scene file from the project. |
| `scene_save` | project.write |  | Saves the open scene (to its current path or the given one). |
| `entity_create` | scene.write |  | Creates an entity with a Name and Transform, optionally parented, positioned and with extra components. Canvases and elements of the game's interface (UiCanvas, UiElement) get no Transform. |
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
| `game_time` | editor |  | Pause and speed of the running game, as its own code sets them (`time.pause`, `time.set_speed`). Scripts, behaviours and sounds with `when_paused` go on in a pause, and the interface works. |
| `play_stop` | editor |  | Leaves play mode and restores the edited scene. |
| `profiler_get` | read |  | Frame timing summary (avg/min/max/p95/p99 ms, FPS, GPU ms) and the latest frame's CPU scopes, counters and GPU passes. Unmeasured values are null. |
| `log_tail` | read |  | Recent engine log lines. |
| `asset_list` | read |  | Project files by kind (texture, mesh, scene, script, shader, ...). |
| `asset_read_text` | read |  | Reads a text file inside the project (max 1 MiB). |
| `asset_write_text` | project.write |  | Writes a text file inside the project. Allowed extensions: zescript, hlsl, hlsli, zxscene, zxprefab, zxmat, json, md, txt, obj. |
| `asset_delete` | project.write | yes | Deletes a file inside the project. |
| `folder_create` | project.write |  | Creates a folder inside the project. |
| `plugin_list` | read |  | Loaded plugins and plugins discovered in the project's plugins folder. |
| `plugin_load` | project.write | yes | Loads a plugin from the project's plugins folder (native plugins run unsandboxed code). |
| `plugin_unload` | project.write |  | Unloads a plugin and removes its commands. |
| `resources_info` | read |  | Adaptive Resource Manager: active profile, budgets derived from the measured hardware, current usage (heap, working set, GPU memory). Unmeasurable values are reported as unavailable. |
| `resources_set_profile` | project.write |  | Sets the resource profile (minimum, balanced, quality, maximum, battery_saver, server, custom, adaptive), applies it now and saves it in the project. |
| `prefab_create` | project.write |  | Saves an entity with everything below it as a prefab file and makes the entity its first instance. The place of the entity does not go into the prefab. Undo takes the link back, not the file. |
| `prefab_instantiate` | scene.write |  | Places a prefab in the scene. The instance follows its file: when the prefab changes, everything changes that was not changed in the instance. |
| `prefab_info` | read |  | An instance (`id`): its prefab, what it changes and which entities were added below it. Or a prefab file (`path`): its entities and its instances in the scene. Place, rotation, parent and name of an instance are always its own and are no changes. |
| `prefab_apply` | project.write |  | Writes the changes of an instance, with the entities added below it, into its prefab file. The other instances in the scene follow and keep their own changes. Undo puts the scene back, not the file. |
| `prefab_revert` | scene.write |  | Puts changes of an instance back to what the prefab has. Entities added below it stay. |
| `prefab_unpack` | scene.write |  | Makes an instance ordinary entities that no longer follow the prefab. |
| `play_scene` | editor |  | Goes on in another scene from the next frame, as scene.load does in scripts (play mode only). Leaving play mode brings the edited scene back. |
| `message_send` | editor |  | Sends a message to the gameplay code of one entity or of all (play mode only). It arrives in on_message(name, value, from) in the next frame, with an invalid sender. |
| `input_actions` | read |  | The input actions of the project with their controls, and their values in play mode. Scripts read them with input.action(name). |
| `input_action_set` | project.write |  | Adds an input action or replaces its controls. A control is a key (W, Space, Left, F1), Mouse:Left\|Right\|Middle, a gamepad button (Pad:A, B, X, Y, LeftShoulder, RightShoulder, Back, Start, LeftStick, RightStick, DPadUp, DPadDown, DPadLeft, DPadRight) or axis (Pad:LeftX, LeftY, RightX, RightY, LeftTrigger, RightTrigger); a - in front turns it around. |
| `input_action_remove` | project.write |  | Removes an input action from the project. |
| `save_list` | read |  | The saved games of this project (slots that save.write wrote) and, in play mode, the values the game keeps now. |
| `save_delete` | project.write | yes | Deletes a saved game of this project (cannot be undone, so it is a dangerous command). |
| `animation_get` | read |  | The state machine in a .zxanim file: parameters, the start state, states with their clips, and transitions. |
| `animation_set` | project.write |  | Writes a whole state machine file (.zxanim), new or in place of the old one; animators that use it start again. `document` is what animation_get returns: {"parameters": [{"name", "type": float \| bool \| trigger, "value"}], "start", "states": [{"name", "clips": [{"clip": "models/hero.glb#Run", "at"}], "parameter" (blends the clips by their "at"), "speed", "loop"}], "transitions": [{"from" (empty: any state), "to", "when": [{"parameter", "above" \| "below" \| "is"}], "at_end", "fade"}]}. Clips that do not exist are reported as warnings. |
| `animation_clips` | read |  | The clips of a glTF model or the animations of a sprite sheet, with their lengths in seconds and the paths to use for them. |
| `animator_info` | read |  | What an Animator can play (states of its controller, or clips of its file) and the parameters of the controller; in play mode also what it plays and the present values. |
| `animator_play` | editor |  | Play mode only: an Animator goes to a state of its controller or plays a clip. An empty name stops it. |
| `animator_set` | editor |  | Play mode only: sets a parameter of an Animator's controller. A number for a float, true or false for a bool; a trigger needs no value. |
| `animator_preview` | editor |  | Edit mode only: pictures (also `screenshot`) show an Animator at a time of a state or clip. The scene itself is not changed. Without a clip the preview ends. |
| `sheet_get` | read |  | A sprite sheet (.zxsheet): its picture, its slices (rect: left, top, width, height in pixels; solid ones are walls in tile maps) and its animations. |
| `sheet_set` | project.write |  | Writes a whole sprite sheet file (.zxsheet), new or in place of the old one. `document` is what sheet_get returns: {"texture", "slices": [{"name", "rect", "solid"}], "animations": [{"name", "frames": [slice names], "fps", "loop"}]}. A slice is used as sheet.zxsheet#name. |
| `sheet_slice` | project.write |  | Cuts a picture into equal cells: the slices of a new sprite sheet, or of an old one, whose slices are replaced (those that keep their name stay solid). Cells without a visible pixel are left out. |
| `tilemap_get` | read |  | The tiles of a Tilemap: how many, their bounds [first column, first row, last column, last row], and those in `rect` (default: all) as [x, y, name], at most 65536. |
| `tilemap_paint` | scene.write |  | Puts a slice of the map's sprite sheet into cells; an empty tile clears them. The cells are a list, a rectangle, or the area of equal tiles around a cell; at most 65536 in one call. |
| `particles_emit` | editor |  | Play mode only: a ParticleEmitter sends out particles at once (0 only counts). Returns how many it has. |
| `profile_record` | project.write |  | Records when each part of the next frames runs, on every thread and on the graphics card, into .zovex/profiles/&lt;name>.zxprofile. It ends by itself after `frames` frames; with `stop` it ends now. With `over_ms` only frames that took longer are kept (and counted for `frames`), to catch rare slow ones. |
| `profile_list` | read |  | The recordings of this project (profile_record). |
| `profile_show` | read |  | What a recording says: the average frame, and the slowest frames with what each did longer than the average one. `ms` of a part is its own time, without the parts inside it; those of the main thread add up to the frame. |
| `profile_compare` | read |  | What an average frame needs in two recordings, what changed most first: milliseconds and calls per frame in [a, b]. |
| `profile_delete` | project.write | yes | Deletes a recording of this project (cannot be undone, so it is a dangerous command). |
| `play_step` | editor |  | Simulates frames (works without a window): enters play mode if needed, runs `frames` updates of `dt` seconds while the player does what `input` says. What is down stays down in later calls, until it goes up or play mode ends. |
| `game_test` | editor |  | Runs the scene in play mode for N frames while the player does what `input` says, evaluates assertions, then restores the scene. It starts without saved games and leaves those of the project alone. Assertions: {"entity": "Name", "component": "Transform", "field": "position", "op": "changed\|eq\|gt\|lt", "value": ...} for a field, {"saved": "key", "op": ..., "value": ...} for a value that the game keeps, {"scene": "scenes/two.zxscene"} for the scene that runs at the end. |
| `model_import` | project.write |  | Imports a glTF model (.gltf or .glb) of the project: a material file (.zxmat) per material, the images inside the model as files, and a prefab of its node tree next to the model whose meshes point into it (model.glb#mesh.primitive). A model with a skeleton or animations gets an Animator with its first clip (model.glb#Walk). Refuses to replace files unless `overwrite` is set. |
| `material_create` | project.write |  | Writes a new material file (.zxmat), with `values` for the fields to set (see material_get). |
| `material_get` | read |  | The fields of a material file, with the kind of each: color [r, g, b, a] in sRGB, a number with its range, a texture path (PNG or JPEG of the project, or "") with its role, true/false, or the alpha mode (opaque, mask, blend). |
| `material_set` | project.write |  | Changes fields of a material file. Meshes using it change at once. |
| `asset_move` | project.write |  | Moves or renames a file or folder of the project, and updates what refers to it: scenes, prefabs, materials, sprite sheets, state machines, the open scene, the startup scene, and script strings that are exactly the path. Patterns of build.include and build.exclude are not changed. Undo does not move it back. |
| `screenshot` | read |  | Renders the scene camera's view with the game's interface, offscreen (or with the attached renderer), and returns it as a PNG image; optionally saves it under .zovex/screenshots. `warnings` names what could not be drawn. |
| `render_info` | read |  | GPU, backend, driver, queried features (ray tracing, mesh shaders, ...), memory and last-frame statistics. |
| `shader_compile` | build |  | Compiles an HLSL file in the project with the official DXC compiler to DXIL and/or SPIR-V. |
| `script_create` | project.write |  | Creates a .zescript file (from `source`, or a commented template with a component and on_update). |
| `script_compile` | build |  | Compiles a script file or source text and returns diagnostics (file:line:col), functions and component fields. |
| `script_list` | read |  | Scripts in the project with their compile status. |
| `script_errors` | read |  | Recent script compile and runtime errors (with locations). |
| `script_api` | read |  | Host functions and components available to scripts. |
| `physics_info` | read |  | Gravity, step count and the contacts of the last physics step. |
| `physics_raycast` | read |  | The first collider (not a trigger) that a ray hits: entity, point, normal and distance. A ray does not hit a collider it starts in. |
| `physics_overlap` | read |  | Entities whose colliders (not triggers) overlap a sphere (radius) or a box along the world axes (half_extents). |
| `physics_set_gravity` | editor |  | Sets the gravity vector. |
| `audio_info` | read |  | The buses of the project with their volumes (volume_now is what gameplay code made of it) and their highest level since the last call (above 1 is turned down), the number of sounds playing, the entities whose AudioSource plays, and why nothing is heard, if so. |
| `audio_bus_set` | project.write |  | Adds a bus to the project or sets its volume. Sounds on a bus share its volume, and all buses go through Master. |
| `audio_bus_remove` | project.write |  | Removes a bus from the project (not Master). An AudioSource that names it plays on Master. |
| `audio_preview` | editor |  | Plays a .wav file of the project through the speakers, outside the game and in place of the one before. Without a path it only ends that one. Only the editor plays sound: elsewhere 'problem' says so. |
| `ui_layout` | read |  | Where the visible elements of the game's interface are: [x, y, width, height] in pixels from the top left corner, in the order they are drawn in. Without width and height for the picture that was drawn last (before one: the window of the project). |
| `ui_press` | editor |  | Presses a button of the game's interface as the player does (play mode only): its message arrives in the next frame. |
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
