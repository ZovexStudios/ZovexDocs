# Physics

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · module `zovex.physics`

Rigid bodies at a fixed time step, only in play mode. Since 0.1.6 bodies turn, boxes keep their rotation, capsules join spheres and boxes, piles of bodies stand still, and gameplay code gets collision events, ray and area queries and a character controller, in ZovexScript and in Rust.

## Components

| Component | Purpose |
|---|---|
| `RigidBody` | `Dynamic`, `Kinematic` or `Static` body with mass, velocity, angular velocity, gravity scale, restitution, friction, linear and angular damping, `lock_z` (2D: stays on the XY plane and turns only about Z) and `lock_rotation` (never turns) |
| `Collider` | `Box` (half extents), `Sphere` (radius) or `Capsule` (radius and height along the entity's Y axis); `trigger` reports overlaps without a collision response; `layer` and `mask` choose what it collides with |
| `CharacterController` | An upright capsule moved by gameplay code: height, radius, step height, steepest slope, layer and mask, and whether it stands on the ground ([below](#character-controller)) |

A collider follows its entity's position, rotation and scale, also below a parent. An entity with a `Collider` and no `RigidBody` is a static collider.

Since 0.1.6 dynamic bodies turn when something hits them off-center: a ball rolls and a box tumbles. Set `lock_rotation` on bodies that must stay upright, such as a player body.

## Behaviour

- Contact points with friction and restitution are solved together, and the result of one step starts the next, so stacks of boxes stand. Box against box gives up to four contact points.
- Penetration is removed without adding energy, so resting bodies do not jitter or jump.
- Bodies that are far apart cost almost nothing: only pairs whose bounds overlap are tested.

## Layers

Each collider is on one layer (0 to 31) and collides with the layers in its `mask`, one bit per layer (−1 is all). Two colliders interact when each one's mask contains the other's layer. `physics.layer(n)` gives the bit of layer `n`:

```zescript
fn on_start() {
    // Layer 2 is for ghosts: they collide only with the ground on layer 0.
    self.Collider.layer = 2;
    self.Collider.mask = physics.layer(0);
}
```

## Collision events

| Event | ZovexScript | Rust (`Behaviour`) |
|---|---|---|
| A solid body began to touch the entity | `fn on_collision_enter(other: entity, normal: vec3, speed: float)` | `on_collision_enter(ctx, entity, &Collision)` |
| It stopped touching, or was destroyed | `fn on_collision_exit(other: entity)` | `on_collision_exit(ctx, entity, other)` |
| The entity and a trigger began to overlap | `fn on_trigger_enter(other: entity)` | `on_trigger_enter(ctx, entity, other)` |
| The overlap ended | `fn on_trigger_exit(other: entity)` | `on_trigger_exit(ctx, entity, other)` |

- Both entities get the event. `normal` points from `other` towards the entity; `speed` is how fast they met.
- Events arrive right after the physics step that found them, scripts first, then Rust.
- A collision needs at least one dynamic body. A trigger needs one side that moves: a dynamic or kinematic body, or a character.
- Since 0.1.6 a ZovexScript function with one of these names must take exactly these parameters.

```zescript
fn on_collision_enter(other: entity, normal: vec3, speed: float) {
    if speed > 4.0 { log("hard hit by " + entity.name(other)); }
}

fn on_trigger_enter(other: entity) {
    if entity.name(other) == "Player" { scene.load("scenes/level2.zxscene"); }
}
```

```rust
use zovex_sdk::*;

pub struct Crate;

impl Behaviour for Crate {
    const NAME: &'static str = "Crate";

    fn create(_config: &Config) -> Result<Self> {
        Ok(Crate)
    }

    fn on_collision_enter(&mut self, ctx: &mut Context, entity: Entity, hit: &Collision) -> Result<()> {
        if hit.speed > 4.0 {
            ctx.destroy(entity)?;
        }
        Ok(())
    }
}

export_module!(behaviours = [Crate]);
```

## Queries

| Query | ZovexScript | Rust (`Context`) |
|---|---|---|
| The first collider on a ray | `physics.raycast(origin, direction, max_distance, mask)` returns the entity; then `physics.hit_point()`, `hit_normal()` and `hit_distance()` | `raycast(origin, direction, max_distance, mask)` returns `Option<RayHit>` with `entity`, `point`, `normal`, `distance` |
| Colliders in a sphere | `physics.overlap_sphere(center, radius, mask)` | `overlap_sphere(center, radius, mask)` |
| Colliders in a box along the world axes | `physics.overlap_box(center, half_extents, mask)` | `overlap_box(center, half_extents, mask)` |

Queries see the colliders as they are at that moment. They skip triggers, and a ray does not hit the collider it starts in. A ray that hits nothing returns an invalid entity in ZovexScript (`hit_distance()` is −1) and `None` in Rust.

```zescript
fn on_update(dt: float) {
    let below = physics.raycast(self.Transform.position, vec3(0.0, -1.0, 0.0), 2.0, -1);
    if entity.valid(below) { log("standing " + str(physics.hit_distance()) + " m above " + entity.name(below)); }
}
```

## Character controller

`physics.move_character(entity, displacement)` (Rust: `ctx.move_character`) moves an entity with a `CharacterController` and returns whether it stands on the ground afterwards. The controller needs no `Collider` or `RigidBody`.

- It slides along walls and stops at slopes steeper than `max_slope`; it stands on gentler slopes without sliding down.
- It climbs steps up to `step_height` and stays on the ground when it walks down steps and slopes.
- Gravity, jumping and speed are up to your code:

```zescript
component Player { speed: float = 4.0, fall: float }

fn on_fixed_update(dt: float) {
    let walk = vec3(input.action("move_x"), 0.0, -input.action("move_y")) * self.speed;
    if self.CharacterController.grounded {
        self.fall = 0.0;
        if input.action_pressed("jump") { self.fall = 5.0; }
    } else {
        self.fall -= 9.81 * dt;
    }
    physics.move_character(self, (walk + vec3(0.0, self.fall, 0.0)) * dt);
}
```

Dynamic bodies bounce off a character and it sets off triggers, but bodies do not push it.

## Commands

| Command | What it does |
|---|---|
| `physics_info` | Gravity, steps, bodies, the pairs tested in the last step and the contacts |
| `physics_set_gravity` | Changes gravity (permission `editor`) |
| `physics_raycast` | The first collider on a ray: entity, point, normal, distance (since 0.1.6) |
| `physics_overlap` | The colliders in a sphere (`radius`) or a box (`half_extents`) (since 0.1.6) |

## In the editor

The Scene view draws the collision shape of the selected entities in green: boxes with their rotation, spheres, capsules and character capsules.

## Limitations

- No continuous collision detection: small, fast bodies can pass through thin colliders.
- No joints, mesh or convex colliders, and no sleeping.
- A collider on a child entity of a body is a separate static collider, not a part of that body.
- The character controller does not ride moving platforms and is not pushed by bodies.

A project without `zovex.physics` in `modules` (the 2D template, for example) does not run physics, in the editor or in its game. The game executable still contains the physics code, because precompiled runtimes contain every module ([Precompiled runtimes](../building/runtimes.md#modules-in-a-runtime)).
