# System requirements

> **Available since:** 0.1.0 · **Platforms:** Windows x64

| Item | Requirement |
|---|---|
| Operating system | Windows 11 x64 (tested). Windows 10 x64 is expected to work but is untested. |
| GPU | Direct3D 12, or Vulkan 1.3 with dynamic rendering and synchronization2 |
| Tested hardware | NVIDIA GeForce RTX 4060 Laptop GPU and Intel UHD Graphics (since 0.2.0), Intel Core i7-13650HX, 16 GB RAM |

## Extra tools for some commands

| Command | Needs |
|---|---|
| `zovex build` of a ZovexScript game | Nothing besides the release: it uses a precompiled runtime (since 0.1.3). See [Build & Distribution overview](../building/overview.md). |
| Building Rust code in Rust and mixed projects, and their game builds | A Rust toolchain (`stable-x86_64-pc-windows-msvc`, rust-version 1.88 or newer; tested with 1.99.1). Not needed for ZovexScript projects. See [Rust native code](../programming/rust.md). |
| `zovex build --from-source` | The engine source tree and a Rust toolchain (engine developers only) |
| `zovex shader` for DXIL | The Windows SDK (it contains the official `dxc` compiler) |
| `zovex shader` for SPIR-V | The Vulkan SDK |

The engine's built-in shaders are precompiled, so running the editor, the CLI or a game needs neither SDK.

## Players of your games

A game built with Zovex Engine needs Windows 10 or 11 (x64) and a graphics driver with Direct3D 12 (feature level 11_0 or higher) or Vulkan 1.3. It needs no Visual C++ Redistributable, no engine installation and no internet connection ([Standalone distribution](../building/distribution.md)).

## Not supported

- macOS, Linux, mobile and consoles.
- GPUs without Direct3D 12 or Vulkan 1.3.
- Two graphics units of one computer have been tested so far. Results on other hardware, such as cards of AMD, are unknown.
