# Troubleshooting

| Problem | What to do |
|---|---|
| Windows warns that the publisher is unknown | The binaries are not code-signed. Check the archive against `SHA256SUMS.txt`, then choose **More info → Run anyway**. |
| `no suitable GPU` or a backend error at start | Try the other backend: `--backend dx12` or `--backend vulkan`. Update the GPU driver. |
| `SPIR-V compiler not found` / `DXIL compiler not found` | Install the Vulkan SDK or Windows SDK, or set `ZOVEX_DXC_SPIRV` / `ZOVEX_DXC_DXIL`. Only needed for `zovex shader`. |
| A `zovex build` error | Since 0.1.3 game builds need no engine source. The messages and their fixes are in [Build troubleshooting](../building/troubleshooting.md). |
| An MCP call fails with `[permission_denied]` | The project does not grant that permission, or the command is dangerous. See [Permissions and safety](../mcp/permissions.md). |
| A script stopped working in play mode | It hit a run-time error and was disabled. Check the Console or `script_errors`, fix the script, and save. |
| A gamepad does nothing | It needs XInput ([Gamepads](../gameplay/input.md#gamepads)), and in the editor the Game view has to be in front. **Project → Input** shows how many gamepads are connected and the values of the actions. |
| `the project has no input action '…'` | Add the action in **Project → Input**, or use one of the names in the message. Projects from before 0.1.5 have none. |
| A script with its own function `on_message` no longer compiles since 0.1.5 | The name belongs to a callback now and needs the parameters of [messages](../gameplay/messages.md). Rename your own function. |
| A script with its own function `on_collision_enter`, `on_collision_exit`, `on_trigger_enter` or `on_trigger_exit` no longer compiles since 0.1.6 | These names belong to the [collision events](../physics/overview.md#collision-events) now. Rename your own function. |
| Bodies roll or tumble since 0.1.6 | Dynamic bodies turn now. Set `lock_rotation` on the `RigidBody` of bodies that must stay upright ([Physics](../physics/overview.md#components)). |
| Editor preferences were reset | The file was invalid and was kept as `editor_preferences.json.corrupt`. See [Preferences](../editor/preferences.md). |
| The camera keeps moving or the cursor is hidden | Release the right mouse button, or switch to another window and back; focus loss always stops the camera. |
