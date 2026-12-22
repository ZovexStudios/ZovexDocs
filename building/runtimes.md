# Precompiled runtimes

> **Available since:** 0.1.3 · **Platforms:** Windows x64

A runtime is the game executable without a game: `zovex_game.exe`, compiled by ZOVEX Studios for one [configuration](configurations.md). A build copies it, renames it after your game and puts the game's content next to it. Your code never changes the executable: scripts travel as bytecode in the game package, Rust code as a separate library.

## Where runtimes come from

A release archive contains one runtime per configuration:

```
runtimes\windows-x64\
  debug\         zovex_game.exe   runtime.json   THIRD_PARTY_NOTICES.md
  development\   ...
  test\          ...
  shipping\      ...
```

`zovex build` looks for them in this order and uses the first folder that has the configuration:

1. `--runtimes <dir>`;
2. the `ZOVEX_RUNTIMES` environment variable;
3. `runtimes\` next to the release's `bin\` folder.

Runtimes come only with a release. There is no download server, and nothing is fetched from the internet.

## Checked before every use

Every build checks the runtime it is about to use:

- every file's size and SHA-256 against its `runtime.json`;
- the engine version: a runtime of another engine version is refused;
- the platform and architecture, from `runtime.json` and from the executable itself (Windows x64);
- the executable's own report: version, configuration, compiled modules and features;
- the libraries it imports: Windows system libraries only;
- that it has the graphics backend and the engine modules the project needs.

A runtime that fails a check is refused and never used. A build never falls back to compiling the engine instead.

```powershell
zovex runtime list                      # every configuration: verified or refused, with details
zovex runtime verify <runtime folder>   # check one folder
zovex hub runtimes                      # engine version, runtimes, missing configurations, SDK
```

The editor shows the same information: the Hub start screen lists the runtimes of the installation, and Project → Build has **Check runtimes**.

## Modules in a runtime

Every precompiled runtime contains all engine modules: rendering with both Direct3D 12 and Vulkan, ZovexScript, physics, audio, the game UI and the native code host. The project's `modules` list decides which of them run.

| | What it means |
|---|---|
| Compiled | The code is in the executable. With a precompiled runtime this is every module. |
| Enabled | The module runs in this game, because the project lists it. |

`build.json` records both lists (`modules.compiled` and `modules.enabled`). Turning a module off in the project does **not** remove its code from the executable; it only keeps the module from running.

`zovex build --from-source <engine source>` compiles a runtime with only the project's modules instead, which makes the executable smaller. It needs the engine's source code and a Rust toolchain, so it is meant for engine developers; it is never used unless you pass the option. It removes whole modules only: both graphics backends stay.
