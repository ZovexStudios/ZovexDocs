# Editor overview

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · D3D12 and Vulkan

```powershell
zovex_editor.exe [project_dir] [--backend auto|dx12|vulkan] [--prefs <file>]
```

Without a project, the editor opens the [Hub start screen](start-screen.md). The editor UI is drawn by the engine itself, on Direct3D 12 or Vulkan.

## Layout

| Area | What it does |
|---|---|
| Menu bar | **File** (new scene, save, reload, open folder, exit), **Edit** (undo/redo, duplicate, delete, snap, [Preferences](preferences.md)), **Entity** (create empty, cube, sphere, plane, cylinder, sprite, point light, camera), **View** (focus, 2D/3D, reset camera), **Window** |
| Toolbar | Move / Rotate / Scale gizmo, snap, 2D/3D camera, ▶ Play / ⏸ Pause / ■ Stop, resource profile |
| Hierarchy | Entity tree with drag-to-reparent, rename and a context menu |
| Scene view | The scene with the editor camera ([Viewport navigation](viewport-navigation.md)), picking and gizmos |
| Inspector | Every component of the selected entity, built from component reflection. Numbers and vectors are drag fields (double-click to type); one drag is one undo step. A `NativeBehaviour` shows a list of the module's behaviours and editors for the behaviour's fields |
| Bottom tabs | Assets, Console, Script, Profiler, MCP, Project |

## Bottom tabs

| Tab | What it does |
|---|---|
| Assets | Project files with a filter; New Script / Scene / Folder; double-click opens scenes and text files |
| Console | Engine log with a level filter, and a command line that runs any engine command, e.g. `entity_find {"name": "Player"}` |
| Script | ZovexScript editor that checks the code while you type and highlights errors |
| Profiler | Frame-time graph, GPU time, draw calls, GPU and upscaler status, resource report |
| MCP | Live bridge port, connected clients, MCP permissions and the latest audit records |
| Project | Settings, Modules, Plugins, Native ([Rust native code](../programming/rust.md)), Shaders and Build ([Game builds](../building/game-builds.md)) |

## Gizmos and shortcuts

| Key | Action |
|---|---|
| W / E / R | Move / Rotate / Scale gizmo (not while the right mouse button is held) |
| F | Focus the selection |
| Ctrl+S | Save the scene and the open script |
| Ctrl+Z / Ctrl+Y | Undo / redo |
| Ctrl+D | Duplicate |
| Del | Delete the selection |

Snap uses 0.5-unit, 15° and 0.25× steps.

## How edits are recorded

Every change made in the editor is an engine command, just like a CLI or MCP call. It is validated, can be undone (64 levels) and is written to the project's audit log.

## Limitations

- Single selection only, no docking, no asset thumbnails.
- No undo inside the script editor text.
