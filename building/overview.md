# Build & Distribution overview

> **Available since:** 0.1.3 · **Platforms:** Windows x64

`zovex build` turns a project into a standalone game folder that players copy and run. Since 0.1.3 the game executable is a **precompiled runtime** that comes with the release, so building a game does not need the engine's source code.

| Project | What a build needs |
|---|---|
| ZovexScript | The release archive and the project. No engine source, Git, Rust toolchain, shader compiler or internet connection. |
| Rust or mixed | The same, plus a Rust toolchain for the project's own `native/` code. The engine source is still not needed. |

## Supported platforms

| Platform | Status |
|---|---|
| Windows 10/11 x64 | Supported (tested on Windows 11) |
| Linux, macOS | Planned |
| Android, iOS | Planned |
| Consoles, web | Planned |

Planned means that no work has started: a release contains Windows x64 runtimes only.

## Your first build

```powershell
zovex new C:\Games\MyGame --template 3d
zovex build --project C:\Games\MyGame --configuration shipping
```

The game is written to `C:\Games\MyGame\build\MyGame\`:

```
MyGame.exe               the precompiled runtime, renamed after the game
game.zxpak               scenes, prefabs, compiled scripts, textures, meshes, models, materials, project settings
build.json               the build manifest: every file with its SHA-256
THIRD_PARTY_NOTICES.md   licences of code inside the executable
```

Copy the whole folder to another Windows x64 computer and start `MyGame.exe`. Players need no engine, no Visual C++ Redistributable and no internet connection.

```powershell
zovex package verify C:\Games\MyGame\build\MyGame   # checks every file against build.json
zovex build report --project C:\Games\MyGame        # the stages of the last build
```

## Three ways to build

- **CLI:** `zovex build` ([Building a game](game-builds.md)).
- **Editor:** Project → Build, with Build the game, Build and run, Clean build and Cancel build ([Editor overview](../editor/overview.md)).
- **Engine command** `game_build`, from `zovex call` or an MCP client. For MCP it is a dangerous command, blocked unless the project allows dangerous commands ([Permissions and safety](../mcp/permissions.md)).

## What a build does

1. Picks the precompiled runtime of the chosen configuration and verifies it before use ([Precompiled runtimes](runtimes.md)).
2. Collects what the startup scene needs, checks every asset and compiles scripts to verified bytecode ([Assets and the build cache](assets-and-cache.md)).
3. Builds the project's Rust code, only after you trust the project's builds ([Native code trust](../programming/native-trust.md)).
4. Packs the content into `game.zxpak`, writes `build.json`, verifies the result and only then replaces the previous build ([Packages and build.json](packages.md)).

A failed build changes nothing: the previous build stays as it was.

## In this section

- [Precompiled runtimes](runtimes.md): where runtimes come from, how they are checked, which modules they contain.
- [Build configurations](configurations.md): Debug, Development, Test and Shipping; graphics backends.
- [Building a game](game-builds.md): ZovexScript, Rust and mixed games, options, project settings, the output folder.
- [Assets and the build cache](assets-and-cache.md): what is packed, cooking, incremental builds.
- [Packages and build.json](packages.md): script bytecode, `game.zxpak`, the build manifest.
- [Standalone distribution](distribution.md): what players need, security, third-party notices.
- [Build troubleshooting](troubleshooting.md): error messages and current limitations.
