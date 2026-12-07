# Physics

> **Available since:** 0.1.0 · **Platforms:** Windows x64 · module `zovex.physics`

A basic rigid-body simulation. It runs at a fixed time step, only in play mode.

## Components

| Component | Purpose |
|---|---|
| `RigidBody` | `Dynamic`, `Kinematic` or `Static` body with mass, velocity, gravity scale, restitution, friction and `lock_z` (for 2D) |
| `Collider` | `Sphere` (radius) or `Box` (half extents); `trigger` reports overlaps without a collision response |

## Behaviour

- Semi-implicit Euler integration.
- Impulse-based contacts with restitution and friction, plus positional correction.

## From ZovexScript

```zescript
fn on_fixed_update(dt: float) {
    if physics.colliding(self) {
        physics.apply_impulse(self, vec3(0.0, 4.0, 0.0));
    }
}
```

## Commands

| Command | What it does |
|---|---|
| `physics_info` | Bodies, colliders, contacts and gravity |
| `physics_set_gravity` | Changes gravity (permission `editor`) |

## Limitations

- Box colliders ignore rotation (axis-aligned boxes).
- No continuous collision detection: small, fast bodies can pass through thin colliders.
- No joints, mesh colliders or sleeping.
- Bodies are simulated as root entities, even when they have a parent.

A project without `zovex.physics` in `modules` (the 2D template, for example) does not run physics, in the editor or in its game. The game executable still contains the physics code, because precompiled runtimes contain every module ([Precompiled runtimes](../building/runtimes.md#modules-in-a-runtime)).
