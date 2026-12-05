# Game builds

> **Available since:** 0.1.0 · **Platforms:** Windows x64

```powershell
zovex build --project C:\Games\MyGame --out C:\Games\MyGame-build --profile release
```

`zovex build` compiles the game runtime **for this game**, with only the engine modules the project enables, and writes `<out>\<game name>.exe` next to the game's data.

{% hint style="warning" %}
Game builds need the **engine source tree and a Rust toolchain**, because unused modules are left out at compile time. A binary-only release archive cannot build games; set `ZOVEX_ENGINE_SRC` to the engine source folder when you have it.
{% endhint %}

## What happens

1. **Modules → features.** `zovex.render`, `zovex.script` and `zovex.physics` in the project's `modules` select what is compiled in.
2. **No tooling.** The build fails if the editor, MCP server, CLI or other tooling would be linked into the game.
3. **Compile** with the chosen profile:
   - `release`: optimized, link-time optimization;
   - `development`: optimized, with debug info and assertions;
   - `dev`: fast compile.
4. **Copy the game data:** project file, scenes, scripts, assets, plugins. `.zovex`, `build`, `target`, `.git` and `tests` are skipped.
5. **Verify.** The executable is started with `--zovex-build-info` and must report exactly the expected modules.
6. **`build.json`** lists every shipped file with its size and SHA-256, the modules, the profile and the toolchain versions.

The editor's **Project → Build** section runs the same build, shows the log and can start the result.

## Running a build

```powershell
C:\Games\MyGame-build\MyGame.exe
C:\Games\MyGame-build\MyGame.exe --backend vulkan --frames 300 --screenshot 120 shot.png
C:\Games\MyGame-build\MyGame.exe --zovex-build-info
```

## Size

A release build of the 3D template is about 2.2 MiB for the executable (measured on 0.1.0). The first build for a module set takes longer, because the engine is compiled for that set first.

## Limitations

- Windows x64 only.
- The output is not code-signed and not packaged as an installer.
- Native plugins in the project are copied and loaded by the game; see [Native plugins](../plugins/native.md).
