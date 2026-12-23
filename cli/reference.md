# CLI reference

> **Available since:** 0.1.0 · **Platforms:** Windows x64

```
zovex <command> [options]
```

`--project <dir>` selects the project; it defaults to the current folder. `--verbose` shows info-level logs.

| Command | What it does |
|---|---|
| `zovex new <dir> [--name N] [--template 3d\|2d\|empty] [--language zovexscript\|rust\|mixed]` | Creates a project ([Choosing a language](../programming/overview.md)) |
| `zovex info` | Engine version, compiled and running modules, project, hardware |
| `zovex validate` | Checks the project file, scenes and scripts; exits non-zero on problems |
| `zovex upgrade [--check]` | Takes a project of an older engine over to this one, and keeps the old files (since 0.2.0, [Projects of an older engine](../getting-started/upgrading.md)). `--check` only tells what would change, and exits non-zero when there is something |
| `zovex commands` | Lists every engine command with its permission |
| `zovex call <command> [json]` | Runs an engine command, e.g. `zovex call engine_info` |
| `zovex script check <file>…` | Compiles scripts and prints diagnostics |
| `zovex script run <file> [--verbose]` | Runs a script's `main()` against the main scene |
| `zovex shader <file.hlsl> --stage vertex\|pixel\|compute [--entry main] [--target dxil\|spirv\|both] [--out dir]` | Compiles a shader ([Shaders](../rendering/shaders.md)) |
| `zovex test [--frames N]` | Plays a few frames, checks scripts, then runs every `tests\*.zxtest` ([Test specs](test-specs.md)) |
| `zovex bench [--frames N] [--backend B] [--width W --height H]` | Offscreen benchmark ([Profiler and benchmarks](../resources/profiler.md)). With `--profile NAME [--profile-over MS]` it also makes a [recording](../resources/profiler.md#recordings) (since 0.2.0) |
| `zovex run [--frames N] [--backend B] [--screenshot FRAME PATH]` | Plays the game in a window. With `--profile NAME [--profile-over MS]` it also makes a recording (since 0.2.0) |
| `zovex build [--configuration debug\|development\|test\|shipping] [--out dir] [--backend auto\|dx12\|vulkan] [--runtimes dir] [--from-source dir] [--include-script-sources] [--no-cache\|--clean]` | Standalone game from a precompiled runtime, without the engine source ([Building a game](../building/game-builds.md)). `--profile dev\|development\|release` still works. |
| `zovex build report` | The report of the last build: stages, times, messages |
| `zovex build plan` | What a build would pack, unused files and problems; builds nothing |
| `zovex runtime list` | The precompiled runtimes and their verification ([Precompiled runtimes](../building/runtimes.md)) |
| `zovex runtime verify <dir>` | Verifies one runtime folder |
| `zovex package inspect <build\|game.zxpak>` | Lists the files of a game package ([Packages and build.json](../building/packages.md)) |
| `zovex package verify <build dir>` | Checks a build folder against its `build.json` and package |
| `zovex cache info\|validate\|clear` | The project's build cache ([Assets and the build cache](../building/assets-and-cache.md)) |
| `zovex native status` | Native code state as JSON: SDK, toolchain, module, trust ([Rust native code](../programming/rust.md)) |
| `zovex native add` | Adds Rust code (`native\`) to a project; the project becomes mixed |
| `zovex native compat` | Whether the project's SDK copy fits this engine (SDK and ABI versions) |
| `zovex native update-sdk [--check]` | Replaces the project's SDK copy with the one of this engine, and keeps the old files (since 0.2.0) |
| `zovex native build` | Builds the project's `native` folder with cargo (needs trusted builds) |
| `zovex native trust [--builds \| --plugin ID]` | Trusts the built module, builds of this project, or a native plugin ([Native code trust](../programming/native-trust.md)) |
| `zovex native untrust` | Removes every trust decision for this project |
| `zovex hub <command>` | Projects, packages, versions, licenses ([Hub](../hub/overview.md)) |
| `zovex audit [--source dir]` | Checks the engine source against the dependency policy (source builds only) |
| `zovex mcp` | MCP server on stdio ([MCP overview](../mcp/overview.md)) |
| `zovex mcp-config` | Writes `.mcp.json` for Claude Code ([Setting up Claude Code](../mcp/claude-code.md)) |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | Failure or wrong usage; the message says what went wrong and names the file and line where possible |

## Other executables

| Executable | Options |
|---|---|
| `zovex_editor.exe [project]` | `--backend`, `--prefs`; see [Editor overview](../editor/overview.md) |
| A game's executable (a renamed `zovex_game.exe`) | Every configuration: `--zovex-build-info`. Debug, Development and Test also accept `--frames N`, `--backend B`, `--screenshot FRAME PATH`, `--profile FILE` and a project folder. Without a folder it runs the build next to the executable ([Build configurations](../building/configurations.md)). |
