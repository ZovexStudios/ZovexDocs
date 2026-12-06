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
| `zovex commands` | Lists every engine command with its permission |
| `zovex call <command> [json]` | Runs an engine command, e.g. `zovex call engine_info` |
| `zovex script check <file>…` | Compiles scripts and prints diagnostics |
| `zovex script run <file> [--verbose]` | Runs a script's `main()` against the main scene |
| `zovex shader <file.hlsl> --stage vertex\|pixel\|compute [--entry main] [--target dxil\|spirv\|both] [--out dir]` | Compiles a shader ([Shaders](../rendering/shaders.md)) |
| `zovex test [--frames N]` | Plays a few frames, checks scripts, then runs every `tests\*.zxtest` ([Test specs](test-specs.md)) |
| `zovex bench [--frames N] [--backend B] [--width W --height H]` | Offscreen benchmark ([Profiler and benchmarks](../resources/profiler.md)) |
| `zovex run [--frames N] [--backend B] [--screenshot FRAME PATH]` | Plays the game in a window |
| `zovex build [--out dir] [--profile release\|development\|dev]` | Standalone game build ([Game builds](../building/game-builds.md)) |
| `zovex native status` | Native code state as JSON: SDK, toolchain, module, trust ([Rust native code](../programming/rust.md)) |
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
| `zovex_game.exe [project_dir]` | `--frames N`, `--backend B`, `--screenshot FRAME PATH`, `--zovex-build-info`. Without a folder it runs `data\` next to the executable, which is the layout of a game build. |
