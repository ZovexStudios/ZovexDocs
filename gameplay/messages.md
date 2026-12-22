# Messages

> **Available since:** 0.1.5 · **Platforms:** Windows x64

A message is a name and a number, from the code of one entity to the code of another. Scripts and Rust behaviours get the same messages, whichever language sent them.

## From ZovexScript

On the entity that gets hit:

```zescript
component Health {
    points: float = 100.0,
}

fn on_message(name: string, value: float, from: entity) {
    if name == "damage" {
        self.points -= value;
        if self.points <= 0.0 {
            scene.destroy(self);
        }
    }
}
```

On whatever hits it:

```zescript
component Spikes {
    damage: float = 10.0,
    reach: float = 1.0,
}

fn on_update(dt: float) {
    let player = scene.find("Player");
    if entity.valid(player)
        && distance(player.Transform.position, self.Transform.position) < self.reach
    {
        entity.send(player, "damage", self.damage * dt);
    }
}
```

`scene.send_all(name, value)` sends a message to every entity.

A pressed button of the game's interface sends a message too, with the button as `from` (since 0.1.8, [Game UI](game-ui.md)).

A function named `on_message` must take exactly the parameters `(name: string, value: float, from: entity)`.

## From Rust

```rust
use zovex_sdk::*;

/// Loses points with every "damage" message and tells every entity when none are left.
pub struct Health {
    points: f64,
}

impl Behaviour for Health {
    const NAME: &'static str = "Health";
    const FIELDS: &'static [Field] = &[Field::number("points", 100.0)];

    fn create(config: &Config) -> Result<Self> {
        Ok(Health { points: config.number("points").unwrap_or(100.0) })
    }

    fn on_message(&mut self, ctx: &mut Context, _entity: Entity, message: &Message) -> Result<()> {
        if message.name == "damage" && self.points > 0.0 {
            self.points -= message.value;
            if self.points <= 0.0 {
                ctx.send_all("player_lost", 0.0)?;
            }
        }
        Ok(())
    }
}

export_module!(behaviours = [Health]);
```

`ctx.send(target, "damage", 10.0)` sends a message to one entity.

## When messages arrive

- After the updates of the frame they were sent in: first at the scripts, then at the Rust behaviours. A message that is sent while messages arrive waits for the next frame.
- An entity that was placed in the same frame gets its messages too: its code starts first.
- An entity that is gone by then gets nothing.
- `from` is the entity whose code sent the message. It is invalid for a message from the command `message_send`.

Sending to an invalid entity, for example after a search that found nothing, is an error. More than 100,000 waiting messages are an error too.

## Limitations

- A message carries a name and one number, no other data.
