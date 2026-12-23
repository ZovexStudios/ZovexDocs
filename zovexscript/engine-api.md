# Engine API

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The list below is generated from the engine (`zovex call script_api`, or the `script_api` MCP tool).

<!-- generated:script-api:begin -->
| Function | Description |
|---|---|
| `log(string) -> ()` | Writes a line to the engine log. |
| `time.delta() -> float` | Seconds since the previous frame. |
| `time.real_delta() -> float` | Seconds since the previous frame for the player, whatever the pause and the speed of the game. |
| `time.pause(bool) -> ()` | The game stands from the next frame on, or goes on. Scripts with `when_paused` still run. |
| `time.paused() -> bool` | The game is paused. |
| `time.set_speed(float) -> ()` | Speed of the game from the next frame on, 0 to 10: 1 is usual, 0.5 slow motion. |
| `time.speed() -> float` | Speed of the game. |
| `time.elapsed() -> float` | Seconds since play started. |
| `time.frame() -> int` | Frame counter. |
| `input.key_down(string) -> bool` | Key held (names: A-Z, 0-9, Left, Right, Up, Down, Space, Enter, Escape, Shift, Ctrl...). |
| `input.key_pressed(string) -> bool` | Key went down this frame. |
| `input.mouse_down(int) -> bool` | Mouse button held (0 left, 1 right, 2 middle). |
| `input.mouse_x() -> float` | Cursor x in window pixels. |
| `input.mouse_y() -> float` | Cursor y in window pixels. |
| `input.mouse_dx() -> float` | Pixels the mouse moved to the right in this frame. |
| `input.mouse_dy() -> float` | Pixels the mouse moved down in this frame. |
| `input.mouse_wheel() -> float` | Notches of the mouse wheel in this frame. |
| `input.capture_mouse(bool) -> ()` | Hides the pointer and lets the mouse move without an end, for a camera, or gives it back. |
| `input.mouse_captured() -> bool` | The game has the mouse for itself. |
| `input.action(string) -> float` | Value of an input action of the project (Project > Input), from -1 to 1. |
| `input.action_down(string) -> bool` | The action is held (half of its way or more). |
| `input.action_pressed(string) -> bool` | The action went down this frame. |
| `input.action_released(string) -> bool` | The action was let go this frame. |
| `input.pad_connected(int) -> bool` | Gamepad 0 to 3 is there. |
| `input.pad_down(int, string) -> bool` | Gamepad button held (names: A, B, X, Y, LeftShoulder, RightShoulder, Back, Start, LeftStick, RightStick, DPadUp, DPadDown, DPadLeft, DPadRight). |
| `input.pad_pressed(int, string) -> bool` | Gamepad button went down this frame. |
| `input.pad_axis(int, string) -> float` | Stick from -1 to 1 (LeftX, LeftY, RightX, RightY) or trigger from 0 to 1 (LeftTrigger, RightTrigger). |
| `input.pad_rumble(int, float, float) -> ()` | Speed of the low and the high motor, from 0 to 1. They run until they are set to 0. |
| `scene.find(string) -> entity` | First entity with this name, or an invalid entity. |
| `scene.spawn(string) -> entity` | Creates an entity with a Name and a Transform. |
| `scene.spawn_prefab(string, vec3) -> entity` | Places a prefab (its .zxprefab file) at a position; returns its root. |
| `scene.destroy(entity) -> ()` | Destroys the entity and its children. |
| `scene.count() -> int` | Number of live entities. |
| `scene.load(string) -> ()` | Goes on in another scene (its .zxscene file) from the next frame. |
| `scene.current() -> string` | File of the running scene; loading it starts it again. |
| `scene.send_all(string, float) -> ()` | Sends a message (name, value) to every entity. |
| `game.quit() -> ()` | Ends the game after this frame (in the editor: play mode). |
| `entity.valid(entity) -> bool` | True if the entity is alive. |
| `entity.name(entity) -> string` | Display name. |
| `entity.has(entity, string) -> bool` | True if the entity has the named component. |
| `entity.add(entity, string) -> ()` | Adds the named component with default values. |
| `entity.remove(entity, string) -> bool` | Removes the named component; true if the entity had it. |
| `entity.parent(entity) -> entity` | Parent entity or an invalid entity. |
| `entity.child(entity, string) -> entity` | First entity with this name below this one, or an invalid entity. |
| `entity.send(entity, string, float) -> ()` | Sends a message: the scripts and behaviours of the entity get it in on_message(name, value, from). |
| `physics.colliding(entity) -> bool` | True if the entity touched anything in the last physics step. |
| `physics.apply_impulse(entity, vec3) -> ()` | Adds impulse / mass to a RigidBody's velocity. |
| `physics.raycast(vec3, vec3, float, int) -> entity` | The first collider a ray hits (origin, direction, max distance, layer mask; -1 for all), or an invalid entity. Triggers and colliders the ray starts in are not hit. |
| `physics.hit_point() -> vec3` | Where the last physics.raycast hit. |
| `physics.hit_normal() -> vec3` | The surface normal where the last physics.raycast hit. |
| `physics.hit_distance() -> float` | How far the last physics.raycast went; -1 when it hit nothing. |
| `physics.overlap_sphere(vec3, float, int) -> [entity]` | Entities whose colliders (not triggers) overlap a sphere: center, radius, layer mask. |
| `physics.overlap_box(vec3, vec3, int) -> [entity]` | Entities whose colliders (not triggers) overlap a box along the world axes: center, half extents, layer mask. |
| `physics.move_character(entity, vec3) -> bool` | Moves an entity with a CharacterController (sliding along walls, climbing steps and slopes); true when it stands on the ground. |
| `physics.layer(int) -> int` | The mask bit of a collision layer (0 to 31); add them up for a mask. |
| `audio.play(entity) -> ()` | Plays the AudioSource of an entity from the start. |
| `audio.stop(entity) -> ()` | Ends the sound of an entity. |
| `audio.playing(entity) -> bool` | True while the AudioSource of an entity plays (also while it is paused). |
| `audio.play_sound(string, string, float) -> ()` | Plays a .wav file once on a bus of the project (Project > Audio): file, bus, volume. |
| `audio.play_sound_at(string, vec3, string, float) -> ()` | Plays a .wav file once at a place in the world: file, position, bus, volume. |
| `audio.bus_volume(string) -> float` | Volume of a bus now. |
| `audio.set_bus_volume(string, float) -> ()` | Sets the volume of a bus until play mode ends (0 to 4, 1 leaves its sounds as they are). |
| `ui.focus(entity) -> ()` | Chooses a button of the game's interface for the keyboard and gamepads. |
| `ui.focused() -> entity` | The button that Enter, Space or the A button would press, or an invalid entity. |
| `ui.hovered() -> entity` | The enabled button under the mouse pointer, or an invalid entity. |
| `anim.play(entity, string, float) -> ()` | Goes to a state of an Animator's controller, or plays a clip (its name in the file of the Animator's clip, or a path like models/hero.glb#Run), fading over in so many seconds. |
| `anim.stop(entity) -> ()` | Stops an Animator. The pose stays as it is. |
| `anim.playing(entity) -> bool` | False when nothing plays or a clip that does not loop is over. |
| `anim.state(entity) -> string` | Name of the state or clip that plays; empty for none. |
| `anim.time(entity) -> float` | Seconds from the start of the clip that plays. |
| `anim.set(entity, string, float) -> ()` | Sets a float parameter of an Animator's controller. |
| `anim.set_bool(entity, string, bool) -> ()` | Sets a bool parameter. |
| `anim.trigger(entity, string) -> ()` | Sets a trigger: it is on for one frame. |
| `anim.get(entity, string) -> float` | Value of a parameter; 1 is true. |
| `tilemap.get(entity, int, int) -> string` | Name of the tile in a cell (x, y) of a Tilemap; empty for none. |
| `tilemap.set(entity, int, int, string) -> ()` | Puts a slice of the map's sprite sheet into a cell; an empty name clears it. |
| `tilemap.cell_x(entity, vec3) -> int` | Column of the cell at a point of the world. |
| `tilemap.cell_y(entity, vec3) -> int` | Row of the cell at a point of the world. |
| `tilemap.center(entity, int, int) -> vec3` | Middle of a cell in the world. |
| `particles.emit(entity, int) -> ()` | Sends so many particles out at once, also when the ParticleEmitter is not emitting. |
| `particles.clear(entity) -> ()` | Takes the particles of an emitter away. |
| `particles.count(entity) -> int` | How many particles an emitter has now. |
| `random.float() -> float` | Uniform random number in [0, 1). |
| `random.range(float, float) -> float` | Uniform random number in [a, b). |
| `save.set_bool(string, bool) -> ()` | Keeps a value for the saved game. |
| `save.set_int(string, int) -> ()` | Keeps a whole number. |
| `save.set_float(string, float) -> ()` | Keeps a number. |
| `save.set_string(string, string) -> ()` | Keeps a text. |
| `save.get_bool(string, bool) -> bool` | A kept value, or the second argument when there is none of this type. |
| `save.get_int(string, int) -> int` | A kept whole number, or the second argument. |
| `save.get_float(string, float) -> float` | A kept number, or the second argument. |
| `save.get_string(string, string) -> string` | A kept text, or the second argument. |
| `save.has(string) -> bool` | True if a value with this name is kept. |
| `save.remove(string) -> ()` | Forgets one value. |
| `save.clear() -> ()` | Forgets all values. Files stay. |
| `save.write(string) -> ()` | Writes the values to a slot (A-Z, a-z, 0-9, - and _). |
| `save.read(string) -> bool` | Replaces the values with those of a slot; false if the slot does not exist. |
| `save.exists(string) -> bool` | True if the slot exists. |
| `save.delete(string) -> bool` | Removes a slot; false if it did not exist. |

