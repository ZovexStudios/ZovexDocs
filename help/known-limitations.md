# Known limitations

As of Zovex Engine 0.2.0:

| Area | Limitation |
|---|---|
| Availability | Private development; no public download or license terms |
| Platforms | Windows x64 only; tested on two graphics units of one computer (RTX 4060 Laptop, Intel UHD Graphics), not on Windows 10 and not with a card of AMD |
| Rendering | No ray-traced passes, global illumination, image-based lighting or reflection probes; one directional light; point and spot lights cast no shadows, at most 16 at once; FXAA only, no TAA or MSAA ([Rendering overview](../rendering/overview.md#limitations)) |
| Upscalers | NVIDIA DLSS, AMD FSR and Intel XeSS unavailable (SDKs not integrated) |
| Physics | No continuous collision detection, joints, mesh or convex colliders, or sleeping; the character controller does not ride moving platforms ([Physics](../physics/overview.md#limitations)) |
| Systems | No networking |
| Animation | No root motion, inverse kinematics, layers, masks, events in clips or morph targets; blends by one parameter only ([Animation](../gameplay/animation.md#limitations)) |
| 2D | Tiles are not flipped, turned or animated; no one-way platforms or slopes; particles do not collide and cast no shadows ([Sprite sheets, tile maps and particles](../gameplay/2d.md#limitations)) |
| Audio | WAV files only, kept in memory; no effects on buses, reverb, Doppler effect or HRTF ([Audio](../gameplay/audio.md#limitations)) |
| Game UI | No text input, sliders, scroll views or clipping; no interface in the world; no kerning, joined letters or right-to-left text ([Game UI](../gameplay/game-ui.md#limitations)) |
| Assets | PNG and JPEG images, OBJ meshes and glTF 2.0 models; no FBX; no morph targets; images whose size is not a multiple of 4 are not compressed ([Materials, textures and models](../rendering/materials-and-models.md#limitations)) |
| Gameplay | Prefabs do not contain other prefabs; a message carries a name and one number; a scene loads in one go; gamepads through XInput only; one clock for the whole game; saved games are neither encrypted nor signed ([Gameplay overview](../gameplay/overview.md)) |
| Editor | One view at a time (Scene or Game); panels stay in the main window; moving a file and changing a material, sprite sheet or state machine file are not undo steps; no text selection or search in the script editor; fixed camera bindings; no screen reader support |
| A look inside | A recording holds at most 3,600 frames; a Rust behaviour is one part of it, and all plugins together are one; crash reports have no names for the engine's own functions ([Recordings](../resources/profiler.md#limits), [Crash reports](../resources/crash-reports.md#limitations)) |
| Builds | Windows x64 only; precompiled runtimes contain every module (switching one off does not shrink the executable); only textures are converted; no package compression or encryption; no executable icon or version resource; output not code-signed ([Build troubleshooting](../building/troubleshooting.md#current-limitations)) |
| Hub | No distribution server, updates, accounts or marketplace; local repositories only; other engine versions are started without verification |
| Plugins | Native plugins are not sandboxed; they load only after you trust them |
| Native code | Rust code is not sandboxed; behaviours only (no native systems or custom components); no reload while playing; the SDK comes only with the release (`sdk\` and the copy in each project) |
| Signing | Release binaries are not code-signed |
