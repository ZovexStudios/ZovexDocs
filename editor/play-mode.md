# Play mode

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Button | Command | Effect |
|---|---|---|
| ▶ Play | `play_start` | Saves a snapshot of the scene, then runs scripts (`on_start`, `on_update`, `on_fixed_update`) and physics |
| ⏸ Pause | `play_pause` | Freezes or resumes the game |
| ■ Stop | `play_stop` | Calls `on_stop` and restores the snapshot, so nothing that happened during play is kept |

While playing:

- the scene view shows the scene's active camera, not the editor camera;
- keyboard and mouse input go to the game (`input.*` in ZovexScript);
- editing tools such as gizmos and picking are off.

The same commands work from the CLI and MCP, for example `zovex call play_start`.

## Testing without the editor

`zovex test` and `game_test` play a scene for a number of frames, check assertions, and restore the scene. See [Test specs](../cli/test-specs.md).
