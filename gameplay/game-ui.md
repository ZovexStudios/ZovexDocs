# Game UI

> **Available since:** 0.1.8 · **Platforms:** Windows x64 · module `zovex.ui`

The interface of a game: text, pictures, buttons and layouts, for mouse, keyboard and gamepads, with fonts of the project. It works from [ZovexScript](../zovexscript/overview.md) and from [Rust](../programming/rust.md), in the editor, through [commands](../core/commands.md) and in [game builds](../building/game-builds.md). New projects have the module; an older project gets it under **Project → Modules**.

## A menu

The interface is made of entities. A **canvas** covers the whole screen, and **elements** below it are placed inside their parents:

```
Menu            UiCanvas, Script "scripts/menu.zescript"
  Title         UiElement, UiText
  Buttons       UiElement, UiLayout
    Play        UiElement, UiImage, UiText, UiButton (message "play")
    Quit        UiElement, UiImage, UiText, UiButton (message "quit")
```

A pressed button sends a [message](messages.md), which every script and every Rust behaviour gets, or only the entity in the button's `target`:

```zescript
// On the canvas. The first button is chosen, so a gamepad can start at once.
fn on_start() {
    ui.focus(scene.find("Play"));
}

fn on_message(name: string, value: float, from: entity) {
    if name == "play" {
        scene.load("scenes/level1.zxscene");
    }
    if name == "quit" {
        game.quit();
    }
}
```

The same in Rust:

```rust
use zovex_sdk::*;

/// The code of the menu.
pub struct Menu;

impl Behaviour for Menu {
    const NAME: &'static str = "Menu";
    const FIELDS: &'static [Field] = &[];

    fn create(_config: &Config) -> Result<Self> {
        Ok(Menu)
    }

    fn on_start(&mut self, ctx: &mut Context, _entity: Entity) -> Result<()> {
        match ctx.find_entity("Play") {
            Some(play) => ctx.focus_button(play),
            None => Ok(()),
        }
    }

    fn on_message(&mut self, ctx: &mut Context, _entity: Entity, message: &Message) -> Result<()> {
        match message.name {
            "play" => ctx.load_scene("scenes/level1.zxscene")?,
            "quit" => ctx.quit(),
            _ => {}
        }
        Ok(())
    }
}

export_module!(behaviours = [Menu]);
```

`from` is the button. Its `value` tells buttons with the same message apart, such as the levels of a list.

Everything else goes through the fields of the components, like any other component:

```zescript
// On a text element: the coins of the player.
fn on_update(dt: float) {
    self.UiText.text = "Coins: " + str(save.get_int("coins", 0));
}
```

| What | ZovexScript | Rust (`Context`) |
|---|---|---|
| Choose a button for the keyboard and gamepads | `ui.focus(e)` | `focus_button(e)` |
| The button that Enter would press | `ui.focused()` (an invalid entity for none) | `focused_button()` (`Option<Entity>`) |
| The enabled button under the mouse | `ui.hovered()` | `hovered_button()` |

## Making it in the editor

While nothing runs, the elements are made and arranged in the **Game view**, where they look as in the game:

- **Entity → Canvas, Layout, Text, Image** or **Button** puts a new element into the selected canvas or layout, beside another selected element, or into the first canvas. Without a canvas, one is made.
- **Click** selects an element, **drag** moves it, and the **handles** resize it, in steps of 1 unit, or of 10 while snapping is on.
- **Tied to** in the inspector has nine places of the parent: the element stays at that place on every screen. With Shift it also goes there.
- The shapes over the Game view, such as 21:9 or 4:3, show how the interface behaves on other screens.
- In the text field, `\n` is a line break.

## Components

Sizes and positions are in **units** of the canvas. In all points, 0, 0 is the top left corner and 1, 1 the bottom right one; positions go right and down.

**`UiCanvas`** covers the output.

| Field | Default | |
|---|---|---|
| `reference_size` | 1920 × 1080 | The size the interface is made for. On another screen it is scaled so that this area fits; a screen of another shape has more room at two sides |
| `order` | 0 | A canvas with a higher number is drawn on top |
| `visible` | on | |
| `navigation` | on | Arrow keys and gamepads choose its buttons |

