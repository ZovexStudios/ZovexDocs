# Test specs

> **Available since:** 0.1.0 · **Platforms:** Windows x64

A test spec is a JSON file in `tests\*.zxtest`. `zovex test` runs every spec. The `game_test` command runs one spec given as arguments.

```json
{
  "frames": 120,
  "asserts": [
    {"entity": "Ball", "component": "Transform", "field": "position", "op": "changed"},
    {"entity": "Lamp", "component": "Light", "field": "intensity", "op": "gt", "value": 1.0}
  ]
}
```

The scene plays for `frames` frames at a fixed time step. Then the assertions are checked, and the scene is restored. A game that [ends itself](../gameplay/scenes.md) stops the test early; its assertions are checked then (since 0.1.5).

| `op` | Works on | Passes when |
|---|---|---|
| `changed` | any field | the value differs from the value before play |
| `eq` | any field | the value equals `value` |
| `gt` / `lt` | numbers | the value is greater / less than `value` |

```powershell
zovex test --project C:\Games\MyGame
```

The command exits with code 1 if any assertion fails, so it can run in CI on a machine with a GPU.
