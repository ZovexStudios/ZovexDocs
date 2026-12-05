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
| `bin\zovex_game.exe` | The game runtime |
| `samples\` | A 2D and a 3D sample project |
| `plugins\example_plugin\` | An example native plugin (DLL, manifest and source) |
| `docs\`, `RELEASE_NOTES.md`, `THIRD_PARTY_NOTICES.md` | Documentation and notices |
| `README-FIRST.txt` | Quick start |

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

   It prints the engine version, the compiled modules and the detected hardware.

## Uninstalling

Delete the folder. Per-user data lives in two places under `%LOCALAPPDATA%`:

- `ZovexHub\`: the recent-projects list and Hub packages;
- `ZovexEngine\`: editor preferences.

Delete them too if you want to remove everything.
