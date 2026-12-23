# Welcome

Zovex Engine is a modular game engine written from scratch in Rust by ZOVEX Studios. It has its own editor, its own scripting language (ZovexScript), native gameplay code in Rust, Direct3D 12 and Vulkan renderers, and a Model Context Protocol (MCP) server for AI-assisted development.

{% hint style="warning" %}
**Zovex Engine is in private development and is not publicly available.** There is no public download, and no license terms are published. This documentation describes the engine as it exists in the internal builds. Pages say when a feature is not available.
{% endhint %}

These pages document **Zovex Engine 0.2.0**. Every page states the version a feature first appeared in ("Available since"), the supported platforms, and the known limitations.

## Where to start

| If you want to… | Read |
|---|---|
| Check whether your machine can run the engine | [System requirements](getting-started/system-requirements.md) |
| Create a project and press Play | [Your first project](getting-started/first-project.md) |
| Learn the editor | [Editor overview](editor/overview.md) |
| Write gameplay code | [Choosing a language](programming/overview.md): [ZovexScript](zovexscript/overview.md) or [Rust](programming/rust.md) |
| Bring in models and make materials | [Materials, textures and models](rendering/materials-and-models.md) |
| Use several scenes, prefabs, messages, gamepads and saved games | [Gameplay overview](gameplay/overview.md) |
| Add sound and a menu | [Audio](gameplay/audio.md) and [Game UI](gameplay/game-ui.md) |
| Move characters, paint levels, add particles | [Animation](gameplay/animation.md) and [Sprite sheets, tile maps and particles](gameplay/2d.md) |
| Find out why a frame is slow or a game crashed | [Recordings](resources/profiler.md#recordings) and [Crash reports](resources/crash-reports.md) |
| Go on with a project of an older engine | [Projects of an older engine](getting-started/upgrading.md) |
| Connect Claude Code or another MCP client | [MCP overview](mcp/overview.md) |
| Ship a standalone game | [Build & Distribution overview](building/overview.md) |
| See what changed | [Releases](releases/README.md) |

## Status at a glance

| Area | Status |
|---|---|
| Platform | Windows x64 (tested on Windows 11) |
| Graphics | Direct3D 12 and Vulkan 1.3; metallic-roughness materials, cascaded shadows, point and spot lights, sky, fog, bloom, FXAA |
| Content | glTF 2.0 models with skeletons and animations, OBJ meshes, PNG and JPEG images, material files, WAV sounds, TrueType and OpenType fonts; textures compressed for the GPU |
| Projects | 2D and 3D |
| Gameplay code | ZovexScript (statically typed, sandboxed); Rust native code (not sandboxed, loads only after you trust it) |
| Gameplay | Several scenes, prefabs, messages between entities, input actions, gamepads, saved games, pause and slow motion; the same from both languages |
| Audio | Sounds in 2D and 3D, buses with volumes, a limiter; follows the default output device |
| Game UI | Text, pictures, buttons and layouts for mouse, keyboard and gamepads, arranged in the Game view |
| Animation | Clips, fades and state machines for models and sprites |
| 2D | Sprite sheets, tile maps with walls for physics, particles (also in 3D) |
| Editor | Scene and Game view, movable panels, asset previews, command palette; English and Turkish; dark, light and high contrast themes |
| A look inside | Profiler with recordings of every thread and the graphics card, memory by what it is for, crash reports that stay on the computer |
| Game builds | Standalone games from precompiled runtimes, without the engine source; Debug, Development, Test and Shipping |
| AI integration | MCP server with permissions and an audit log |
| Not available | Ray-traced rendering, DLSS / FSR / XeSS, networking, macOS, Linux, consoles |

## About this documentation

The documentation is published at [docs.zovexstudios.com](https://docs.zovexstudios.com), written in English and kept in the public [ZovexDocs](https://github.com/ZovexStudios/ZovexDocs) repository. Examples are checked against the engine's compiler, command-line tool and command registry before a release (see [About these docs](help/about-these-docs.md)).

Copyright © 2026 ZOVEX Studios. All rights reserved.
