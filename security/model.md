# Security model

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Area | Protection |
|---|---|
| Commands | Every change goes through the command layer: permission check, schema validation, undo record, audit log entry |
| MCP | Only the permissions the project grants; dangerous commands refused by default; every call audited ([Permissions and safety](../mcp/permissions.md)) |
| Files | Paths stay inside the project; the project file and `.zovex\` cannot be written or deleted through asset commands, and `.zovex\` (audit log, bridge token) cannot be read through them, whatever the spelling or case of the path |
| Live editor bridge | Local connections only, random per-session token, at most 4 clients ([Live editor bridge](../mcp/live-editor.md)) |
| ZovexScript | No file, network or process access; instruction budget per call ([Limits and safety](../zovexscript/limits.md)) |
| Script plugins | Sandboxed: only `log`, 1M instructions per call, `read` permission |
| Native plugins | **Not sandboxed.** Full rights of the engine process. Since 0.1.2 loaded only after you trust the exact DLL ([Native plugins](../plugins/native.md)) |
| Rust native code | **Not sandboxed.** Built and loaded only after your decision per project and per file (SHA-256), stored in your user profile, never in the project; MCP cannot grant it ([Native code trust](../programming/native-trust.md)) |
| Game builds | Load only native libraries listed in `build.json` with a matching SHA-256; a missing or changed native module stops the game from starting |
| Packages | ECDSA P-256 signatures and per-file SHA-256, verified before an atomic install |
| Cryptography | Windows CNG only; the engine implements no cryptography itself |
| Licenses | Verified offline; no production issuer key exists |
| Binaries | Release binaries are **not code-signed** |

## What this means for you

- Trust native code (Rust modules and native plugins) only from sources you trust, after reviewing it.
- Keep `allow_dangerous` off unless you need it.
- Check release archives against their `SHA256SUMS.txt`.
