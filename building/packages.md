# Packages and build.json

> **Available since:** 0.1.3 · **Platforms:** Windows x64

## Script bytecode

The build compiles every ZovexScript file the game uses to bytecode, then decodes and verifies it exactly as the game will load it. The verifier checks the structure and the data flow of every function, every index and every jump. The game verifies each bytecode file again when it loads it, and refuses a damaged one.

- A Shipping runtime contains no script compiler: it runs bytecode only.
- Script sources are not packed unless you build with `--include-script-sources`.

{% hint style="warning" %}
**Bytecode is not encryption or copy protection.** It can be read and disassembled. Do not put secrets in scripts.
{% endhint %}

## game.zxpak

`game.zxpak` holds the game's content: the project settings, scenes, prefabs, script bytecode, textures (converted for the GPU since 0.1.7), meshes, models, material files, sounds, fonts, state machines and sprite sheets. Its manifest lists every file with its path, kind, position, size and SHA-256.

- The game checks each file's SHA-256 every time it reads it.
- Before reading anything, it checks the whole table: positions inside the file, no overlapping files, no duplicate names, no absolute paths or `..`, and size limits. A package that fails a check is refused.
- Files are stored uncompressed and are not encrypted.
- Nothing is extracted to disk; the game reads from the package directly.

```powershell
zovex package inspect C:\Games\MyGame\build\MyGame              # the files of a build's package
zovex package inspect C:\Games\MyGame\build\MyGame\game.zxpak
```

## build.json

Every build folder has a `build.json` (version 2). The main keys:

| Key | Content |
|---|---|
| `format`, `version` | `zovex.build`, 2 |
| `build_id` | A SHA-256 over the configuration, the backend and every file: the same inputs give the same id |
| `game`, `product` | Product name, version, publisher |
| `engine`, `platform`, `arch` | Engine version, `windows`, `x86_64` |
| `configuration`, `backend`, `startup_scene` | What the game runs |
| `requirements` | Operating system, the Windows libraries the executable imports, the graphics API, the native ABI |
| `runtime` | Which runtime was used and how it was compiled |
| `modules` | `compiled` (in the executable) and `enabled` (running in this game) |
| `executable`, `package` | Path, size and SHA-256; the package's manifest hash, file count and asset list |
| `files` | Every file of the folder except `build.json`, with size and SHA-256 |
| `native` | Rust and mixed games: module, path, size, SHA-256, game module ABI, SDK version, `"signed": false` |
| `plugins` | Packed native plugins: id, version, path, SHA-256, plugin ABI, `"signed": false` |
| `bytecode`, `cooker`, `toolchain` | Format versions; the Rust toolchain when native code was built |
| `options`, `signed` | The build options; `false` |

A Rust or mixed game records its module like this:

```json
"native": { "module": "mygame_native", "path": "native/mygame_native.dll", "size": 146944,
            "sha256": "…", "abi": "1.5", "sdk_version": "0.1.9", "signed": false }
```

At start the game compares the package manifest with the hash in `build.json`, loads only native libraries listed there with a matching SHA-256, and does not start if anything is missing or different. A Shipping game shows the reason in a message box.

```powershell
zovex package verify C:\Games\MyGame\build\MyGame
```

`package verify` runs the build's own integrity checks on any build folder: every file against `build.json` (and nothing unlisted), the package table and every packed file's hash, and every scene, prefab and bytecode file loaded from the package.

{% hint style="info" %}
**A SHA-256 is not a signature.** It detects a damaged or replaced file. Anyone who can change a game's files can also change its `build.json`, so the hashes prove nothing about who made a build. Nothing is signed yet.
{% endhint %}

Games built by 0.1.2 (`build.json` version 1, with a `data\` folder) keep working with the executable they shipped with; `package verify` checks their file list.
