# Engine API

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The list below is generated from the engine (`zovex call script_api`, or the `script_api` MCP tool).

<!-- generated:script-api:begin -->
| Function | Description |
|---|---|
| `log(string) -> ()` | Writes a line to the engine log. |
| `time.delta() -> float` | Seconds since the previous frame. |
| `time.elapsed() -> float` | Seconds since play started. |
| `time.frame() -> int` | Frame counter. |
| `input.key_down(string) -> bool` | Key held (names: A-Z, 0-9, Left, Right, Up, Down, Space, Enter, Escape, Shift, Ctrl...). |
| `input.key_pressed(string) -> bool` | Key went down this frame. |
| `input.mouse_down(int) -> bool` | Mouse button held (0 left, 1 right, 2 middle). |
| `input.mouse_x() -> float` | Cursor x in window pixels. |
| `input.mouse_y() -> float` | Cursor y in window pixels. |
| `scene.find(string) -> entity` | First entity with this name, or an invalid entity. |
| `scene.spawn(string) -> entity` | Creates an entity with a Name and a Transform. |
| `scene.destroy(entity) -> ()` | Destroys the entity and its children. |
| `scene.count() -> int` | Number of live entities. |
| `entity.valid(entity) -> bool` | True if the entity is alive. |
| `entity.name(entity) -> string` | Display name. |
| `entity.has(entity, string) -> bool` | True if the entity has the named component. |
| `entity.add(entity, string) -> ()` | Adds the named component with default values. |
| `entity.parent(entity) -> entity` | Parent entity or an invalid entity. |
| `physics.colliding(entity) -> bool` | True if the entity touched anything in the last physics step. |
| `physics.apply_impulse(entity, vec3) -> ()` | Adds impulse / mass to a RigidBody's velocity. |
| `random.float() -> float` | Uniform random number in [0, 1). |
| `random.range(float, float) -> float` | Uniform random number in [a, b). |

Components reachable through `self.<Component>.<field>`:

| Component | Fields |
|---|---|
| `Name` | `value: string` |
| `Transform` | `position: vec3`, `rotation: vec4`, `scale: vec3` |
| `Parent` | `entity: entity` |
| `Camera` | `projection: string`, `fov: float`, `ortho_height: float`, `near: float`, `far: float`, `active: bool`, `clear_color: vec4` |
| `MeshRenderer` | `mesh: string`, `texture: string`, `color: vec4`, `metallic: float`, `roughness: float`, `emissive: vec4`, `unlit: bool`, `visible: bool` |
| `SpriteRenderer` | `texture: string`, `color: vec4`, `size: vec2`, `pivot: vec2`, `layer: int`, `pixel_art: bool`, `visible: bool` |
| `Light` | `kind: string`, `color: vec4`, `intensity: float`, `range: float`, `shadows: bool` |
| `Script` | `path: string`, `enabled: bool`, `properties: string` |
| `NativeBehaviour` | `module: string`, `behaviour: string`, `enabled: bool`, `properties: string` |
| `RigidBody` | `body: string`, `mass: float`, `velocity: vec3`, `gravity_scale: float`, `restitution: float`, `friction: float`, `lock_z: bool` |
| `Collider` | `shape: string`, `half_extents: vec3`, `radius: float`, `trigger: bool` |
| `Environment` | `ambient_sky: vec4`, `ambient_ground: vec4`, `ambient_intensity: float`, `exposure: float` |
<!-- generated:script-api:end -->

In the editor, the mouse position counts from the corner of the Game view (since 0.1.4; [Play mode](../editor/play-mode.md#where-the-game-plays)).

## Built-in functions

| Group | Functions |
|---|---|
| Math | `sqrt`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2`, `exp`, `ln`, `pow`, `floor`, `ceil`, `round`, `abs`, `min`, `max`, `clamp`, `lerp` |
| Vectors | `vec2`, `vec3`, `vec4`, `dot`, `cross`, `length`, `normalize`, `distance` |
| Rotation | `quat_euler` (degrees), `quat_axis_angle`, `quat_mul`, `quat_rotate` |
| Conversion | `str`, `int`, `float` |
| Arrays | `len`, `contains`, `push`, `pop`, `remove`, `clear` |

## Example: spawning on a key press

```zescript
component Spawner {
    cooldown: float,
}

fn on_update(dt: float) {
    self.cooldown -= dt;
    if input.key_pressed("Space") && self.cooldown <= 0.0 {
        let e = scene.spawn("Projectile");
        entity.add(e, "MeshRenderer");
        self.cooldown = 0.5;
        log("spawned " + entity.name(e) + ", entities: " + str(scene.count()));
    }
}
```

Scripts change their own entity through `self.<Component>.<field>`. Other entities can be found, spawned, destroyed and given components, but their fields cannot be read or written from a script yet.
