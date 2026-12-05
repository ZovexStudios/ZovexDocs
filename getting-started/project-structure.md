# Project structure

> **Available since:** 0.1.0 · **Platforms:** Windows x64

```
MyGame\
  project.zxproject     project settings (JSON)
  scenes\main.zxscene   scenes (JSON)
  scripts\*.zescript    ZovexScript files
  assets\               textures (PNG) and meshes (OBJ)
  plugins\<id>\         plugins (see Plugins)
  tests\*.zxtest        game tests (see Test specs)
  .zovex\               engine-managed: audit log, live-editor bridge file
```

## `project.zxproject`

```json
{
  "format": "zovex.project",
  "version": 1,
  "name": "MyGame",
  "engine": "^0.1.0",
  "main_scene": "scenes/main.zxscene",
  "modules": ["zovex.render", "zovex.script", "zovex.physics"],
  "window": { "title": "MyGame", "width": 1280, "height": 720 },
  "render": { "backend": "auto", "vsync": true },
  "mcp": { "allow_dangerous": false, "permissions": ["read", "scene.write", "project.write", "editor", "build"] }
}
```

| Key | Meaning |
|---|---|
| `format`, `version` | File format marker; version 1 since 0.1.0 |
| `engine` | Engine version requirement, e.g. `^0.1.0` |
| `modules` | Optional engine modules: `zovex.render`, `zovex.script`, `zovex.physics`. A game build links only these. Unknown ids are reported by `zovex validate`. |
| `render.backend` | `auto`, `dx12` or `vulkan` |
| `resources` | Optional: the [resource profile](../resources/profiles.md), e.g. `{"profile": "balanced"}` |
| `mcp` | What MCP clients may do ([Permissions and safety](../mcp/permissions.md)) |

Change settings in the editor's **Project** tab or with the `project_set` command; both validate the value.

## The `.zovex` folder

- `.zovex\audit.log` records every engine command: caller, command, result.
- `.zovex\editor.json` exists while the editor is open (see [Live editor bridge](../mcp/live-editor.md)).

Asset commands cannot write or delete anything in `.zovex\` or the project file.
