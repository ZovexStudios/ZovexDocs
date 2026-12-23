# Input actions and gamepads

> **Available since:** 0.1.5 · **Platforms:** Windows x64

An **action** is what the player does, such as `jump` or `move_x`, with the controls that do it. Gameplay code asks for the action. The game then works with every device that is bound to it, and the controls change without touching the code.

```zescript
component Player {
    speed: float = 5.0,
}

fn on_update(dt: float) {
    self.Transform.position.x += input.action("move_x") * self.speed * dt;
    if input.action_pressed("jump") {
        self.RigidBody.velocity.y = 6.0;
    }
}
```

| Function | What it gives |
|---|---|
| `input.action(name)` | The value from −1 to 1: the controls added up |
| `input.action_down(name)` | True from half of the way on |
| `input.action_pressed(name)` | True in the frame the action goes down |
| `input.action_released(name)` | True in the frame it is let go |

In Rust, the same functions belong to the `Context`: `ctx.action("move_x")?`, `ctx.action_pressed("jump")?`.

An action that the project does not have is an error that names the ones it has.

## Setting up actions

**Project → Input** in the editor lists the actions, adds and removes controls, and shows the values while the game runs. The project file keeps them:

```json
"input": {
  "actions": {
    "move_x": ["D", "Right", "Pad:LeftX", "-A", "-Left"],
    "jump": ["Space", "Pad:A"]
  }
}
```

| Control | Names |
|---|---|
| Key | `A`–`Z`, `0`–`9`, `F1`–`F12`, `Space`, `Enter`, `Escape`, `Tab`, `Backspace`, `Left`, `Right`, `Up`, `Down`, `Shift`, `Ctrl`, `Alt`, … (the names of `input.key_down`) |
| Mouse button | `Mouse:Left`, `Mouse:Right`, `Mouse:Middle` |
| Gamepad button | `Pad:` with `A`, `B`, `X`, `Y`, `LeftShoulder`, `RightShoulder`, `Back`, `Start`, `LeftStick`, `RightStick`, `DPadUp`, `DPadDown`, `DPadLeft`, `DPadRight` |
| Gamepad axis | `Pad:` with `LeftX`, `LeftY`, `RightX`, `RightY` (−1 to 1; right and up are positive), `LeftTrigger`, `RightTrigger` (0 to 1) |

A `-` in front turns a control around: `-A` is −1 while A is held.

The buttons of the game's interface need no actions: arrow keys, Enter, Space and gamepads choose and press them on their own ([Game UI](game-ui.md#mouse-keyboard-and-gamepads)).

New projects start with `move_x`, `move_y`, `jump` and `fire`. Projects from before 0.1.5 have no actions until you add some; `input.key_down` and the other functions work as before.

## The mouse of a camera

> **Available since:** 0.2.0

A camera that turns with the mouse needs its movement, and no pointer that stops at the edge of the screen. `input.capture_mouse(true)` hides the pointer and keeps it in the window; the mouse then moves without an end.

```zescript
component Look {
    yaw: float,
    speed: float = 0.15,
}

fn on_start() {
    input.capture_mouse(true);
}

fn on_update(dt: float) {
    self.yaw -= input.mouse_dx() * self.speed;
    self.Transform.rotation = quat_euler(0.0, self.yaw, 0.0);
    if input.key_pressed("Escape") {
        input.capture_mouse(!input.mouse_captured());
    }
}
```

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| How far the mouse moved in this frame, in pixels | `input.mouse_dx()`, `input.mouse_dy()` | `mouse_delta()` |
| Its wheel, in notches; above 0 away from the player | `input.mouse_wheel()` | `mouse_wheel()` |
| Take the mouse, give it back | `input.capture_mouse(true)`, `input.capture_mouse(false)` | `capture_mouse(true)`, `capture_mouse(false)` |
| Whether the game has it | `input.mouse_captured()` | `mouse_captured()` |

- The movement is the way of the whole frame: do not multiply it by `dt`. The speed and the acceleration that are set for the pointer in Windows are in it.
- While the mouse is captured, the [interface](game-ui.md) has no pointer; keys and gamepads still choose its buttons. Give the mouse back for a menu. The pointer appears where it was.
- Every scene starts with the pointer. A window that is not in front never has the mouse; when the player comes back to the game, it is captured again.
- In the editor, **Escape** gives the mouse back while the game goes on, and a click into the Game view gives it to the game again. The game gets the Escape key, too.

## Gamepads

Up to four gamepads are read through XInput, the gamepad interface of Windows.

{% hint style="info" %}
Controllers without XInput are not supported: the ones that speak only DirectInput, and PlayStation controllers without an XInput driver.
{% endhint %}

- **Actions read every gamepad.** The one that is moved the most decides.
- **One gamepad of several**, for several players at one computer:

```zescript
component PadPlayer {
    pad: int,
    speed: float = 5.0,
}

fn on_update(dt: float) {
    if !input.pad_connected(self.pad) {
        return;
    }
    self.Transform.position.x += input.pad_axis(self.pad, "LeftX") * self.speed * dt;
    if input.pad_pressed(self.pad, "A") {
        input.pad_rumble(self.pad, 0.3, 0.3);
    }
    if input.pad_pressed(self.pad, "B") {
        input.pad_rumble(self.pad, 0.0, 0.0);
    }
}
```

- **Numbers:** gamepads are numbered 0 to 3.
- **Dead zones are taken out:** a stick that is not touched is exactly 0.
- **Rumble:** the two numbers are the low and the high motor, from 0 to 1. They run until they are set to 0. They also stop while the game is [paused](time.md), when play mode ends and when the program closes.
- **Plugging in while the game runs** works: the gamepad is found within about four seconds.

A window without the focus gets no input from gamepads. In the editor, the game gets it only while the Game view is in front, as it does keys and the mouse ([Play mode](../editor/play-mode.md#where-the-game-plays)).

## Limitations

- An action counts every gamepad; it cannot be limited to one of them.
- Players cannot change the controls of a built game, unless the game offers that itself with the `pad_…` and `key_…` functions.
- 0.1.5 was not tested with a real gamepad. The engine's side was tested with set values.
