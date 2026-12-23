# Build configurations

> **Available since:** 0.1.3 · **Platforms:** Windows x64

```powershell
zovex build --project C:\Games\MyGame --configuration debug|development|test|shipping
```

Each configuration has its own precompiled runtime: four separate compilations of the engine, not one executable with different settings.

| | Debug | Development | Test | Shipping |
|---|---|---|---|---|
| Optimization | light (fast to compile) | optimized, with debug information | full, with link-time optimization | full, with link-time optimization |
| Debug assertions and overflow checks | yes | yes | no | no |
| Console window and log | yes | yes | yes | no: errors appear in a message box |
| Automation options (`--frames`, `--screenshot`, `--backend`; since 0.2.0 also `--profile`, `--profile-over`, `--lose-device`, `--crash`) | yes | yes | yes | no |
| ZovexScript compiler inside the runtime | yes | yes | yes | no: runs the packed bytecode only |
| Runtime size (0.2.0) | about 5.8 MB | about 5.6 MB | about 5.3 MB | about 5.0 MB |

In every configuration:

- scripts are compiled to bytecode by the build and verified when the game loads them;
- script sources are not packed unless you pass `--include-script-sources`;
- the integrity checks run the same way: `build.json`, package hashes, native library hashes. Shipping does not skip checks to save time;
- the executable uses the static C runtime, so players need no Visual C++ Redistributable.

Shipping is the default. Use Debug or Development while you look for a problem, Test for automated runs of an optimized game (it keeps the console and the automation options), and Shipping for players.

The names of 0.1.2 still work: `--profile dev` is Debug, `development` is Development and `release` is Shipping.

Debug symbols of the runtimes are not distributed. Since 0.2.0 a game that crashes leaves a [crash report](../resources/crash-reports.md) in every configuration.

## Graphics backend

```powershell
zovex build --project C:\Games\MyGame --backend auto|dx12|vulkan
```

The backend you choose is recorded in `build.json`, and the game starts on it:

- `dx12`: Direct3D 12;
- `vulkan`: Vulkan 1.3;
- `auto` (the default): Direct3D 12 when it works on the player's computer, otherwise Vulkan.

Debug, Development and Test games accept `--backend` at start to try another one. Shipping games always use the backend of the build. Every runtime contains both backends, so the choice changes no file except `build.json`.

## Running a game with automation options

Debug, Development and Test only:

```powershell
C:\Games\MyGame\build\MyGame\MyGame.exe --frames 300 --screenshot 120 shot.png --backend vulkan
```

- `--frames N` plays N frames and exits; the console shows `N frames in Xs on dx12` (or `vulkan`).
- `--screenshot FRAME PATH` saves that frame as a PNG.
- `--backend B` overrides the build's backend.
- `--profile FILE` makes a [recording](../resources/profiler.md#recordings) that is written when the game ends, and with `--profile-over MS` only of slow frames (since 0.2.0).
- `--lose-device N` takes the [graphics device](../rendering/overview.md#a-lost-graphics-device) away before frame N, and `--crash N` ends the program with an error in frame N, to try out both (since 0.2.0).

Every configuration answers `--zovex-build-info` with a JSON description of the executable: engine version, configuration, modules, graphics backends, features and interface versions. A Shipping game has no console, so pipe its answer:

```powershell
C:\Games\MyGame\build\MyGame\MyGame.exe --zovex-build-info | Out-String
```

A Shipping game ignores every other argument.
