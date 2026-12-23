# Troubleshooting

| Problem | What to do |
|---|---|
| Windows warns that the publisher is unknown | The binaries are not code-signed. Check the archive against `SHA256SUMS.txt`, then choose **More info → Run anyway**. |
| `no suitable GPU` or a backend error at start | Try the other backend: `--backend dx12` or `--backend vulkan`. Update the GPU driver. |
| `SPIR-V compiler not found` / `DXIL compiler not found` | Install the Vulkan SDK or Windows SDK, or set `ZOVEX_DXC_SPIRV` / `ZOVEX_DXC_DXIL`. Only needed for `zovex shader`. |
| A `zovex build` error | Since 0.1.3 game builds need no engine source. The messages and their fixes are in [Build troubleshooting](../building/troubleshooting.md). |
| `project requires engine ^0.1.9 but this is 0.2.0` | Take the project over: the editor asks, or run `zovex upgrade` ([Projects of an older engine](../getting-started/upgrading.md)). |
| `unknown property '…'` from a command | Since 0.2.0 commands refuse arguments that they do not know; before, they passed over them. [Commands](../core/commands.md) and the schema of the MCP tool say which ones there are. |
| `zovex test` fails since 0.2.0, although every assertion holds | A script or Rust code of the game stopped with an error, or the Rust code is not built or not trusted. The output names it. |
| The game or the editor crashed | A [crash report](../resources/crash-reports.md) names the place in the code. The message says where the file is. |
| `the graphics device was lost; drawing goes on with …` in the log | The driver was updated or reset. Nothing needs to be done ([A lost graphics device](../rendering/overview.md#a-lost-graphics-device)). |
| An MCP call fails with `[permission_denied]` | The project does not grant that permission, or the command is dangerous. See [Permissions and safety](../mcp/permissions.md). |
| A script stopped working in play mode | It hit a run-time error and was disabled. Check the Console or `script_errors`, fix the script, and save. |
| A gamepad does nothing | It needs XInput ([Gamepads](../gameplay/input.md#gamepads)), and in the editor the Game view has to be in front. **Project → Input** shows how many gamepads are connected and the values of the actions. |
| `the project has no input action '…'` | Add the action in **Project → Input**, or use one of the names in the message. Projects from before 0.1.5 have none. |
| A script with its own function `on_message` no longer compiles since 0.1.5 | The name belongs to a callback now and needs the parameters of [messages](../gameplay/messages.md). Rename your own function. |
| A script with its own function `on_collision_enter`, `on_collision_exit`, `on_trigger_enter` or `on_trigger_exit` no longer compiles since 0.1.6 | These names belong to the [collision events](../physics/overview.md#collision-events) now. Rename your own function. |
| A mesh appears without its texture for a moment | Since 0.1.7 textures load in the background, and a mesh is drawn without its texture until the texture is ready. Screenshots wait for it. |
| A glTF model is refused: `needs extensions this engine does not read: …` | The file needs an extension the engine does not read, such as Draco compression. Export it again without that extension ([glTF models](../rendering/materials-and-models.md#gltf-models)). |
| 0.1.6 refuses a scene: `'Spot' is not one of ["Directional", "Point"]` | The scene has a spot light, which 0.1.6 does not know. Open it with 0.1.7, or change the light's `kind`. |
| No sound is heard | **Project → Audio** says why and shows the level of each bus. Check that the entity has a `clip`, that its bus and Master are not at 0, and, for a sound with a place in the world, that the camera or `AudioListener` is nearer than `max_distance` ([Audio](../gameplay/audio.md)). |
| `the audio module is off in this project` or `the ui module is off in this project` | The project was made before 0.1.8. Turn the module on under **Project → Modules**. |
| An interface element does not appear | It needs a `UiElement` below a `UiCanvas`, and the module `zovex.ui`. `ui_layout` lists the visible elements with their places ([Game UI](../gameplay/game-ui.md)). |
| 0.1.7 reports `unknown module 'zovex.audio'` | The project uses 0.1.8. Open it with 0.1.8. |
| A model does not move | It was imported before 0.1.9: press **Import again** in its details. Otherwise check that its root has an `Animator` with a `clip` or a `controller`, and that nobody renamed the entities of its joints ([Animation](../gameplay/animation.md)). |
| Bodies fall through a tile map | Its tiles are walls only when their slice is **Solid** and `collision` is on, and only with the physics module ([Tile maps](../gameplay/2d.md#tile-maps)). |
| A script no longer writes to a vector, rotation or color since 0.2.0 | The value is infinity or "not a number", from a division by zero for example. The message names the field. Before, the object was gone without a word. |
| Bodies roll or tumble since 0.1.6 | Dynamic bodies turn now. Set `lock_rotation` on the `RigidBody` of bodies that must stay upright ([Physics](../physics/overview.md#components)). |
| Editor preferences were reset | The file was invalid and was kept as `editor_preferences.json.corrupt`. See [Preferences](../editor/preferences.md). |
| The camera keeps moving or the cursor is hidden | Release the right mouse button, or switch to another window and back; focus loss always stops the camera. |
