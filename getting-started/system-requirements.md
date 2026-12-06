# System requirements

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Item | Requirement |
|---|---|
| Operating system | Windows 11 x64 (tested). Windows 10 x64 is expected to work but is untested. |
| GPU | Direct3D 12, or Vulkan 1.3 with dynamic rendering and synchronization2 |
| Tested hardware | NVIDIA GeForce RTX 4060 Laptop GPU, Intel Core i7-13650HX, 16 GB RAM |

## Extra tools for some commands

| Command | Needs |
|---|---|
| `zovex build` (standalone game builds) | The engine source tree and a Rust toolchain (rust-version 1.88 or newer; tested with 1.99.1). See [Game builds](../building/game-builds.md). |
| Building Rust code in Rust and mixed projects | A Rust toolchain (rust-version 1.88 or newer; tested with 1.99.1). Not needed for ZovexScript projects. See [Rust native code](../programming/rust.md). |
| `zovex shader` for DXIL | The Windows SDK (it contains the official `dxc` compiler) |
| `zovex shader` for SPIR-V | The Vulkan SDK |

The engine's built-in shaders are precompiled, so running the editor, the CLI or a game needs neither SDK.

## Not supported

- macOS, Linux, mobile and consoles.
- GPUs without Direct3D 12 or Vulkan 1.3.
- Only one GPU model has been tested so far. Results on other hardware are unknown.