Components, reached through `self.<Component>.<field>` and in the same way through any other entity:

| Component | Fields |
|---|---|
| `Name` | `value: string` |
| `Transform` | `position: vec3`, `rotation: vec4`, `scale: vec3` |
| `Parent` | `entity: entity` |
| `Camera` | `projection: string`, `fov: float`, `ortho_height: float`, `near: float`, `far: float`, `active: bool`, `clear_color: vec4` |
| `MeshRenderer` | `mesh: string`, `material: string`, `texture: string`, `color: vec4`, `metallic: float`, `roughness: float`, `emissive: vec4`, `unlit: bool`, `visible: bool` |
| `SpriteRenderer` | `texture: string`, `color: vec4`, `size: vec2`, `pivot: vec2`, `layer: int`, `pixel_art: bool`, `additive: bool`, `visible: bool` |
| `Tilemap` | `sheet: string`, `cell_size: vec2`, `tiles: string`, `color: vec4`, `layer: int`, `pixel_art: bool`, `visible: bool`, `collision: bool`, `collision_layer: int` |
| `ParticleEmitter` | `texture: string`, `emitting: bool`, `rate: float`, `burst: int`, `looping: bool`, `duration: float`, `max: int`, `lifetime: vec2`, `speed: vec2`, `spread: float`, `area: vec3`, `gravity: vec3`, `drag: float`, `size: vec2`, `end_size: float`, `color: vec4`, `end_color: vec4`, `angle: vec2`, `spin: vec2`, `additive: bool`, `local: bool`, `flat: bool`, `layer: int`, `visible: bool` |
| `Light` | `kind: string`, `color: vec4`, `intensity: float`, `range: float`, `shadows: bool`, `angle: float`, `inner_angle: float` |
| `Script` | `path: string`, `enabled: bool`, `properties: string`, `when_paused: bool` |
| `NativeBehaviour` | `module: string`, `behaviour: string`, `enabled: bool`, `properties: string`, `when_paused: bool` |
| `RigidBody` | `body: string`, `mass: float`, `velocity: vec3`, `angular_velocity: vec3`, `gravity_scale: float`, `restitution: float`, `friction: float`, `linear_damping: float`, `angular_damping: float`, `lock_z: bool`, `lock_rotation: bool` |
| `Collider` | `shape: string`, `half_extents: vec3`, `radius: float`, `height: float`, `trigger: bool`, `layer: int`, `mask: int` |
| `CharacterController` | `height: float`, `radius: float`, `step_height: float`, `max_slope: float`, `layer: int`, `mask: int`, `grounded: bool` |
| `Animator` | `controller: string`, `clip: string`, `speed: float`, `looping: bool`, `play_on_start: bool` |
| `AudioSource` | `clip: string`, `bus: string`, `volume: float`, `pitch: float`, `looping: bool`, `play_on_start: bool`, `paused: bool`, `when_paused: bool`, `spatial: bool`, `pan: float`, `min_distance: float`, `max_distance: float` |
| `AudioListener` |  |
| `UiCanvas` | `reference_size: vec2`, `order: int`, `visible: bool`, `navigation: bool` |
| `UiElement` | `anchor: vec2`, `pivot: vec2`, `position: vec2`, `size: vec2`, `relative_size: vec2`, `order: int`, `visible: bool` |
| `UiLayout` | `direction: string`, `spacing: float`, `padding: float`, `justify: string`, `align: string` |
| `UiText` | `text: string`, `font: string`, `size: float`, `bold: bool`, `color: vec4`, `align: string`, `vertical_align: string`, `wrap: bool` |
| `UiImage` | `texture: string`, `color: vec4`, `corner_radius: float` |
| `UiButton` | `message: string`, `value: float`, `target: entity`, `enabled: bool`, `hover_color: vec4`, `pressed_color: vec4`, `disabled_color: vec4` |
| `Environment` | `ambient_sky: vec4`, `ambient_ground: vec4`, `ambient_intensity: float`, `exposure: float`, `sky: bool`, `sky_zenith: vec4`, `sky_horizon: vec4`, `sky_ground: vec4`, `fog: bool`, `fog_color: vec4`, `fog_density: float`, `fog_start: float`, `fog_height_falloff: float`, `fog_height: float`, `bloom: bool`, `bloom_intensity: float`, `bloom_threshold: float` |
| `PrefabInstance` | `prefab: string`, `saved_changes: string` |
| `PrefabPart` | `root: entity`, `part: int` |
<!-- generated:script-api:end -->

In the editor, the mouse position counts from the corner of the Game view (since 0.1.4; [Play mode](../editor/play-mode.md#where-the-game-plays)).

Scenes, prefabs, messages, input actions, gamepads, saved games, sound, the interface of the game, animation, tile maps and particles have pages of their own, with examples: [Gameplay overview](../gameplay/overview.md).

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

## Example: another entity

The components of every entity are reached in the same way as those of `self`:

```zescript
fn on_update(dt: float) {
    let lamp = scene.find("Lamp");
    if entity.valid(lamp) && entity.has(lamp, "Light") {
        lamp.Light.intensity = 2.0 + sin(time.elapsed());
        lamp.Transform.position.x = self.Transform.position.x;
    }
}
```

Using a component that the entity does not have is an error of the script; `entity.has` asks first.
