# Hub start screen

> **Available since:** 0.1.0 (these pages since 0.1.4) · **Platforms:** Windows x64

`zovex_editor.exe` without a project opens the Hub. The Hub is part of the editor and the CLI; there is no separate Hub application ([Hub, packages and versions](../hub/overview.md)).

## Home

- **New project**, **Open project…** (the folder of a project) and **Add engine version…** (the folder of another release).
- **Recent projects**, **Installed versions** and **Templates**: the first entries of the other pages.
- **What's new:** the last releases, with links to these docs. The list is part of the program; nothing is loaded from the internet.
- **System status:** the graphics API and card in use, how many of the four [game runtimes](../building/runtimes.md) are there and pass their verification, and the version of cargo (only Rust code needs it).

## Projects

The recent projects, the same list as `zovex hub projects`, as cards with a picture of the scene, the engine version, the language and the folder. The search narrows them. The **…** of a card has **Open**, **Show in folder** and **Remove from list**, which leaves the files where they are.

The picture is written to `.zovex\thumbnail.png` in the project when the editor closes in edit mode.

A project opens only if its project file loads. Otherwise the Hub shows the error.

## Engine versions

The engines on this computer. **Add engine version…** puts the folder of an unpacked release on the list, and **Launch** starts its editor.

{% hint style="warning" %}
Launch runs a program with your rights, and the Hub does not verify it. Add only releases you trust.
{% endhint %}

The page also shows the precompiled runtimes, the SDK version and the packages installed by the Hub. Everything comes with a release; there is no download server.

## Templates

A new project from the 2D, 3D or Empty template, in ZovexScript, Rust (native) or Mixed. The native choices say that a Rust toolchain is needed and that native code is not sandboxed ([Choosing a language](../programming/overview.md)). The page shows the folder it will create, or why it cannot, while you type.

## Limitations

- No downloads, updates, accounts or marketplace.
- The picture of a project changes only when the editor closes.
