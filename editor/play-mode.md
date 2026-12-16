# Play mode

> **Available since:** 0.1.0 (the Game view since 0.1.4) · **Platforms:** Windows x64

| Button | Command | Effect |
|---|---|---|
| ▶ Play (Ctrl+P) | `play_start` | Saves a snapshot of the scene, then runs scripts (`on_start`, `on_update`, `on_fixed_update`) and physics |
| ⏸ Pause | `play_pause` | Freezes or resumes the game |
| ■ Stop (Ctrl+P) | `play_stop` | Calls `on_stop` and restores the snapshot, so nothing that happened during play is kept. Entities keep their ids |

## Where the game plays

- **Play opens the Game view**, which shows the scene's active camera. **Stop** goes back to the view you had before. A colored frame marks play mode.
- **The game gets the keyboard, the mouse and gamepads only while the Game view is in front.** Clicks on panels and text typed into them do not reach it. Saving, play or stop, pause, the two views and F11 stay with the editor.
- `input.mouse_x()` and `input.mouse_y()` count from the corner of the Game view, as from the corner of the window in a built game.
- **The Scene view works during play too.** It shows the running game through the editor's camera, with picking and handles. What you change there is temporary.
- The list above the Game view gives it the shape of a screen, such as 16:9 or 9:16.

The same commands work from the CLI and MCP, for example `zovex call play_start`.

## Games of several scenes

Since 0.1.5 a game can go on in [another scene](../gameplay/scenes.md) and can end itself, which ends play mode. Stop always brings back the scene that was open, however many scenes the game went through.

## Testing without the editor

`zovex test` and `game_test` play a scene for a number of frames, check assertions, and restore the scene. See [Test specs](../cli/test-specs.md).
