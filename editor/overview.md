# Editor overview

> **Available since:** 0.1.0 (this interface since 0.1.4) · **Platforms:** Windows x64 · D3D12 and Vulkan

```powershell
zovex_editor.exe [project_dir] [--backend auto|dx12|vulkan] [--prefs <file>]
```

Without a project, the editor opens the [Hub start screen](start-screen.md). The interface is drawn by the engine itself, on Direct3D 12 or Vulkan, in English or Turkish ([Preferences](preferences.md)).

## The window

| Part | What it does |
|---|---|
| Title bar | The menus, the project and its scene (`*`: unsaved changes) and the window buttons |
| Toolbar | New, open and save scene; undo and redo; the tools; the axes (**Global** or **Local**); snapping and its step; **Play**, **Pause** and **Stop**; the game's graphics backend; the [resource profile](../resources/profiles.md); the frame rate |
| [Scene view and Game view](#scene-view-and-game-view) | Two tabs in the middle: the scene through the editor's camera, and the game through its own |
| [Panels](#panels) | Hierarchy, Inspector, Assets, Console, Script, Profiler, MCP and Project, as tabs around the view |
| Status bar | Edit or play mode, whether the running game [paused itself or changed its speed](../gameplay/time.md) (since 0.2.0), and the last message; entities, assets, video memory, memory and MCP clients |

Menu items and tooltips show their shortcuts. On a screen that is too small for 1600 × 900, the window starts maximized.

## Scene view and Game view

The **Scene view** shows the scene through the editor's camera ([Viewport navigation](viewport-navigation.md)).

- **Tools:** Select (Q), Move (W), Rotate (E) and Scale (R). Every tool selects; the last three show handles at the selection. Handles follow the axes of the world (**Global**) or of the entity (**Local**).
- **Snapping** uses the step chosen in the toolbar for movements, 15° for rotations and 0.25 for sizes.
- The selection has an outline. Cameras, lights and sounds have icons that can be clicked. Selected sounds with a place in the world show their distances (since 0.1.8). A selected tile map shows its walls, and a selected particle emitter runs (since 0.1.9).
- **Buttons over the view:** 3D or 2D camera, markers of cameras, lights (with the cone of spot lights) and sounds, hidden entities, **Lit** or **Unlit**, grid, handles, and the axes as the camera sees them. A click on an end of the axes looks along that axis.

The **Game view** shows what the scene's active camera shows, as in a built game, in the free size or as 16:9, 16:10, 21:9, 4:3, 1:1 or 9:16. **Play** opens it ([Play mode](play-mode.md)). While nothing runs, the interface of the game is made there: a click selects an element, dragging moves it, and handles resize it (since 0.1.8, [Game UI](../gameplay/game-ui.md#making-it-in-the-editor)).

**F11** gives the view in front the room of all panels, and brings them back.

## Panels

| Panel | What it does |
|---|---|
| Hierarchy | The entities of the scene as a tree: rename with a double-click, drag rows to change parents, right-click for a menu. The search finds names or, with `t:Type`, components. The **eye** of a row leaves the entity and everything below it out of the Scene view; this is not saved and does not affect the game |
| Inspector | A card for each component of the selection. Numbers and vectors are drag fields (double-click to type), colors have a swatch and a hex field, asset fields have a picker and a preview. The **…** of a component has Reset, Copy values, Paste values and Remove. A `NativeBehaviour` shows a list of the module's behaviours and editors for the behaviour's fields. An instance of a [prefab](../gameplay/prefabs.md#in-the-editor) has the card **Prefab** with its changes |
| Assets | The folders as a tree and the files as previews or as a list ([Assets](#assets)) |
| Console | Engine log with a level filter, and a command line that runs any engine command, e.g. `entity_find {"name": "Player"}` |
| Script | ZovexScript editor with a tab for each open file. It checks the code while you type, and has undo and redo of its own |
| Animation | The clips of the selected `Animator` on a timeline, seen in the Scene view without changing the scene, and [state machines](../gameplay/animation.md#state-machines) as a graph (since 0.1.9) |
| Sprites | A [sprite sheet](../gameplay/2d.md#sprite-sheets) with its slices and animations, and the brushes for [tile maps](../gameplay/2d.md#tile-maps) (since 0.1.9) |
| Profiler | A bar for each of the last frames, GPU time, draw calls, GPU and upscaler status, memory by what it is for, resource report. **Record** keeps frames with a timeline of every thread and of the graphics card, and compares two recordings (since 0.2.0, [Recordings](../resources/profiler.md#recordings)) |
| MCP | Live bridge port, connected clients, MCP permissions and the latest audit records |
| Project | Settings, Input ([Input actions](../gameplay/input.md#setting-up-actions)), Audio (the buses with their volumes and levels, since 0.1.8, [Audio](../gameplay/audio.md#buses)), Modules, Plugins, Native ([Rust native code](../programming/rust.md)), Shaders and Build ([Game builds](#game-builds)) |

### Moving panels

- **Drag a tab** to one of the five areas around the view: the two parts of the left and of the right column, and the bottom. Guides and a preview show where it goes. Its menu (right-click) moves it too.
- **Close** a panel with the × on its tab. The **Window** menu brings it back.
- **Drag the gaps** between the panels to change their sizes.
- **Window → Save layout…** keeps the arrangement under a name; **Reset layout** brings back the default.

## Selecting and editing

- **Click** selects one entity; **Ctrl+click** adds it or takes it out; **Shift+click** in the hierarchy selects a range; **Ctrl+A** selects everything. Dragging on empty space in the Scene view selects what is inside the box.
- With **several entities** selected, the handles, Duplicate, Delete and dragging act on all of them. The inspector shows the components they share, shows "—" for values that differ, and changes all of them.
- Every action is **one undo step**, named in the Edit menu (**Undo Move**).
- **Unsaved changes** are never dropped without a question: a new scene, another scene, closing a script and closing the editor ask first.

## Assets

- **Select** a file to see its preview, kind and size; double-click opens scenes, text files and folders. The search goes over every folder.
- The **+** and the **Assets** menu create a script, a scene file, a material (since 0.1.7) or a folder. An existing file is never replaced.
- **Rename or move…** (since 0.1.7) moves a file or a folder, and so does dragging a file onto a folder. Scenes, prefabs, material files, the scripts that name it by its path and the project's main scene follow. A file keeps its extension; the project file, hidden files and folders, `native\` and `plugins\` are not moved.
- **Material files** (since 0.1.7) show their fields when selected: colors, numbers, maps (pick an image or drag one onto them), the alpha mode and the switches. Each change is saved to the file ([Material files](../rendering/materials-and-models.md#material-files)).
- **glTF models** (since 0.1.7) are placed by dragging them into the Scene view. The first time, the model is imported: its materials, images and a prefab are written next to it ([Importing a model](../rendering/materials-and-models.md#importing-a-model)). Its details have **Place in the scene** and **Import again**.
- **Sounds** (since 0.1.8) show their length, sample rate and channels, with **Play** and **Stop**.
- **Images** have **Make a sprite sheet** in their details (since 0.1.9).
- **Drag** an image, a mesh, a sound or a font onto an asset field of the inspector, a mesh into the Scene view (a new entity on the ground), a sound there (an entity that plays it from that place), an image or a sprite sheet there (a sprite, since 0.1.9), or a script onto an entity in the hierarchy. A [prefab](../gameplay/prefabs.md) goes into the Scene view or the hierarchy, and an entity dragged from the hierarchy onto the Assets panel becomes one.
- Previews exist for PNG and JPEG images, OBJ meshes, glTF models, material files (their base color), WAV sounds and fonts.

## Game builds

**Project → Build** makes standalone games from the release's precompiled runtimes ([Building a game](../building/game-builds.md)):

- **Build the game**, **Build and run**, **Clean build** and **Cancel build**; **Run the built game** and **Check runtimes**;
- configuration (Debug, Development, Test, Shipping), graphics backend and output folder;
- **Use the build cache** and **Also pack the script sources**;
- the selected runtime with its verification, the enabled modules, the target platform, the startup scene and the native code status;
- the stages of the last build, with status, time and messages.

The build runs as a separate process, so the editor stays responsive, and a notification says when it is done. **Cancel build** stops it and keeps the previous build.

The Native section has **Add Rust code to this project** for ZovexScript projects ([Rust native code](../programming/rust.md#getting-started)).

## Shortcuts

These are the defaults; they can be changed in the [Preferences](preferences.md#shortcuts).

| Key | Action |
|---|---|
| Ctrl+Shift+P | Command palette: every command, the saved layouts and the project's scenes and text files, narrowed while typing |
| Ctrl+P | Play / stop |
| F11 | Maximize the view |
| Q / W / E / R | Select, move, rotate, scale (mouse over the Scene view) |
| F | Focus the selection |
| Ctrl+S | Save the scene and the open scripts |
| Ctrl+Z / Ctrl+Y | Undo / redo (in the Script panel: of its text) |
| Ctrl+D | Duplicate |
| Ctrl+A | Select every entity |
| Del | Delete the selection |
| Ctrl+W | Close the script in front |
| F10 | Menu bar |

Menus, lists, fields and dialogs work without the mouse: Tab and the arrow keys move, Enter or Space presses, Escape closes.

## How edits are recorded

Every change made in the editor is an engine command, just like a CLI or MCP call. It is validated, can be undone and is written to the project's audit log. The history keeps at most 256 steps. Undo gives entities back the ids they had.

## Limitations

- The Scene view and the Game view are tabs; they are not shown side by side.
- Panels stay in the main window; they cannot float.
- Moving a file and changing a material file are not undo steps.
- The settings over the Scene view, the tool and the hidden entities are not kept when the editor closes.
- The script editor has no text selection and no search.
- There is no support for screen readers.
