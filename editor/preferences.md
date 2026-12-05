# Preferences

> **Available since:** 0.1.1 · **Platforms:** Windows x64

**Edit → Preferences** holds settings that belong to you, not to a project. They are never written into a project, so a shared project does not change anyone's editor.

## General

| Setting | Default |
|---|---|
| Snap enabled when the editor starts | Off |

The General section also shows where the preferences file is stored.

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

**Reset to Defaults** restores the Viewport settings. Settings take effect immediately and are saved when you click **Close**.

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
  }
}
```

`zovex_editor.exe --prefs <file>` uses another file, for example for tests.
