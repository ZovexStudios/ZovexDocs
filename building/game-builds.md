# Building a game

> **Available since:** 0.1.0 (precompiled runtimes since 0.1.3) · **Platforms:** Windows x64

```powershell
zovex build --project <dir> [--configuration debug|development|test|shipping] [--out <dir>]
            [--backend auto|dx12|vulkan] [--runtimes <dir>] [--from-source <engine source>]
            [--include-script-sources] [--no-cache | --clean]
zovex build report | plan
```

| Option | Meaning |
|---|---|
| `--configuration` | Which runtime to use; default `shipping` ([Build configurations](configurations.md)) |
| `--out` | The output folder; default `build\<product name>` inside the project |
| `--backend` | The graphics backend the game starts on; default `auto` |
| `--runtimes` | A folder with precompiled runtimes, instead of the release's own ([Precompiled runtimes](runtimes.md)) |
| `--from-source` | Compile a runtime with only the project's modules; needs the engine source and a Rust toolchain |
| `--include-script-sources` | Also pack the `.zescript` sources; by default only verified bytecode is packed |
| `--no-cache` | Neither read nor write the build cache |
| `--clean` | Empty the build cache first, then build and fill it again |

## A ZovexScript game

```powershell
zovex new C:\Games\MyGame --template 2d
zovex build --project C:\Games\MyGame --configuration shipping
C:\Games\MyGame\build\MyGame\MyGame.exe
```

Nothing besides the release is needed: the scripts are compiled to bytecode by the CLI itself.

## A Rust or mixed game

The build compiles the project's `native/` code, which runs with your user rights. So it first needs your decision to trust the builds of this project ([Native code trust](../programming/native-trust.md)):

```powershell
zovex native trust --builds --project C:\Games\MyRustGame
zovex build --project C:\Games\MyRustGame --configuration shipping
```

The build then:

1. compiles `native/` with cargo in release mode, against the project's own SDK copy (`native/sdk/`);
2. checks that the module's game module ABI is one the runtime implements, and that the library is a Windows x64 DLL;
3. copies it to `native\<module>.dll` in the output and records its SHA-256 in `build.json`.

A Rust compile error stops the build with cargo's message, and the previous build stays. The Rust source, `target\`, the Cargo cache and the SDK copy are never shipped. Players need no Rust toolchain.

Projects created before 0.1.3 build their module against the dynamic C runtime, so it imports `VCRUNTIME140.dll`. The build then warns that players would need the Visual C++ Redistributable. To avoid that, create `native\.cargo\config.toml` as [Rust native code](../programming/rust.md#static-c-runtime) shows.

## Native plugins

A native plugin in the project's `plugins\` folder is packed only if you trust its library on this computer; otherwise the build says so and leaves it out. Script plugins are not packed: they add editor and MCP commands, which a game does not have. See [Native plugins](../plugins/native.md).

## Project settings for builds

The project file can have an optional `build` section:

```json
"build": {
  "product_name": "My Game",
  "version": "1.2.0",
  "publisher": "My Studio",
  "include": ["levels/**", "data/*.json"],
  "exclude": ["assets/wip/**"]
}
```

| Key | Meaning |
|---|---|
| `product_name` | Names the executable and the default output folder. Default: the project name. |
| `version`, `publisher` | Recorded in `build.json`. |
| `include` | Files that nothing names: paths put together while the game runs, or named only in Rust code ([What is packed](assets-and-cache.md#what-is-packed)). A pattern that matches nothing is an error. |
| `exclude` | Removes files that only `include` brought in. Excluding a file a scene needs is an error. |

Patterns: `*` and `?` inside one path segment, `**` across segments, a trailing `/` for a whole folder; letter case is ignored.

The executable has no custom icon and no version resource: it stays byte-identical to the verified runtime, whose SHA-256 `build.json` records.

## The stages of a build

Every build runs twelve stages and reports each as `ok`, `skipped` (with the reason), `failed` or `not run`, with its time and messages:

1. **validation**: the project file, the backend, the output folder;
2. **dependency resolution**: the assets the startup scene reaches, the modules it needs, native plugins;
3. **runtime selection**: the configuration's precompiled runtime is found and verified;
4. **script compilation**: scripts to verified bytecode;
5. **native validation or build**: the project's Rust code is built and checked (skipped without `native/`);
6. **asset dependency analysis**: what is packed, and unused files;
7. **cooking**: every asset checked, with the build cache;
8. **shader preparation**: skipped, because the engine's shaders are inside the runtime and projects cannot ship their own shaders yet;
9. **packaging**: the package and the files, into a staging folder;
10. **manifest generation**: `build.json`;
11. **integrity verification**: the whole output is checked again;
12. **completion**: the new build replaces the previous one.

```powershell
zovex build report --project C:\Games\MyGame   # the report of the last build (also .zovex\last-build.json)
zovex build plan --project C:\Games\MyGame     # what a build would pack, unused files, problems; builds nothing
```

## The output folder

- It must be missing, empty, or a previous Zovex build: a folder whose `build.json` is a Zovex build manifest that lists every file in it. Any other folder is refused and left alone, so files you put there (saves, notes, screenshots) are never deleted. The message names them.
- It cannot be the project folder or a folder that contains the project.
- Directory junctions and symbolic links inside it, or as the folder itself, are refused; they are never followed or deleted through.
- The build writes into a staging folder next to the output and swaps it in only after verification. A failed or cancelled build keeps the previous build byte for byte.
- If the game is running from the output folder, Windows keeps its files locked: the build fails with `is the game running?` and the old build stays.
- A build that was killed can leave a folder `.<name>.staging-<number>` or `.<name>.old-<number>` next to the output. The next build of that output cleans it up. Run one build per output folder at a time.

## In the editor

Project → Build has the configuration, backend and output folder, the cache options, the selected runtime with its verification, the modules, the startup scene and the native code status. **Build the game**, **Build and run**, **Clean build**, **Run the built game**, **Cancel build** and **Check runtimes** act on it, and the stages of the last build are listed. The editor runs `zovex build` as a separate process, so it stays responsive. A cancelled build ends with everything it started (since 0.2.0; before, a cargo process could go on).
