# Prefabs

> **Available since:** 0.1.5 · **Platforms:** Windows x64

A prefab is an entity with everything below it, kept in a file (`.zxprefab`) and placed as often as a game needs it.

## In the editor

- **Create:** drag an entity from the hierarchy onto the Assets panel, or use **Create prefab** in its menu. The entity becomes the first instance.
- **Place:** drag the file into the Scene view, or into the hierarchy to place it below an entity.
- **Change an instance** like any other entity: values, components, and entities taken away or added below it.
- The card **Prefab** in the inspector lists what the instance changes:
  - a button beside each change goes back to the prefab;
  - **Apply to the prefab** writes the instance into the file, and the other instances follow;
  - **Revert all** puts every change back;
  - **Make ordinary entities**, in the menu of the card, cuts the link to the file.

## What follows the file

An instance follows its prefab in everything that was not changed in the instance, also when the file changes while the scene is closed.

The position, the rotation, the parent and the name of an instance are always its own and do not count as changes. Its scale is a value like the others.

## In a running game

```zescript
component Cannon {
    wait: float = 1.0,
    left: float,
}

fn on_update(dt: float) {
    self.left -= dt;
    if self.left <= 0.0 {
        self.left = self.wait;
        let shot = scene.spawn_prefab("prefabs/shot.zxprefab", self.Transform.position);
        entity.send(shot, "fire", 12.0);
    }
}
```

In Rust: `ctx.spawn_prefab("prefabs/shot.zxprefab", position)?` returns the root entity.

The entities are there at once, and their code starts with the next frame at the latest. A [message](messages.md) sent to them in the same frame arrives: their code starts first.

## In game builds

A build packs the prefabs that scenes and scripts use, with their textures, meshes and scripts. Scripts have to name them by their whole path, as above; other paths go into `build.include` ([Assets and the build cache](../building/assets-and-cache.md#what-is-packed)).

## Commands

| Command | What it does |
|---|---|
| `prefab_create` | Saves an entity as a new prefab and links it (edit mode only) |
| `prefab_instantiate` | Places an instance |
| `prefab_info` | What an instance changes, or what a prefab holds and where its instances are |
| `prefab_apply` | Writes an instance into its prefab (edit mode only) |
| `prefab_revert` | Puts changes back, all or the ones named |
| `prefab_unpack` | Cuts the link |

Arguments and permissions are in the list of [commands](../core/commands.md#built-in-commands).

## Limitations

- Prefabs do not contain other prefabs: an instance inside a prefab becomes a plain part of it. There are no variants of prefabs.
- A prefab file does not open on its own: place it, change the instance and apply the changes.
- Undo after creating or applying a prefab puts the scene back, not the prefab file.
- An open scene keeps the version of a prefab it was opened with, until a prefab is applied in it or the scene is opened again. When something else changed the file in the meantime, **Apply to the prefab** is refused instead of overwriting that change.
