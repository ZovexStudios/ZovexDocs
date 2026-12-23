# Test specs

> **Available since:** 0.1.0 (input, `scene` and `saved` since 0.2.0) · **Platforms:** Windows x64

A test spec is a JSON file in `tests\*.zxtest`. It plays the game without a window and says what has to come of it. `zovex test` runs every spec. The `game_test` command runs one spec given as arguments.

```json
{
  "scene": "scenes/menu.zxscene",
  "frames": 600,
  "input": [
    {"frame": 30, "press": ["Enter"]},
    {"frame": 60, "down": ["D"]},
    {"frame": 200, "press": ["Space"]},
    {"frame": 400, "up": ["D"]}
  ],
  "asserts": [
    {"scene": "scenes/level1.zxscene"},
    {"saved": "coins", "op": "gt", "value": 2},
    {"entity": "Player", "component": "Transform", "field": "position", "op": "changed"}
  ]
}
```

- **`scene`** is where it starts: the main scene, unless the spec names another one.
- **`frames`** (1 to 100,000) of `dt` seconds each (1/60). A game that [ends itself](../gameplay/scenes.md) stops the test early; its assertions are checked then (since 0.1.5).
- **`input`** is what the player does before a frame, counted from 0. `down` holds controls until `up` lets go of them, `press` is a tap of one frame, and `"mouse": [x, y]` moves the pointer to a pixel of the picture, which has the size of the project's window. Controls have the names of the [input actions](../gameplay/input.md#setting-up-actions): `D`, `Space`, `Mouse:Left`, `Pad:A`. An axis goes all the way: `Pad:LeftX` to the right, `-Pad:LeftX` to the left.
- **`asserts`** are checked after the last frame:

| Asks for | What it is |
|---|---|
| `entity`, `component`, `field` | A field of the first entity with this name |
| `saved` | A value that the game [keeps](../gameplay/saved-games.md) |
| `scene` | The scene that runs then |

| `op` | Works on | Passes when |
|---|---|---|
| `changed` | any field or value | it differs from the one before play |
| `eq` | any field or value | it equals `value` |
| `gt` / `lt` | numbers | it is greater / less than `value` |

```powershell
zovex test --project C:\Games\MyGame
```

The command exits with code 1 if an assertion fails, so it can run in CI on a machine with a GPU. Since 0.2.0 it also does when a script or Rust code of the game stops with an error.

**Every run is the same** (since 0.2.0): a test starts without saved games and leaves your own alone, gets the same [random numbers](../gameplay/overview.md#random-numbers) every time, and does not see the keyboard of the computer.

## Playing over MCP

`play_step` takes the same `input`: a client plays the game a few frames at a time, looks at it with `screenshot`, and decides what to do next. What is down stays down in later calls.