**`UiElement`** is a rectangle inside its parent, a canvas or another element.

| Field | Default | |
|---|---|---|
| `anchor` | 0.5, 0.5 | The point of the parent it is placed at |
| `pivot` | 0.5, 0.5 | The point of the element that is put there |
| `position` | 0, 0 | Units to the right of the anchor and below it |
| `size` | 200 × 60 | |
| `relative_size` | 0, 0 | Added to the size: this part of the parent's size. 1, 1 with the size 0, 0 fills the parent |
| `order` | 0 | Among its siblings, a higher number is drawn later |
| `visible` | on | Hidden with everything below it |

**`UiLayout`** puts the elements right below it in a row or a column: `direction` (`Vertical`, `Horizontal`), `spacing` between them, `padding` at the edges, `justify` along the direction and `align` across it (`Start`, `Center`, `End`). The anchor, pivot and position of these elements do not count then, only their size and order.

**`UiText`** draws `text` with a `font`, a `size` in units, `bold`, a `color`, `align` and `vertical_align`. With `wrap` (on) it goes on in the next line where the element ends.

**`UiImage`** fills the element with a `color`, or with a `texture` (PNG or JPEG) in that color; white leaves the picture as it is. `corner_radius` makes round corners.

**`UiButton`** makes the element a button.

| Field | Default | |
|---|---|---|
| `message`, `value` | `click`, 0 | What it sends when it is pressed |
| `target` | none | The entity that gets the message; none is every entity |
| `enabled` | on | |
| `hover_color`, `pressed_color`, `disabled_color` | blue, dark blue, gray | Take the place of the image's color, or of the text's when there is no image |

## Mouse, keyboard and gamepads

- **Mouse:** a button is pressed when the left button goes down and up on it. An image covers what is below it, unless it belongs to the button.
- **Arrow keys, D-pad and left stick** choose the next button in that direction, and go on at the other end. The first press of a direction chooses the first button.
- **Enter, Space and A** press the chosen button.
- Keys and gamepads stay in the topmost visible canvas that has an enabled button and `navigation`: with a pause menu on top of the game, only the menu's buttons are chosen.
- The buttons do not take input away from the game: `input.key_pressed("Space")` is also true in the frame in which Space presses a button.
- Showing a canvas does not stop the game behind it: a pause menu calls `time.pause` ([Pause and speed](time.md), since 0.2.0). Its buttons work in the pause.
- While the game has [captured the mouse](input.md#the-mouse-of-a-camera) there is no pointer. Keys and gamepads still work.

The message arrives in the frame of the press, after `on_update`.

## Fonts

Put a TrueType or OpenType file (`.ttf`, `.otf`) into the project and choose it in the `font` field. It is used without being installed, and a game build brings it along. An empty field is Segoe UI, the font of Windows.

{% hint style="info" %}
Whether a font may be shipped with a game is a matter of its license. The engine does not check it.
{% endhint %}

Letters are drawn at the size in which they are shown, up to 256 pixels high; larger text is stretched from there. Since 0.2.0 only the letters that the texts of a size need are made, when such a text is shown for the first time: about 2 ms for each size. A menu with few sizes opens faster. A file that cannot be used gives a warning, and Segoe UI takes its place.

## Commands

| Command | |
|---|---|
| `ui_layout` | Where the visible elements are, in pixels, in the order in which they are drawn; for another size of the screen with `width` and `height` |
| `ui_press` | Presses a button as the player does, in play mode |

`screenshot` shows the interface over the scene.

## In game builds

A build packs the fonts and pictures that scenes, prefabs and whole paths in scripts name. Files that only Rust code names have to be in `build.include` ([What is packed](../building/assets-and-cache.md#what-is-packed)).

## Limitations

- No text input, sliders, scroll views, drop-down lists or progress bars. A bar is an image whose `relative_size` the game changes.
- Elements are not cut off by their parents, and pictures have no nine-slice borders.
- No interface in the world, such as on a wall or over a character.
- No kerning, no ligatures, and no scripts that join letters or run from right to left (Arabic, Hebrew, Hindi).
- No animations of elements; gameplay code can change their fields every frame.
