# Animation

> **Available since:** 0.1.9 · **Platforms:** Windows x64

An `Animator` plays the clips of glTF models and the animations of [sprite sheets](2d.md#sprite-sheets): one alone, or those that a state machine chooses. It works from [ZovexScript](../zovexscript/overview.md) and from [Rust](../programming/rust.md), in the editor, through [commands](../core/commands.md) and in [game builds](../building/game-builds.md), and needs no module.

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| Go to a state, or play a clip, fading over in `fade` seconds | `anim.play(e, name, fade)` | `play_animation(e, name, fade)` |
| Stop; the pose stays | `anim.stop(e)` | `stop_animation(e)` |
| Whether it plays, what, and how far it is | `anim.playing(e)`, `anim.state(e)`, `anim.time(e)` | `animation(e)`: `playing`, `name`, `time`, `seconds` |
| Set a float or a bool of the state machine | `anim.set(e, name, value)`, `anim.set_bool(e, name, on)` | `set_animation_float`, `set_animation_bool` |
| Set a trigger: it is on for one frame | `anim.trigger(e, name)` | `trigger_animation(e, name)` |
| Read a parameter (1 is true) | `anim.get(e, name)` | `animation_value(e, name)` |

A name that does not exist is an error that lists the names there are.

## An animated character

1. Drag a glTF model with a skeleton into the Scene view. It is [imported](../rendering/materials-and-models.md#importing-a-model), and the root of its prefab gets an `Animator` with the first clip.
2. Select it and open the **Animation** panel. A click on a clip plays it in the Scene view, without changing the scene.
3. On the side **State machine**, press **New state machine** and add states. A selected state has its clips and **Add a transition to**; a click on the line of a transition shows its conditions.
4. Let gameplay code set the parameters:

```zescript
fn on_update(dt: float) {
    anim.set(self, "speed", abs(input.action("move_x")));
    if input.action_pressed("jump") { anim.trigger(self, "jump"); }
}
```

The same in Rust:

```rust
use zovex_sdk::*;

/// Moves the state machine of its entity with the input actions.
pub struct Runner;

impl Behaviour for Runner {
    const NAME: &'static str = "Runner";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(Runner)
    }

    fn on_update(&mut self, ctx: &mut Context, entity: Entity, _dt: f32) -> Result<()> {
        let speed = ctx.action("move_x")?.abs();
        ctx.set_animation_float(entity, "speed", speed)?;
        if ctx.action_pressed("jump")? {
            ctx.trigger_animation(entity, "jump")?;
        }
        Ok(())
    }
}

export_module!(behaviours = [Runner]);
```

## Models with a skeleton

- Every node of the model is an entity, the joints of its skeleton too. A clip moves the entities **below its animator** that have the names of the model's nodes.
- What hangs on a joint follows it: a sword below the entity of a hand, for example.
- Animators run before the gameplay code of a frame. What code writes into a joint is what is seen, such as a head that looks at the player.
- A scene keeps the pose its entities were given in the editor; what a clip does is not saved.
- `models/robot.glb#Walk` names a clip. Without the name it is the first one of the file.
- Models imported before 0.1.9 keep their prefab. For the skeleton and the clips, press **Import again** in the details of the model.

Up to four joints move each vertex; of more, the strongest four count. The keys of a clip can be steps, lines or cubic curves.

## The Animator component

| Field | Default | |
|---|---|---|
| `controller` | | A state machine (`.zxanim`). With one, `clip` does not count |
| `clip` | | A clip of a model (`models/robot.glb#Walk`) or of a sprite sheet (`sprites/hero.zxsheet#walk`) |
| `speed` | 1 | 2 is twice as fast; below 0 it runs backwards |
| `looping` | on | Starts again at the end of the clip. The states of a controller have their own |
| `play_on_start` | on | Plays when play mode, the scene or the entity starts |

An animation of a sprite sheet changes the picture of the `SpriteRenderer` on the same entity.

## State machines

A `.zxanim` file says which clips play and when it goes from one to another. The **Animation** panel draws and edits it.

```json
{
  "format": "zovex.animator",
  "version": 1,
  "parameters": [
    { "name": "speed", "type": "float", "value": 0 },
    { "name": "jump", "type": "trigger" }
  ],
  "start": "Move",
  "states": [
    { "name": "Move", "parameter": "speed", "clips": [
      { "clip": "models/robot.glb#Idle", "at": 0 },
      { "clip": "models/robot.glb#Walk", "at": 1 },
      { "clip": "models/robot.glb#Run", "at": 3 } ] },
    { "name": "Jump", "loop": false, "clips": [{ "clip": "models/robot.glb#Jump" }] }
  ],
  "transitions": [
    { "from": "", "to": "Jump", "when": [{ "parameter": "jump" }], "fade": 0.1 },
    { "from": "Jump", "to": "Move", "at_end": true, "fade": 0.2 }
  ]
}
```

- **Parameters** are a `float`, a `bool` or a `trigger`. `value` is the one at the start.
- **States** play one clip, or blend several of a model: `parameter` names a float, and each clip has the value (`at`) at which it is seen alone. Blended clips are always equally far, so a walk and a run keep step. `speed` and `loop` belong to the state.
- **Transitions** go from a state, or from every other one (`from` is empty), to a state when everything in `when` holds: a float `above` or `below` a number, a bool that `is` true or false, a trigger that was set. `at_end` waits for the end of the clip. The first transition in the list that can be taken counts.
- **Fades** last 0 to 60 seconds. One that is interrupted goes on from the pose of that moment. Sprite animations change at once.

A file that does not fit together, for example with a state that is missing, is refused with the reason.

## In game builds

A build packs the state machines that scenes, prefabs and scripts name, with the models and sheets those name, after checking that they can be read. A state machine that names a file that does not exist stops the build ([What is packed](../building/assets-and-cache.md#what-is-packed)).

## Limitations

- No root motion: a clip moves the joints, not the entity that walks.
- No inverse kinematics, no layers or masks (an upper body with a clip of its own) and no events at a time of a clip. Blends have one parameter.
- No morph targets.
- Changes of state machine files are not undo steps.
