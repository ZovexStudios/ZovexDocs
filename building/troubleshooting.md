# Build troubleshooting

> **Available since:** 0.1.3 · **Platforms:** Windows x64

`zovex build report --project <dir>` prints the stages of the last build with their messages; the stage that failed names the problem.

| Message | Cause and fix |
|---|---|
| The project asks for another engine: `project requires engine ^0.1.9 but this is 0.2.0` | Take the project over with `zovex upgrade` or in the editor ([Projects of an older engine](../getting-started/upgrading.md)). |
| A warning that the SDK copy is older than the engine | The build goes on. `zovex native update-sdk` replaces the copy ([Only the SDK copy](../getting-started/upgrading.md#only-the-sdk-copy)). |
| `no shipping runtime found (looked in: …)` | The release's `runtimes\` folder is missing or was moved. Use the complete release archive, pass `--runtimes <dir>`, or set `ZOVEX_RUNTIMES`. |
| A runtime is refused: `SHA-256 does not match`, `built for engine …` | A runtime file was changed, or it belongs to another engine version. Extract the release again; never edit runtime folders. `zovex runtime list` shows every check. |
| `… exists and is not a previous Zovex build (…); nothing in it was changed` | The output folder holds files a build did not write. Choose another folder or empty it yourself. |
| `could not replace … (is the game running?)` | The game runs from the output folder. Close it and build again; the previous build is unchanged. |
| `… is a link or junction`, `it is not a folder` | The output folder contains, or is, a directory junction or symbolic link. Use a plain folder. |
| `this project has native Rust code and its builds are not trusted on this machine` | Review `native/`, then trust builds in the editor (Project → Native) or with `zovex native trust --builds`. |
| `native plugin '…' is not trusted on this machine, so it is not packed` | Review the plugin, then trust it with `zovex native trust --plugin <id>` and build again. |
| `the project's SDK copy uses game module ABI …; the runtime implements …` | The project's `native/sdk/` is newer than the engine. Check with `zovex native compat`. |
| A cargo error in stage 5 | The Rust code does not compile. Fix it; the previous build stays. |
| `warning: … imports ["VCRUNTIME140.dll"] …` | The native module uses the dynamic C runtime (projects created before 0.1.3). See [Rust native code](../programming/rust.md#static-c-runtime). |
| `warning: … contains paths of this computer` | A file of the game holds a path such as your user profile, usually from a dependency outside the remapped folders. Find which file the warning names. |
| `… (referenced by …) does not exist` | A scene names a file that is missing. Restore it or change the scene. |
| `… is not in the game package`, from a game whose project finds the file | The path is put together while the game runs, or only Rust code names it. Add the file to `build.include`; `zovex build plan` lists what is packed ([What is packed](assets-and-cache.md#what-is-packed)). |
| `build.include pattern "…" matches no file` | Correct or remove the pattern in the project's `build` section. |

## Current limitations

- **Windows x64 only.** Other platforms are planned; no runtimes exist for them.
- **No signing.** Executables, runtimes and native modules are not code-signed; `build.json` hashes are not signatures.
- **One executable per configuration.** Precompiled runtimes contain every module and both graphics backends; switching a module off does not make the executable smaller. Only `--from-source` (engine source needed) leaves modules out.
- **No icon or version resource** in the game executable.
- **Little asset conversion.** Textures are converted for the GPU (since 0.1.7); meshes, models, sounds and the other files are packed as they are. The package is not compressed or encrypted.
- **No custom shaders** in games.
- **No installer, distribution server or store connection.**
- **The build cache has no size limit.** Empty it with `zovex cache clear`.
- **Native code is not sandboxed**, and debug symbols of the runtimes are not distributed.
