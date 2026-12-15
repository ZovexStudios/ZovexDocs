# Hub, packages and versions

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The Hub manages your projects, engine versions and packages. It consists of the editor's [start screen](../editor/start-screen.md) and the `zovex hub` commands. There is no separate Hub application.

{% hint style="info" %}
There is **no distribution server**. The Hub never downloads from the internet; packages come from local repository folders.
{% endhint %}

Hub state is stored in `%LOCALAPPDATA%\ZovexHub`. Use `--hub-root <dir>` (CLI) or `ZOVEX_HUB_ROOT` (editor) to choose another folder.

## Commands

```
zovex hub projects | add-project <dir> | remove-project <dir>
zovex hub runtimes                         # engine version, game runtimes, missing configurations, SDK
zovex hub keygen --out <name>              # local TEST key pair
zovex hub trust <key.public.hex>
zovex hub pack <dir> --name N --version V --kind engine|template|plugin|game --key <private.hex> --out <file.zxpkg>
zovex hub publish <file.zxpkg> --repo <dir>
zovex hub available --repo <dir>
zovex hub install <name> --repo <dir> [--version V]
zovex hub installed
zovex hub use <name> <version> | rollback <name> | uninstall <name> <version>
zovex hub license [--file <license.json>]
```

## Runtimes and SDK of the installation

`zovex hub runtimes` (since 0.1.3) reports what the installed engine can build with:

- the engine version and platform (`windows-x64`);
- each configuration's precompiled runtime: where it was found, whether it passed verification, and its backends, modules, features, native ABI and size;
- missing configurations;
- the Rust SDK version that new Rust and mixed projects get, and the release's `sdk\` copy.

Runtimes and the SDK come with the release. There is no download server, so nothing is downloaded or updated online. See [Precompiled runtimes](../building/runtimes.md).

## Engine versions

Since 0.1.4 the start screen lists other releases on your computer ([Hub start screen](../editor/start-screen.md#engine-versions)). You add the folder of an unpacked release, and the Hub remembers it in `engines.json` in its state folder. **Launch** starts the editor of that release with your rights. Nothing is verified first, because releases are not code-signed: add only releases you trust.

Taking a release off the list does not delete its files.

## Packages (`.zxpkg`)

A package contains a manifest and the files. The manifest lists every file with its SHA-256 and is signed with ECDSA P-256 through Windows CNG.

Installing a package:

1. **Fetch** from the repository, resuming an interrupted copy; check the whole-file SHA-256 against the repository index.
2. **Verify the signature** against your trusted publisher keys; unknown publishers are refused.
3. **Check paths:** no `..`, absolute paths or drive letters.
4. **Extract** to a staging folder and verify every file's SHA-256; on any mismatch nothing changes.
5. **Swap into place** atomically.
6. **Activate.** Older versions stay installed side by side; `use` switches, `rollback` returns to the previous version.

## Limitations

- No online repository or automatic updates.
- `keygen` creates local test keys only. No ZOVEX Studios publisher key is distributed.
