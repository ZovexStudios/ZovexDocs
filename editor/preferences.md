# Preferences

> **Available since:** 0.1.1 · **Platforms:** Windows x64

**Edit → Preferences**, the gear in the toolbar, or **Preferences** on the [Hub start screen](start-screen.md) holds settings that belong to you, not to a project. They are never written into a project, so a shared project does not change anyone's editor. Every change applies and is saved at once.

## General

| Setting | Default |
|---|---|
| Turn snapping on when the editor starts | Off |

The General section also shows where the preferences file is stored.

## Appearance

Since 0.1.4:

| Setting | Default | Choices |
|---|---|---|
| Language | The Windows display language: Turkish, otherwise English | English, Türkçe |
| Theme | Dark | Dark, Light, High contrast |
| Interface scale | The Windows setting of the monitor the window is on | 80–250% |

Names of components, fields and commands and the engine's own messages are always in English, as in scripts and the CLI.

## Viewport

| Setting | Default | Range | Notes |
|---|---|---|---|
| Navigation Profile | Hybrid | Hybrid, Fly, Orbit | See [Viewport navigation](viewport-navigation.md) |
| Movement Speed | 5 | 0.1–500 | World units per second |
| Fast Multiplier | 4 | 1–20 | Applied while Shift is held |
| Mouse Sensitivity | 1 | 0.05–5 | Look speed |
| Orbit Sensitivity | 1 | 0.05–5 | 1 = the 0.1.0 orbit speed |
| Zoom Sensitivity | 1 | 0.05–5 | Wheel zoom speed |
| Camera Smoothing | 0 | 0–1 | 0 = start and stop instantly; 1 = about 0.25 s to reach full speed |
| Invert Y | Off | | Moving the mouse down looks up |

**Reset to defaults** restores the Viewport settings.

## Shortcuts

Since 0.1.4 every command of the menus, the tools and the play controls can have another shortcut. Click a shortcut, then press the new keys; Escape cancels, the × removes it, and **Reset all shortcuts** brings back the defaults.

- A shortcut is a key with or without Ctrl and Shift. Alt is not used, because Ctrl+Alt is AltGr on many keyboards.
- Keys that edit text or move the focus need Ctrl: Enter, Space, the arrow keys, Home, End, Page Up, Page Down, Backspace and F10. Tab and Escape cannot be shortcuts.
- A shortcut belongs to one command. Given to another, it is taken from the first.

## The preferences file

| Item | Value |
|---|---|
| Location | `%LOCALAPPDATA%\ZovexEngine\editor_preferences.json` |
| Format | JSON with `"format": "zovex.editor.preferences"` and `"version": 1` |
| Saving | Atomic: written to a temporary file, then renamed over the old one |
| Invalid file | Renamed to `editor_preferences.json.corrupt` and kept; the editor starts with the defaults and logs the reason |
| Invalid values | A missing or wrongly typed value uses its default; numbers are clamped to the ranges above |

```json
{
  "format": "zovex.editor.preferences",
  "version": 1,
  "general": { "snap_on_start": false },
  "viewport": {
    "navigation_profile": "hybrid",
    "movement_speed": 5,
    "fast_multiplier": 4,
    "mouse_sensitivity": 1,
    "orbit_sensitivity": 1,
    "zoom_sensitivity": 1,
    "camera_smoothing": 0,
    "invert_y": false
  },
  "appearance": { "language": "system", "theme": "dark", "scale": "system" },
  "layouts": [],
  "shortcuts": {}
}
```

Since 0.1.4 the file also holds the appearance, the `layout` of the panels, the saved `layouts` and the changed `shortcuts`. Unknown panels, commands and keys are ignored. The version stays 1: 0.1.3 reads such a file, ignores the new keys and leaves them out when it saves a change of its own.

`zovex_editor.exe --prefs <file>` uses another file, for example for tests.
