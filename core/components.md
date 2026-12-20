# Components reference

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The table is generated from the engine (`component_types`). Types:

| Type | JSON form |
|---|---|
| `vec2`, `vec3` | arrays of 2 or 3 numbers |
| `quat` | an `[x, y, z, w]` quaternion |
| `color` | `[r, g, b, a]` in linear 0–1 |
| `entity` | an entity id |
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
|  | `visible` | bool |  |
| **Light** | `kind` | enum | `Directional`, `Point` |
|  | `color` | color |  |
|  | `intensity` | float |  |
|  | `range` | float |  |
|  | `shadows` | bool |  |
| **Script** | `path` | asset |  |
|  | `enabled` | bool |  |
|  | `properties` | string |  |
| **NativeBehaviour** | `module` | string |  |
|  | `behaviour` | string |  |
|  | `enabled` | bool |  |
|  | `properties` | string |  |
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
| **Environment** | `ambient_sky` | color |  |
|  | `ambient_ground` | color |  |
|  | `ambient_intensity` | float |  |
|  | `exposure` | float |  |
| **PrefabInstance** | `prefab` | asset |  |
|  | `saved_changes` | string |  |
| **PrefabPart** | `root` | entity |  |
|  | `part` | int |  |
<!-- generated:components:end -->

## Notes

- **MeshRenderer** meshes: the built-in `builtin:cube`, `builtin:sphere`, `builtin:plane` and `builtin:cylinder`, or an OBJ file in the project. Textures are PNG files.
- **Collider** shapes follow the entity's position, rotation and scale; `layer` and `mask` choose what collides ([Layers](../physics/overview.md#layers)). **CharacterController** is moved by gameplay code ([Character controller](../physics/overview.md#character-controller)). See [Physics](../physics/overview.md).
- **PrefabInstance** and **PrefabPart** link entities to their [prefab](../gameplay/prefabs.md). The editor and the commands write them; do not edit them by hand.
- **Script** `properties` is a JSON object, as text, that overrides the script's `component` fields for this entity. See [ZovexScript](../zovexscript/overview.md).
