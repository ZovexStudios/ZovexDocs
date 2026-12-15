# Choosing a language

> **Available since:** 0.1.2 · **Platforms:** Windows x64

A project's gameplay code can be written in **ZovexScript**, in **Rust**, or in both. You choose when you create the project; the choice is stored as `language` in `project.zxproject`.

| Language | `language` | Engine modules | Code lives in | Needs |
|---|---|---|---|---|
| ZovexScript (default) | `zovexscript` | `zovex.script` | `scripts\*.zescript` | Nothing extra |
| Rust (native) | `rust` | `zovex.native` | `native\` (a Rust crate) | A Rust toolchain |
| Mixed | `mixed` | `zovex.script` and `zovex.native` | both | A Rust toolchain |

Projects created before 0.1.2 have no `language` key and are ZovexScript projects.

## How they differ

| | ZovexScript | Rust (native) |
|---|---|---|
| Safety | **Sandboxed.** No file, network or process access; an instruction budget per call | **Not sandboxed.** Runs inside the engine process with your user rights |
| Loading | Compiled by the engine; loads automatically | Built with cargo into a DLL; loads only after you trust it ([Native code trust](native-trust.md)) |
| Iteration | Hot reload while playing | Rebuild and reload in edit mode; no reload while playing |
| What it can do | Its own entity's components, plus the [engine API](../zovexscript/engine-api.md) | Per-entity behaviours with access to entities, transforms, input, time and physics ([Rust native code](rust.md)) |
| Speed | Bytecode VM | Machine code. In a benchmark that ran the same behaviour on every entity, a frame's update took about 1.7× less time with Rust at 1,000 and 10,000 entities |

{% hint style="info" %}
ZovexScript is the recommended default. Choose Rust when you need the speed or the language, and only for code you write or review yourself.
{% endhint %}

## Creating a project

- **Editor:** the Templates page of the [start screen](../editor/start-screen.md#templates) has the choice of language: ZovexScript, Rust (native) or Mixed: ZovexScript + Rust. The native choices show that a Rust toolchain is needed and that native code is not sandboxed.
- **CLI:**

  ```powershell
  zovex new C:\Games\MyRustGame --template 3d --language rust
  zovex new C:\Games\MyMixedGame --template 2d --language mixed
  ```

The Empty, 2D and 3D templates exist in every language:

| Template | ZovexScript | Rust | Mixed |
|---|---|---|---|
| 3D | `Rotator` script spins the cube | `Rotator` spins the cube; `Kicker` kicks the ball with Space | `Rotator` script and `Kicker` in Rust |
| 2D | `Player` script: move with WASD or the arrow keys | `Player` and `CameraFollow` | `Player` script and `CameraFollow` in Rust |
| Empty | no scripts | a `Spinner` behaviour in `lib.rs`, not attached to any entity | the same as Rust |

## Mixed projects

ZovexScript and Rust work on the same entities in the same frame. While playing, each frame runs:

1. ZovexScript `on_update`, then Rust `on_update`;
2. for each fixed step: ZovexScript `on_fixed_update`, Rust `on_fixed_update`, then physics.

Within each language, entities run in a fixed order. Both languages read and write the same components, so a value one of them writes is what the other reads in its next callback.

## Limitations

- Rust code is not sandboxed, and native modules are not code-signed.
- Rust gameplay is per-entity behaviours only: no native systems or custom components yet.
- The Rust SDK is shipped inside each Rust project (`native\sdk\`). It is not distributed separately.
