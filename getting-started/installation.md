# Installation

> **Available since:** 0.1.0 · **Platforms:** Windows x64

{% hint style="warning" %}
Zovex Engine is not publicly distributed. Internal builds are shared by ZOVEX Studios as a ZIP archive. The binaries are **not code-signed**, so Windows SmartScreen may warn before the first start.
{% endhint %}

## Contents of a release archive

| Path | Contents |
|---|---|
| `bin\zovex.exe` | The command-line tool ([CLI reference](../cli/reference.md)) |
| `bin\zovex_editor.exe` | The editor ([Editor overview](../editor/overview.md)) |
| `runtimes\windows-x64\` | Precompiled game runtimes: `debug`, `development`, `test`, `shipping` (since 0.1.3; [Precompiled runtimes](../building/runtimes.md)) |
| `sdk\` | The Rust SDK and the game module ABI definitions, as source ([Rust native code](../programming/rust.md#versions)) |
| `samples\` | ZovexScript 3D and 2D, Rust 3D and 2D, and Mixed 2D sample projects |
| `plugins\example_plugin\` | An example native plugin (DLL, manifest and source) |
| `docs\`, `RELEASE_NOTES.md`, `CHANGELOG.md`, `SECURITY.md`, `THIRD_PARTY_NOTICES.md` | Documentation and notices |
| `README-FIRST.txt` | Quick start |
| `SHA256SUMS.txt` | The SHA-256 of every other file in the folder |

## Steps

1. Check the archive against the `SHA256SUMS.txt` that comes with it:

   ```powershell
   Get-FileHash .\ZovexEngine-<version>-windows-x64.zip -Algorithm SHA256
   ```

2. Extract the archive to any folder, for example `C:\Zovex`. Nothing is written to the registry or system folders.
3. Optional: add `C:\Zovex\bin` to your `PATH`, so you can type `zovex` anywhere.
4. Check that it runs:

   ```powershell
   zovex info
   ```

   It prints the engine version, the compiled modules and the detected hardware. `zovex runtime list` checks the game runtimes.

The Rust and Mixed samples include their built module, compiled from the sample's own source. Like any native code, it loads only after you trust it (`zovex native trust --project <sample>`).

## Uninstalling

Delete the folder. Per-user data lives in these places under `%LOCALAPPDATA%`:

- `ZovexHub\`: the lists of recent projects and engine versions, and Hub packages;
- `ZovexEngine\`: editor preferences, your trust decisions for native code, and [crash reports](../resources/crash-reports.md) of the Hub and the CLI (since 0.2.0);
- `ZovexGames\`: saved games and crash reports of the games that you built and played.

Delete them too if you want to remove everything.
