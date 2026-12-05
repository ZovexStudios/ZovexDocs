# Setting up Claude Code

> **Available since:** 0.1.0 · **Platforms:** Windows x64

```powershell
zovex mcp-config --project C:\Games\MyGame
```

This writes `C:\Games\MyGame\.mcp.json`:

```json
{
  "mcpServers": {
    "zovex": {
      "type": "stdio",
      "command": "C:\\Zovex\\bin\\zovex.exe",
      "args": ["mcp", "--project", "C:\\Games\\MyGame"]
    }
  }
}
```

1. Start Claude Code in the project folder.
2. Approve the project-scoped `zovex` server when asked. `claude mcp list` shows it.
3. Ask for something concrete, for example: *"Add a red sphere above the cube, save the scene and show me a screenshot."*

Every call is checked against the project's [MCP permissions](permissions.md) and written to `.zovex\audit.log`. With the editor open, the edits appear in the editor immediately.

## Other MCP clients

Any client that can start a stdio MCP server works. Use the same command and arguments as in `.mcp.json`.
