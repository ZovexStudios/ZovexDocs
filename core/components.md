# Components reference

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The table is generated from the engine (`component_types`). Types:

| Type | JSON form |
|---|---|
| `vec2`, `vec3` | arrays of 2 or 3 numbers |
| `quat` | an `[x, y, z, w]` quaternion |
| `color` | `[r, g, b, a]` in linear 0–1 |
| `entity` | an entity id, or `null` for none (since 0.1.8) |
| `asset` | a project-relative path, or a built-in name such as `builtin:cube` |

<!-- generated:components:begin -->
| Component | Field | Type | Values |
|---|---|---|---|
| **Name** | `value` | string |  |
| **Transform** | `position` | vec3 |  |
|  | `rotation` | quat |  |
|  | `scale` | vec3 |  |
| **Parent** | `entity` | entity |  |
| **Camera** | `projection` | enum | `Perspective`, `Orthographic` |
|  | `fov` | float |  |
|  | `ortho_height` | float |  |
|  | `near` | float |  |
|  | `far` | float |  |
|  | `active` | bool |  |
|  | `clear_color` | color |  |
| **MeshRenderer** | `mesh` | asset |  |
|  | `material` | asset |  |
|  | `texture` | asset |  |
|  | `color` | color |  |
|  | `metallic` | float |  |
|  | `roughness` | float |  |
|  | `emissive` | color |  |
|  | `unlit` | bool |  |
|  | `visible` | bool |  |
| **SpriteRenderer** | `texture` | asset |  |
|  | `color` | color |  |
|  | `size` | vec2 |  |
|  | `pivot` | vec2 |  |
|  | `layer` | int |  |
|  | `pixel_art` | bool |  |
|  | `additive` | bool |  |
|  | `visible` | bool |  |
| **Tilemap** | `sheet` | asset |  |
|  | `cell_size` | vec2 |  |
|  | `tiles` | string |  |
|  | `color` | color |  |
|  | `layer` | int |  |
|  | `pixel_art` | bool |  |
|  | `visible` | bool |  |
|  | `collision` | bool |  |
|  | `collision_layer` | int |  |
| **ParticleEmitter** | `texture` | asset |  |
|  | `emitting` | bool |  |
|  | `rate` | float |  |
|  | `burst` | int |  |
|  | `looping` | bool |  |
|  | `duration` | float |  |
|  | `max` | int |  |
|  | `lifetime` | vec2 |  |
|  | `speed` | vec2 |  |
|  | `spread` | float |  |
|  | `area` | vec3 |  |
|  | `gravity` | vec3 |  |
|  | `drag` | float |  |
|  | `size` | vec2 |  |
|  | `end_size` | float |  |
|  | `color` | color |  |
|  | `end_color` | color |  |
|  | `angle` | vec2 |  |
|  | `spin` | vec2 |  |
|  | `additive` | bool |  |
|  | `local` | bool |  |
|  | `flat` | bool |  |
|  | `layer` | int |  |
|  | `visible` | bool |  |
| **Light** | `kind` | enum | `Directional`, `Point`, `Spot` |
|  | `color` | color |  |
|  | `intensity` | float |  |
|  | `range` | float |  |
|  | `shadows` | bool |  |
|  | `angle` | float |  |
|  | `inner_angle` | float |  |
| **Script** | `path` | asset |  |
|  | `enabled` | bool |  |
|  | `properties` | string |  |
|  | `when_paused` | bool |  |
| **NativeBehaviour** | `module` | string |  |
|  | `behaviour` | string |  |
|  | `enabled` | bool |  |
|  | `properties` | string |  |
|  | `when_paused` | bool |  |
| **RigidBody** | `body` | enum | `Dynamic`, `Static`, `Kinematic` |
|  | `mass` | float |  |
|  | `velocity` | vec3 |  |
|  | `angular_velocity` | vec3 |  |
|  | `gravity_scale` | float |  |
|  | `restitution` | float |  |
|  | `friction` | float |  |
|  | `linear_damping` | float |  |
|  | `angular_damping` | float |  |
|  | `lock_z` | bool |  |
|  | `lock_rotation` | bool |  |
| **Collider** | `shape` | enum | `Box`, `Sphere`, `Capsule` |
|  | `half_extents` | vec3 |  |
|  | `radius` | float |  |
|  | `height` | float |  |
|  | `trigger` | bool |  |
|  | `layer` | int |  |
|  | `mask` | int |  |
| **CharacterController** | `height` | float |  |
|  | `radius` | float |  |
|  | `step_height` | float |  |
|  | `max_slope` | float |  |
|  | `layer` | int |  |
|  | `mask` | int |  |
|  | `grounded` | bool |  |
| **Animator** | `controller` | asset |  |
|  | `clip` | asset |  |
|  | `speed` | float |  |
|  | `looping` | bool |  |
|  | `play_on_start` | bool |  |
| **AudioSource** | `clip` | asset |  |
|  | `bus` | string |  |
|  | `volume` | float |  |
|  | `pitch` | float |  |
|  | `looping` | bool |  |
|  | `play_on_start` | bool |  |
|  | `paused` | bool |  |
|  | `when_paused` | bool |  |
|  | `spatial` | bool |  |
|  | `pan` | float |  |
|  | `min_distance` | float |  |
|  | `max_distance` | float |  |
| **UiCanvas** | `reference_size` | vec2 |  |
|  | `order` | int |  |
|  | `visible` | bool |  |
|  | `navigation` | bool |  |
| **UiElement** | `anchor` | vec2 |  |
|  | `pivot` | vec2 |  |
|  | `position` | vec2 |  |
|  | `size` | vec2 |  |
|  | `relative_size` | vec2 |  |
|  | `order` | int |  |
|  | `visible` | bool |  |
| **UiLayout** | `direction` | enum | `Vertical`, `Horizontal` |
|  | `spacing` | float |  |
|  | `padding` | float |  |
|  | `justify` | enum | `Start`, `Center`, `End` |
|  | `align` | enum | `Start`, `Center`, `End` |
| **UiText** | `text` | string |  |
|  | `font` | asset |  |
|  | `size` | float |  |
|  | `bold` | bool |  |
|  | `color` | color |  |
|  | `align` | enum | `Start`, `Center`, `End` |
|  | `vertical_align` | enum | `Start`, `Center`, `End` |
|  | `wrap` | bool |  |
| **UiImage** | `texture` | asset |  |
|  | `color` | color |  |
|  | `corner_radius` | float |  |
| **UiButton** | `message` | string |  |
|  | `value` | float |  |
|  | `target` | entity |  |
|  | `enabled` | bool |  |
|  | `hover_color` | color |  |
|  | `pressed_color` | color |  |
|  | `disabled_color` | color |  |
| **Environment** | `ambient_sky` | color |  |
|  | `ambient_ground` | color |  |
|  | `ambient_intensity` | float |  |
|  | `exposure` | float |  |
|  | `sky` | bool |  |
|  | `sky_zenith` | color |  |
|  | `sky_horizon` | color |  |
|  | `sky_ground` | color |  |
|  | `fog` | bool |  |
|  | `fog_color` | color |  |
|  | `fog_density` | float |  |
|  | `fog_start` | float |  |
|  | `fog_height_falloff` | float |  |
|  | `fog_height` | float |  |
|  | `bloom` | bool |  |
|  | `bloom_intensity` | float |  |
|  | `bloom_threshold` | float |  |
| **PrefabInstance** | `prefab` | asset |  |
|  | `saved_changes` | string |  |
| **PrefabPart** | `root` | entity |  |
|  | `part` | int |  |
<!-- generated:components:end -->

