# Known limitations

As of Zovex Engine 0.1.1:

| Area | Limitation |
|---|---|
| Availability | Private development; no public download or license terms |
| Platforms | Windows x64 only; tested on one GPU model (RTX 4060 Laptop) |
| Rendering | No ray-traced passes, global illumination, skinned meshes or particles; one directional light; no point-light shadows |
| Upscalers | NVIDIA DLSS, AMD FSR and Intel XeSS unavailable (SDKs not integrated) |
| Physics | Axis-aligned boxes and spheres only; no continuous collision detection, joints or mesh colliders |
| Systems | No audio, animation or networking |
| Assets | PNG textures and OBJ meshes only |
| Scripting | Scripts can change only their own entity's components |
| Editor | Single selection, no docking, no asset thumbnails, no undo inside the script editor, fixed camera bindings |
| Builds | Need the engine source and a Rust toolchain; output not code-signed |
| Hub | No distribution server; local repositories only |
| Plugins | Native plugins are not sandboxed and load automatically with the project |
| Signing | Release binaries are not code-signed |
