# Architecture

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Zovex Engine is written from scratch in Rust. Apart from the official SDKs, it has no third-party dependencies. It talks to Windows, Direct3D 12 and Vulkan through its own bindings, uses Windows CNG for cryptography, and uses the official DirectX Shader Compiler for shaders.

## Layers

```
platform · json · math
        ↓
core (modules, services, events, commands, profiler, files)
        ↓
ECS · render hardware interface (D3D12, Vulkan) · jobs · resources
        ↓
renderer · ZovexScript
        ↓
engine (projects, scenes, physics, plugins, play mode)
        ↓
editor · CLI · MCP server · game runtime
```

## Modules

The engine is built from modules that start in dependency order and stop in reverse order. A module that fails to start rolls back the ones started before it.

| Module | Optional | What it adds |
|---|---|---|
| `zovex.core` | no | Commands, scenes, assets, play mode |
| `zovex.render` | yes | Rendering, screenshots |
| `zovex.script` | yes | ZovexScript |
| `zovex.physics` | yes | Rigid bodies and colliders |
| `zovex.audio` | yes | Sounds and buses (since 0.1.8; [Audio](../gameplay/audio.md)) |
| `zovex.ui` | yes | The interface of the game (since 0.1.8; [Game UI](../gameplay/game-ui.md)) |
| `zovex.native` | yes | Gameplay code in Rust (since 0.1.2; [Rust native code](../programming/rust.md)) |

A project lists its optional modules in `modules`. `module_list` shows the compiled and running modules; `module_set_enabled` changes the list (applied when the project is reopened). A [game build](../building/game-builds.md) runs only the listed modules; its precompiled runtime contains all of them ([Precompiled runtimes](../building/runtimes.md#modules-in-a-runtime)).

The order in which gameplay code, messages and physics run in a frame is in the [Gameplay overview](../gameplay/overview.md#the-order-of-a-frame).

## One path for every change

The editor, the CLI, the MCP server and plugins all change the engine through the same [command layer](commands.md). Each command call is:

1. checked against the caller's permissions;
2. validated against the command's JSON schema;
3. recorded for undo, when it changes the scene;
4. written to the audit log.

So an edit made by an AI assistant over MCP behaves exactly like the same edit made by hand in the editor: it can be undone, and it is logged.