## Notes

- **MeshRenderer** meshes: the built-in `builtin:cube`, `builtin:sphere`, `builtin:plane` and `builtin:cylinder`, an OBJ file or a glTF model in the project. `material` names a material file; textures are PNG or JPEG files ([Materials, textures and models](../rendering/materials-and-models.md)).
- **Light** `kind` is `Directional`, `Point` or `Spot`; **Environment** also sets the sky, fog and bloom ([Rendering overview](../rendering/overview.md#lights)).
- **Collider** shapes follow the entity's position, rotation and scale; `layer` and `mask` choose what collides ([Layers](../physics/overview.md#layers)). **CharacterController** is moved by gameplay code ([Character controller](../physics/overview.md#character-controller)). See [Physics](../physics/overview.md).
- **AudioSource** plays a sound and **AudioListener** hears the ones with a place in the world ([Audio](../gameplay/audio.md)).
- **UiCanvas**, **UiElement**, **UiLayout**, **UiText**, **UiImage** and **UiButton** make the interface of the game ([Game UI](../gameplay/game-ui.md)).
- **Animator** plays clips and state machines ([Animation](../gameplay/animation.md)).
- **Tilemap** and **ParticleEmitter** draw tiles and particles ([Sprite sheets, tile maps and particles](../gameplay/2d.md)).
- **PrefabInstance** and **PrefabPart** link entities to their [prefab](../gameplay/prefabs.md). The editor and the commands write them; do not edit them by hand.
- **Script** `properties` is a JSON object, as text, that overrides the script's `component` fields for this entity. See [ZovexScript](../zovexscript/overview.md).
