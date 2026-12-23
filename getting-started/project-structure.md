# Project structure

> **Available since:** 0.1.0 · **Platforms:** Windows x64

```
MyGame\
  project.zxproject     project settings (JSON)
  scenes\main.zxscene   scenes (JSON)
  prefabs\*.zxprefab    prefabs (JSON, since 0.1.5)
  scripts\*.zescript    ZovexScript files
  native\               Rust crate of a Rust or mixed project (see Rust native code)
  assets\               textures (PNG, JPEG), meshes (OBJ) and models (glTF)
  materials\*.zxmat     material files (JSON, since 0.1.7)
  sounds\*.wav          sounds (since 0.1.8); fonts (.ttf, .otf) can be in any folder too
  animations\*.zxanim   state machines (JSON, since 0.1.9)
  sprites\*.zxsheet     sprite sheets (JSON, since 0.1.9)
  plugins\<id>\         plugins (see Plugins)
  tests\*.zxtest        game tests (see Test specs)
  .zovex\               engine-managed: audit log, live-editor bridge file, verified native libraries,
                        saved games while the game runs from the project, converted textures
```

## `project.zxproject`

```json
{
  "format": "zovex.project",
  "version": 1,
  "name": "MyGame",
  "engine": "^0.2.0",
  "language": "zovexscript",
  "main_scene": "scenes/main.zxscene",
  "modules": ["zovex.render", "zovex.script", "zovex.physics", "zovex.audio", "zovex.ui"],
  "window": { "title": "MyGame", "width": 1280, "height": 720 },
  "render": { "backend": "auto", "vsync": true },
  "mcp": { "allow_dangerous": false, "permissions": ["read", "scene.write", "project.write", "editor", "build"] }
}
```

| Key | Meaning |
|---|---|
| `format`, `version` | File format marker; version 1 since 0.1.0 |
| `engine` | The engine the project was made for, e.g. `^0.2.0`. An older one is [taken over](upgrading.md) (since 0.2.0) |
| `language` | Since 0.1.2: `zovexscript` (default when missing), `rust` or `mixed` ([Choosing a language](../programming/overview.md)) |
| `modules` | Optional engine modules: `zovex.render`, `zovex.script`, `zovex.physics`, `zovex.native` (Rust code, since 0.1.2), `zovex.audio` and `zovex.ui` (sound and the interface of the game, since 0.1.8). A game runs only these; the precompiled runtime contains all of them ([Precompiled runtimes](../building/runtimes.md#modules-in-a-runtime)). Unknown ids are reported by `zovex validate`. |
| `render.backend` | `auto`, `dx12` or `vulkan` |
| `input` | Since 0.1.5, optional: the input actions with their controls ([Input actions and gamepads](../gameplay/input.md#setting-up-actions)) |
| `audio` | Since 0.1.8, optional: the buses with their volumes ([Audio](../gameplay/audio.md#buses)) |
| `build` | Since 0.1.3, optional: product name, version, publisher, `include` and `exclude` patterns for game builds ([Building a game](../building/game-builds.md#project-settings-for-builds)) |
| `resources` | Optional: the [resource profile](../resources/profiles.md), e.g. `{"profile": "balanced"}` |
| `mcp` | What MCP clients may do ([Permissions and safety](../mcp/permissions.md)) |

Change settings in the editor's **Project** tab or with the `project_set` command; both validate the value.

## The `.zovex` folder

- `.zovex\audit.log` records every engine command: caller, command, result.
- `.zovex\editor.json` exists while the editor is open (see [Live editor bridge](../mcp/live-editor.md)).
- `.zovex\native\` holds the verified copies of trusted native libraries, and `.zovex\native_build.log` the output of the last native build ([Native code trust](../programming/native-trust.md)).
- `.zovex\saves\` holds the [saved games](../gameplay/saved-games.md) of a game that runs from its project.
- `.zovex\profiles\` holds [recordings](../resources/profiler.md#recordings), `.zovex\crashes\` [crash reports](../resources/crash-reports.md), and `.zovex\backup\` the old files of a project that was [taken over](upgrading.md) (since 0.2.0).

Asset commands cannot write or delete anything in `.zovex\` or the project file.
