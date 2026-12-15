# Live editor bridge

> **Available since:** 0.1.0 · **Platforms:** Windows x64

While a project is open in the editor, the editor listens on `127.0.0.1` on a random port and writes `.zovex\editor.json` with the port, a random token and its process id. It deletes the file when it closes.

`zovex mcp` finds this file and forwards tool calls to the editor:

- changes appear in the editor at once;
- they become part of the editor's undo history (`undo_history` lists its steps, since 0.1.4);
- they are audited with the caller `mcp`, under the same project permissions.

Calls that arrive while the user drags a value or a handle wait until the drag ends. Undo, redo and stopping play mode keep entity ids (since 0.1.4), so ids that a client holds stay valid.

## Safety

- The bridge only accepts connections from the local machine (`127.0.0.1`).
- Every request must carry the token from `editor.json`; a wrong token is refused.
- At most 4 clients can be connected at a time.
- `editor.json` lives in `.zovex\`, which asset commands cannot read or write through MCP.

## Limitations

- Anyone who can read files in the project folder can read the token. Keep projects in folders only you can access.
