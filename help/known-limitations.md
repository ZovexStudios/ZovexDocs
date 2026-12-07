# Known limitations

As of Zovex Engine 0.1.3:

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
| Builds | Windows x64 only; precompiled runtimes contain every module (switching one off does not shrink the executable); no asset conversion, package compression or encryption; no executable icon or version resource; output not code-signed ([Build troubleshooting](../building/troubleshooting.md#current-limitations)) |
| Hub | No distribution server; local repositories only |
| Plugins | Native plugins are not sandboxed; they load only after you trust them |
| Native code | Rust code is not sandboxed; behaviours only (no native systems or custom components); no reload while playing; the SDK comes only with the release (`sdk\` and the copy in each project) |
| Signing | Release binaries are not code-signed |
