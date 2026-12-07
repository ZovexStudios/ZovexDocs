# Hub start screen

> **Available since:** 0.1.0 · **Platforms:** Windows x64

`zovex_editor.exe` without a project opens the start screen. It offers:

- **Recent projects:** the same list as `zovex hub projects`.
- **New project:** from the Empty, 2D or 3D template, in ZovexScript, Rust (native) or Mixed: ZovexScript + Rust. The native choices show that a Rust toolchain is needed and that native code is not sandboxed ([Choosing a language](../programming/overview.md)).
- **Open folder:** any folder that contains a `project.zxproject`.
- **Installed packages:** what the Hub has installed.
- **Engine and game runtimes** (since 0.1.3): the engine version, each precompiled runtime with its verification, missing configurations and the SDK version. Runtimes come with the release; there is no download server ([Precompiled runtimes](../building/runtimes.md)).

A project opens only if its project file loads. Otherwise the start screen shows the error.

The Hub is part of the editor and the CLI; there is no separate Hub application. See [Hub, packages and versions](../hub/overview.md).
