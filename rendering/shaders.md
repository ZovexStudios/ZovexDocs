# Shaders

> **Available since:** 0.1.0 · **Platforms:** Windows x64

Shaders are written in HLSL and compiled with the official DirectX Shader Compiler (`dxc`):

- to **DXIL** for Direct3D 12 (dxc from the Windows SDK);
- to **SPIR-V** for Vulkan (dxc from the Vulkan SDK).

The engine's own shaders are precompiled, so games and the editor need neither SDK.

## Compiling your own shaders

```powershell
zovex shader shaders\water.hlsl --stage pixel --entry main --target both --out build\shaders --project C:\Games\MyGame
```

| Option | Values |
|---|---|
| `--stage` | `vertex`, `pixel`, `compute` |
| `--entry` | Entry point name (default `main`) |
| `--target` | `dxil`, `spirv`, `both` |
| `--out` | Output folder |

The `shader_compile` command does the same for one `.hlsl` file inside the project. It is available in the editor's **Project → Shaders** section and to MCP clients that have the `build` permission.

## Compiler lookup

| Target | Where `dxc` is searched |
|---|---|
| DXIL | The Windows SDK (`Windows Kits\10\bin`), or the `ZOVEX_DXC_DXIL` environment variable |
| SPIR-V | `%VULKAN_SDK%\Bin`, or the `ZOVEX_DXC_SPIRV` environment variable |

If a compiler is missing, the command fails with a message that names the SDK to install.

## Limitations

- Custom shaders can be compiled, but scene materials cannot use them yet; the renderer uses its built-in shaders.
