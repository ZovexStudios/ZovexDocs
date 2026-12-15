# Native code trust

> **Available since:** 0.1.2 · **Platforms:** Windows x64

Native code (a project's Rust module and native plugins) runs with your user rights. A project you download could contain harmful native code, so the engine never loads or builds it on its own: **you decide, per project and per file.**

## What needs your decision

| Action | What you trust | Where |
|---|---|---|
| Building a project's Rust code | "Trust builds of this project": building runs the project's own Rust code (build scripts, macros) | **Project → Native**, or `zovex native trust --builds` |
| Loading a project's module | The exact library file, by its SHA-256 | Recorded automatically when you build with trusted builds; or **Project → Native → Trust current library**, or `zovex native trust` |
| Loading a native plugin | The plugin's exact DLL, by its SHA-256 | **Project → Plugins → Trust and load**, or `zovex native trust --plugin <id>` |

ZovexScript and script plugins are sandboxed and need no trust.

## How it works

- Decisions are stored for your Windows user in `%LOCALAPPDATA%\ZovexEngine\native_trust.json`, never in the project. A project cannot mark itself as trusted, and copying a project to another machine does not copy the trust.
- Each decision is for one project folder and one exact file content (SHA-256). If the library changes, for example after someone edits it, it is not loaded until it is trusted again.
- Before loading, the engine copies the library into the project's `.zovex\native\` folder, checks the copy's hash, and loads only that copy. Rebuilding while the editor runs is therefore safe.
- **Revoke trust** (Project → Native) or `zovex native untrust` removes every decision for the project.

## MCP clients

An MCP client such as Claude Code **cannot grant trust**: no command does that.

- `native_status` (permission `read`) shows the state.
- `native_build`, `native_reload` and `game_build` are dangerous commands: they need `allow_dangerous` in the project's MCP settings **and** your trust decisions. See [Permissions and safety](../mcp/permissions.md).

## Game builds

`zovex build` (and the editor's Build section, and `game_build`) uses the same decisions: it builds a project's Rust code only if you trust builds of the project, and packs a native plugin only if you trust that plugin's library. Otherwise the build stops, or leaves the plugin out, and says why.

A game build contains its native module and lists it, with its SHA-256, in `build.json`. At start, the game loads only native libraries whose hash matches that list. If its native module is missing or was changed, the game does not start; it shows the reason.

This detects changed or damaged files. It is not a signature: it does not prove who built the game.

## Recommendations

- Read a project's `native\` folder and its plugins before you trust them.
- Trust builds only for projects whose source you control.
- Keep `allow_dangerous` off for MCP unless you need a client to build native code.
