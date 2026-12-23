# Versioning

Zovex Engine follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html): `MAJOR.MINOR.PATCH`.

- While the version is `0.x`, a minor version may break compatibility. Every break is listed under **Compatibility** in the release notes.
- Patch versions (`0.1.1`, `0.1.2`, …) add focused features and fixes without breaking project, scene, script, plugin or package formats.
- A project asks for the engine it was made with. Since 0.2.0 it can be [taken over](../getting-started/upgrading.md) to a newer one.
- Each release is tagged `vX.Y.Z`. Tags are never moved or deleted.

## Versions in these docs

Every page carries an **Available since** line: the first version that has the feature. The docs describe the version named on the [Welcome](../README.md) page; features of newer versions are not documented before they are released.

## File format versions

| Format | Version |
|---|---|
| Project file (`project.zxproject`) | 1 |
| Scene (`.zxscene`) | JSON, since 0.1.0 |
| Prefab (`.zxprefab`) | 1 (since 0.1.5) |
| Saved game (`.zxsave`) | 1 (since 0.1.5) |
| Material file (`.zxmat`) | 1 (since 0.1.7) |
| State machine (`.zxanim`) | 1 (since 0.1.9) |
| Sprite sheet (`.zxsheet`) | 1 (since 0.1.9) |
| Native plugin ABI | 1 |
| Game module ABI (Rust native code) | 1.6 (since 0.2.0); modules of 1.5 (0.1.9), 1.4 (0.1.8), 1.3 (0.1.6, 0.1.7), 1.2 (0.1.5), 1.1 (0.1.3, 0.1.4) and 1.0 (0.1.2) still load |
| Package (`.zxpkg`) | 1 |
| Build manifest (`build.json`) | 2 (since 0.1.3; 0.1.2 wrote 1) |
| Game package (`game.zxpak`) | 2 (since 0.1.3) |
| Runtime manifest (`runtime.json`) | 1 (since 0.1.3) |
| Script bytecode | format 1, VM 1 (since 0.1.3) |
| Recording of the profiler (`.zxprofile`) | 1 (since 0.2.0) |
| Editor preferences | 1 (since 0.1.1) |
