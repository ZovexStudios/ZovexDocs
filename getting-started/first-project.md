# Your first project

> **Available since:** 0.1.0 · **Platforms:** Windows x64

## 1. Create a project

From the command line:

```powershell
zovex new C:\Games\MyGame --template 3d     # or 2d, or empty
```

Or start `zovex_editor.exe` without arguments. The [Hub start screen](../editor/start-screen.md) offers the same three templates.

| Template | What you get |
|---|---|
| `3d` | A camera, a sun light, a ground plane, a spinning cube (ZovexScript), a bouncing ball (physics), a point light and, since 0.1.7, an environment with a sky |
| `2d` | An orthographic camera, ground tiles and a player sprite that moves with the arrow keys, WASD or a gamepad in play mode (and patrols without input) |
| `empty` | A camera and a light |

## 2. Open it in the editor

```powershell
zovex_editor.exe C:\Games\MyGame
zovex_editor.exe C:\Games\MyGame --backend vulkan   # force a renderer: auto, dx12 or vulkan
```

## 3. Press Play

Click **▶** in the toolbar. The Game view opens, and scripts and physics start; **■** stops and restores the scene exactly as it was before Play. See [Play mode](../editor/play-mode.md).

## 4. Check the project from the command line

```powershell
zovex validate --project C:\Games\MyGame    # project file, scenes, scripts
zovex test --project C:\Games\MyGame        # play a few frames + tests\*.zxtest
zovex run --project C:\Games\MyGame         # play in a window
```

## Next steps

- [Project structure](project-structure.md)
- [Editor overview](../editor/overview.md) and [Viewport navigation](../editor/viewport-navigation.md)
- [ZovexScript](../zovexscript/overview.md)
- [Gameplay overview](../gameplay/overview.md)
