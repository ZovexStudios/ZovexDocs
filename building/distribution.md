# Standalone distribution

> **Available since:** 0.1.3 · **Platforms:** Windows x64

## What to give players

The whole build folder, unchanged:

```
MyGame.exe
game.zxpak
build.json
THIRD_PARTY_NOTICES.md
native\mygame_native.dll      Rust and mixed games
plugins\<plugin>\...          packed native plugins
```

The folder is portable: it contains no absolute paths, and the game finds its files next to the executable. Builds were tested in folders whose names contain spaces, Turkish letters and other Unicode characters.

Players need:

- Windows 10 or 11, x64;
- a graphics driver with Direct3D 12 (feature level 11_0 or higher) or Vulkan 1.3.

They do **not** need the Visual C++ Redistributable, an engine installation, a Rust toolchain or an internet connection.

Zip the folder, or use an installer of your choice: the engine does not make installers. There is no distribution server, store or marketplace connection in Zovex Engine.

## Saved games

A game that uses [saved games](../gameplay/saved-games.md) writes them to `%LOCALAPPDATA%\ZovexGames\<game>\saves\` in the player's profile, not into its own folder. They stay when the player deletes the game's folder or replaces it with a newer build.

## Security of a shipped game

- **Integrity checks at start.** The game loads its package only if the package manifest matches `build.json`, checks each file's SHA-256 when it reads it, and loads only native libraries listed in `build.json` with a matching SHA-256. If something does not match, it does not start.
- **Not code-signed.** Neither the engine nor its runtimes, game executables or native modules are signed, so Windows SmartScreen may warn players. Signing your game is up to you.
- **Hashes are not signatures.** They detect damaged or replaced files, not who made them ([Packages and build.json](packages.md)).
- **Native code is not sandboxed.** A Rust module runs with the player's rights, like any program. The engine builds it only after your trust decision, ships exactly the library it built, and checks that it is a Windows x64 DLL ([Native code trust](../programming/native-trust.md)).
- **Bytecode is not protection.** Scripts ship as bytecode, which can be disassembled; script sources are left out unless you ask for them.
- **Paths of your computer.** A build warns when a file of the output contains a path of the computer that built it (the project folder or your user profile, for example). Native modules are compiled with these paths remapped; a warning usually means a dependency outside them.

## Third-party notices

Every game executable contains the Rust standard library and the Microsoft C runtime (linked statically). The runtime's `THIRD_PARTY_NOTICES.md` is copied into every build:

- the Rust standard library is licensed under Apache-2.0 or MIT, at the user's option; Zovex Engine uses it under the MIT licence. The file contains the MIT licence text and the Unicode licence of the standard library's Unicode tables;
- the Microsoft C runtime is covered by the Microsoft Software License Terms of Visual Studio. These terms were not reviewed in detail for this release: check them before you distribute a game commercially.

Keep `THIRD_PARTY_NOTICES.md` next to the executable when you distribute the game, and add the notices of anything else you ship.
