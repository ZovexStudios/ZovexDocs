# Security model

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Area | Protection |
|---|---|
| Commands | Every change goes through the command layer: permission check, schema validation, undo record, audit log entry |
| MCP | Only the permissions the project grants; dangerous commands refused by default; every call audited ([Permissions and safety](../mcp/permissions.md)) |
| Files | Paths stay inside the project; the project file and hidden files and folders (`.zovex\`, `.git\`, `.mcp.json` and the like, since 0.1.7) cannot be written, deleted or moved through asset commands, and `.zovex\` (audit log, bridge token) cannot be read through them, whatever the spelling or case of the path. Paths on other computers (`\\server\share\…`) are refused before Windows is asked for them (since 0.1.5) |
| Live editor bridge | Local connections only, random per-session token, at most 4 clients ([Live editor bridge](../mcp/live-editor.md)) |
| ZovexScript | No network or process access, and no file access besides the [saved games](../gameplay/saved-games.md) of the game itself; instruction budget per call ([Limits and safety](../zovexscript/limits.md)) |
| Script plugins | Sandboxed: only `log`, 1M instructions per call, `read` permission |
| Crash reports and recordings | Stay on the computer; the engine sends nothing ([Crash reports](../resources/crash-reports.md)) |
| Native plugins | **Not sandboxed.** Full rights of the engine process. Since 0.1.2 loaded only after you trust the exact DLL ([Native plugins](../plugins/native.md)) |
| Rust native code | **Not sandboxed.** Built and loaded only after your decision per project and per file (SHA-256), stored in your user profile, never in the project; MCP cannot grant it ([Native code trust](../programming/native-trust.md)) |
| Game builds | Use a precompiled runtime only after checking its hashes, engine version, architecture and imports; build Rust code and pack native plugins only after your trust decision; replace an output folder only when it holds a previous build ([Building a game](../building/game-builds.md#the-output-folder)) |
| Shipped games | Load the package only if it matches `build.json`, check every file's SHA-256 when reading it, load only native libraries listed with a matching SHA-256; scripts run as verified bytecode ([Standalone distribution](../building/distribution.md#security-of-a-shipped-game)) |
| Other engine versions | The Hub starts the editor of a release folder that you added yourself, with your rights and without verifying it ([Hub start screen](../editor/start-screen.md#engine-versions)) |
| Saved games | Slot names cannot name a path, files are limited to 16 MB; **neither encrypted nor signed**: a player can read and change them |
| Packages | ECDSA P-256 signatures and per-file SHA-256, verified before an atomic install |
| Cryptography | Windows CNG only; the engine implements no cryptography itself |
| Licenses | Verified offline; no production issuer key exists |
| Binaries | Release binaries, runtimes, game executables and native modules are **not code-signed**; SHA-256 values (`SHA256SUMS.txt`, `build.json`) detect damaged files but are not signatures |

## What this means for you

- Trust native code (Rust modules and native plugins) only from sources you trust, after reviewing it.
- Keep `allow_dangerous` off unless you need it.
- Check release archives against their `SHA256SUMS.txt`.
