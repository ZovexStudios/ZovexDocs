# Assets and the build cache

> **Available since:** 0.1.3 · **Platforms:** Windows x64

## What is packed

A build packs what the game needs, not the whole project folder. It starts at the project's startup scene (`main_scene`) and follows:

- `MeshRenderer.mesh` and `MeshRenderer.texture`;
- `SpriteRenderer.texture`;
- `Script.path`, with every file the script imports;
- prefabs, with everything their entities use (since 0.1.5);
- scenes, prefabs, textures and meshes that a script names by their whole path, as in `scene.load("scenes/level2.zxscene")` (since 0.1.5);
- the native module that `NativeBehaviour` components use.

Files reached this way, plus what the project's `build.include` adds ([Building a game](game-builds.md#project-settings-for-builds)), go into the package. Every other project file is listed as unused and not packed. A file a scene names that does not exist stops the build, with the scene that names it.

A path that a script puts together while the game runs, or that only Rust code names, is not found this way: list such files in `build.include`.

```powershell
zovex build plan --project C:\Games\MyGame   # packed files by kind, unused files, problems
```

## Cooking

Every asset is checked before it is packed:

- scenes and prefabs load into a world with the engine's components;
- PNG textures decode;
- OBJ meshes parse;
- the project file parses;
- scripts compile to verified bytecode ([Packages and build.json](packages.md#script-bytecode)).

A file that fails a check stops the build, and the message names the file. Files are packed unchanged: there is no format conversion. Importing FBX and glTF, texture compression, audio and animation are planned for later versions.

## The build cache

Checked assets and compiled bytecode are kept in `.zovex\build-cache\` inside the project, so the next build only redoes what changed.

An entry is found by a SHA-256 over:

- the engine version (which fixes the script compiler);
- the cooker and bytecode versions and the platform;
- the asset's path, kind and content;
- for a script, every file it imports, with its SHA-256.

File dates play no part. The configuration and the backend are not part of the key either, because no packed file depends on them: switching between Debug and Shipping, or Direct3D 12 and Vulkan, reuses the cache.

When an entry is read, its recorded hash is checked, and cached bytecode is verified again before use. A damaged entry is rebuilt. Executables and native libraries never come from the cache. The cache lives in the project, so it is as trustworthy as the project folder itself.

```powershell
zovex cache info --project C:\Games\MyGame       # entries and size
zovex cache validate --project C:\Games\MyGame   # checks every entry, removes damaged ones
zovex cache clear --project C:\Games\MyGame      # deletes .zovex\build-cache and nothing else
zovex build --clean --project C:\Games\MyGame    # empties the cache, then builds and fills it again
zovex build --no-cache --project C:\Games\MyGame # neither reads nor writes it
```

The cache has no size limit; `cache info` shows its size and `cache clear` empties it. Clearing the cache never touches your assets, scenes, scripts or builds.

## Incremental builds

| What changed | What the next build redoes |
|---|---|
| Nothing | Every asset comes from the cache |
| One script | That script |
| A script that others import | It and every script that imports it |
| One texture, mesh or prefab | That file |
| A material or a component value | The scene that holds it |
| A scene that references a new file | The scene and the new file |
| Rust code in `native/` | cargo rebuilds the module; no packed file changes |
| Configuration or backend | Nothing: the cache is reused |
| Engine version | Everything |
| A deleted asset | The build stops and names the scene that still uses it |

A clean build and an incremental build produce the same package, byte for byte.
