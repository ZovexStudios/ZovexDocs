# Native plugins

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · plugin ABI version 1

{% hint style="danger" %}
**Native plugins are fully trusted code.** They run inside the engine process with all of its rights: they can read and write any file the user can, use the network and start programs. Manifest permissions only limit which engine commands a plugin may register; they are **not** an operating-system sandbox. Since 0.1.2 a native plugin loads only after you trust its exact DLL for the project ([Native code trust](../programming/native-trust.md)). Trust only native plugins whose source you trust.
{% endhint %}

## Manifest

```json
{
  "id": "zovex.example",
  "name": "Example Plugin",
  "version": "1.0.0",
  "engine": ">=0.1.0",
  "abi": 1,
  "kind": "native",
  "library": "example_plugin",
  "dependencies": ["zovex.core"],
  "permissions": ["read"],
  "provides": ["text statistics"],
  "mcp_tools": ["example_text_stats"]
}
```

`library` is the DLL name without `.dll`, in the plugin folder.

## C ABI version 1

The ABI is plain C data, so a plugin can be written in any language that can export C functions.

```c
// The one exported symbol:
const PluginInfo* zovex_plugin_entry(void);

typedef struct { const uint8_t* ptr; size_t len; } ZxStr;   // UTF-8, borrowed

struct PluginInfo {
    uint32_t abi_version;                   // 1
    ZxStr id, version;
    int32_t (*init)(const HostApi* host);   // 0 = ok; `host` is valid only during init
    void    (*update)(float dt);            // optional: every frame while playing
    void    (*shutdown)(void);
};

struct HostApi {
    uint32_t abi_version;
    void*    host;
    void    (*log)(void* host, uint32_t level, ZxStr message);
    int32_t (*register_command)(void* host, const CommandDesc* desc);
};

struct CommandDesc {
    ZxStr name, description, input_schema_json, permission;   // permission: read, scene.write, ...
    int32_t (*handler)(void* user, ZxStr args_json, OwnedBuf* out);  // 0 = ok; otherwise `out` holds the error
    void*   user;
};
```

A command handler receives its arguments as JSON text and returns JSON text in an `OwnedBuf`. The buffer carries its own `free` function, so memory is always released by the side that allocated it.

## Example plugin

Release archives include `plugins\example_plugin`, written in Rust. It registers `example_text_stats`, which counts the characters, words and lines of a text.

1. Copy `plugin.zxplugin` and `example_plugin.dll` to `<project>\plugins\zovex.example\`.
2. Trust the DLL for this project, after checking where it came from:

   ```powershell
   zovex native trust --plugin zovex.example --project C:\Games\MyGame
   ```

3. Run:

   ```powershell
   zovex call example_text_stats '{"text": "hello plugin world"}' --project C:\Games\MyGame
   ```

   ```json
   {"characters": 18, "words": 3, "lines": 1, "calls": 1, "frames_seen": 0}
   ```

Once loaded, `example_text_stats` is also an MCP tool.

## In game builds

A game build packs a native plugin of the project only if you trust its library on the building computer; otherwise the build leaves it out and says so. The plugin is copied to `plugins\<id>\` in the build, listed in `build.json` with its SHA-256 and plugin ABI, and the game loads it only if the hash matches. See [Building a game](../building/game-builds.md#native-plugins).

## Limitations

- No sandboxing or code signing for native plugins. The trust decision checks the file's SHA-256, not who made it.
- Unloading frees the plugin's commands; the DLL must not keep threads running after `shutdown`.
