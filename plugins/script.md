# Script plugins

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Script plugins add commands written in ZovexScript. They run in the sandboxed VM, so unlike native plugins they cannot reach files, the network or other programs. Like all plugins, they are loaded automatically when the project opens.

## Manifest

```json
{
  "id": "greeter",
  "version": "1.0.0",
  "engine": ">=0.1.0",
  "abi": 1,
  "kind": "script",
  "script": "greeter.zescript",
  "permissions": ["read"],
  "mcp_tools": ["greeter_hello"],
  "commands": [{"name": "greeter_hello", "description": "Greets", "function": "hello"}]
}
```

## Script

Each command maps to a function `fn(args: string) -> string`. The argument and the result are JSON text.

```zescript
fn hello(args: string) -> string {
    log("hello called");
    return "{\"greeting\": \"hello\", \"args\": " + args + "}";
}
```

## Sandbox

- Only `log` is available: no entity, scene, file or input access.
- Each call has a budget of 1,000,000 instructions; an endless loop returns an `instruction limit` error.
- Script plugin commands always have the `read` permission.
