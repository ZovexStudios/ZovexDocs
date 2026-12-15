# Viewport navigation

> **Available since:** 0.1.1 · **Platforms:** Windows x64 · D3D12 and Vulkan

The camera of the Scene view has three profiles. Choose one in **Edit → Preferences → Viewport**.

| Input | Hybrid (default) | Fly | Orbit |
|---|---|---|---|
| Hold right mouse + move | Look around in place | Look around in place | Orbit the focus point |
| Right mouse held + W / A / S / D | Move forward / left / back / right | Same | — |
| Right mouse held + Q / E | Move down / up | Same | — |
| Shift while moving | Faster (× Fast Multiplier) | Same | — |
| Alt + left mouse | Orbit the focus point | — | — |
| Middle mouse | Pan | Pan | Pan |
| Left mouse with **Move the camera** (since 0.1.4) | Pan | Same | Same |
| Left mouse with **Turn the camera** (since 0.1.4) | Orbit the focus point | Same | Same |
| Wheel | Zoom toward the focus point | Same | Same |
| F | Focus the selection | Same | Same |

**Orbit** is the camera of 0.1.0, unchanged. **Hybrid** adds orbiting to Fly: press F on an object, then hold Alt and drag with the left mouse button to circle around it.

**Move the camera** and **Turn the camera** are buttons at the bottom left of the Scene view, for a mouse or a touchpad without a middle button.

## 2D scenes

In a 2D (orthographic) view, every profile works the same way:

- right or middle mouse pans;
- the wheel zooms;
- W/A/S/D do not move the camera.

## How it behaves

- **Starting a drag.** A camera drag starts only from a press inside the Scene view.
- **Keys.** Camera keys work only while the right mouse button is held. Otherwise Q/W/E/R switch the tool, and text fields, the inspector, the script editor and menus keep their keys. Starting a camera drag ends text editing, so WASD never types into a field.
- **Mouse capture.** While you look around (or orbit with Alt + left mouse), the cursor is hidden and held in place, so you can keep turning past the edge of the screen. The cursor comes back where it was when you release the button. The Orbit profile keeps the cursor visible, as in 0.1.0.
- **Focus loss.** Switching to another window stops the camera and releases the cursor. Keys that were held do nothing until you press the right mouse button again.
- **Play mode.** The Game view shows the camera of the game. The Scene view keeps the editor camera, also while the game plays (since 0.1.4).
- **Frame rate.** Movement speed is in world units per second and does not depend on the frame rate.
- **Limits.** The camera cannot pitch past about 89° up or down. The zoom distance is limited to 0.3–2000 units.

Speeds, sensitivities, smoothing and Invert Y are set in [Preferences](preferences.md).

## Limitations

- The mouse buttons and the keys that move the camera cannot be changed. The shortcuts of the tools and of Focus can ([Preferences](preferences.md#shortcuts)).
- There is no speed change with the wheel while flying.
- Gamepads and 3D mice are not supported.
