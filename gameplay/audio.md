# Audio

> **Available since:** 0.1.8 · **Platforms:** Windows x64 · module `zovex.audio`

Sounds in 2D and 3D, sorted into buses that each have a volume. It works from [ZovexScript](../zovexscript/overview.md) and from [Rust](../programming/rust.md), in the editor, through [commands](../core/commands.md) and in [game builds](../building/game-builds.md). New projects have the module; an older project gets it under **Project → Modules**.

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| Play the `AudioSource` of an entity from the start | `audio.play(e)` | `play_audio(e)` |
| End it | `audio.stop(e)` | `stop_audio(e)` |
| Whether it plays (also while it is paused) | `audio.playing(e)` | `audio_playing(e)` |
| Play a file once | `audio.play_sound(path, bus, volume)` | `play_sound(path, bus, volume)` |
| Play a file once at a place in the world | `audio.play_sound_at(path, position, bus, volume)` | `play_sound_at(path, position, bus, volume)` |
| Volume of a bus | `audio.bus_volume(bus)`, `audio.set_bus_volume(bus, volume)` | `bus_volume(bus)`, `set_bus_volume(bus, volume)` |

## Playing a sound

A sound that belongs to nothing in particular, such as a click or a hit, is played by its file:

```zescript
component Door {
    open: bool,
}

fn on_message(name: string, value: float, from: entity) {
    if name == "open" && !self.open {
        self.open = true;
        audio.play_sound_at("sounds/door.wav", self.Transform.position, "Effects", 0.8);
    }
}
```

The same in Rust:

```rust
use zovex_sdk::*;

/// Opens once when it gets the message "open", and is heard from where it stands.
pub struct Door {
    open: bool,
}

impl Behaviour for Door {
    const NAME: &'static str = "Door";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(Door { open: false })
    }

    fn on_message(&mut self, ctx: &mut Context, entity: Entity, message: &Message) -> Result<()> {
        if message.name == "open" && !self.open {
            self.open = true;
            let at = ctx.position(entity)?;
            ctx.play_sound_at("sounds/door.wav", at, "Effects", 0.8)?;
        }
        Ok(())
    }
}

export_module!(behaviours = [Door]);
```

A sound that belongs to an entity, such as music or an engine, is an `AudioSource` component.

## The AudioSource component

| Field | Default | |
|---|---|---|
| `clip` | | The `.wav` file. A new one counts from the next `play` on |
| `bus` | `Effects` | One of the project's [buses](#buses). A name the project does not have plays on Master, with a warning |
| `volume` | 1 | 0 to 4 |
| `pitch` | 1 | Speed and height together: 2 is twice as fast and an octave higher (0.01 to 8) |
| `looping` | off | Starts again at its end, without a gap |
| `play_on_start` | on | Plays when play mode, the scene or the entity starts |
| `paused` | off | Holds the sound where it is |
| `when_paused` | off | Goes on while the [game is paused](time.md): music, the sounds of a menu (since 0.2.0) |
| `spatial` | off | Heard from the place of the entity |
| `pan` | 0 | −1 left, 1 right; not for spatial sounds |
| `min_distance` | 1 | Spatial: full volume up to this distance |
| `max_distance` | 50 | Spatial: silence from this distance on |

While a sound plays, a change of any field except `clip` is heard at once, whether gameplay code, a command or the inspector makes it. A destroyed entity takes its sound with it.

## Sounds in the world

A spatial sound gets quieter with distance and moves between the two speakers by the side it comes from; the other ear always hears a little of it. A stereo file is heard as mono there. `play_sound_at` uses the distances 1 and 50.

The player hears at the first entity with an `AudioListener` (a component without fields), otherwise at the active camera. With an orthographic camera only the distance on the screen matters.

## Buses

A bus is a group of sounds with one volume. Every bus goes through **Master**. A project starts with Master, Music and Effects and can have up to 16. **Project → Audio** in the editor changes them, and the project file keeps them:

```json
"audio": {
  "buses": [
    { "name": "Master", "volume": 1 },
    { "name": "Music", "volume": 0.6 },
    { "name": "Effects", "volume": 1 }
  ]
}
```

What gameplay code sets lasts until play mode ends, also across scenes. For a setting of the player, keep the value in a [saved game](saved-games.md):

```zescript
fn on_start() {
    audio.set_bus_volume("Music", save.get_float("music", 1.0));
}
```

Naming a bus that the project does not have is an error that lists the ones it has.

## Sound files

WAV files: PCM with 8, 16, 24 or 32 bits or 32-bit float, mono or stereo, 4,000 to 384,000 Hz. A file stays in memory as a whole while it is in use, so ten minutes of music in CD quality take about 100 MB.

A file is read in the background before its first use. A missing or damaged file gives a warning with the reason, and the game goes on without that sound.

## In the editor

- **Assets** shows the shape of a sound with its length, sample rate and channels. **Play** or a double-click plays it.
- **Drag a sound into the Scene view** to make an entity that plays it from there. **Entity → Sound** makes one without a file.
- Selected spatial sounds show two spheres: full volume inside the small one, silence outside the large one.
- **Project → Audio** has a slider and a level meter for each bus, the number of sounds playing, and the reason when nothing is heard. The middle of a slider is 100 %, the right end 400 %.
- **Pause** in the toolbar holds every sound of the game, **Stop** ends them.

## In game builds

A build packs the sounds that scenes, prefabs and whole paths in scripts name, unchanged, after checking that they can be read. A file that only Rust code names, or a path put together while the game runs, has to be in `build.include` ([What is packed](../building/assets-and-cache.md#what-is-packed)).

## Good to know

- **Another scene:** the sounds of the old scene's entities end; those of `play_sound` and `play_sound_at` ring out.
- **The game pauses itself** ([Pause and speed](time.md), since 0.2.0): an `AudioSource` waits, unless it has `when_paused`. `play_sound` plays, so that the buttons of a menu can click.
- **128 sounds** play at the same time. One more is not started, with one warning.
- **Too loud:** when all sounds together go above full scale, Master is turned down for that moment instead of being cut off.
- **Devices:** the sound follows the default output device of Windows while the game runs. Without a device the game goes on in silence.
- `zovex test`, `zovex bench`, `zovex call` and MCP without an open editor play nothing; `audio.playing` answers there as in the real game.

## Limitations

- WAV files only: no OGG or MP3, and no streaming from disk.
- No effects on buses, no reverb, no Doppler effect and no HRTF; walls do not hold sound back.
- Stereo output only.
