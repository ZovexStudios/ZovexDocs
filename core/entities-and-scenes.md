# Entities, components and scenes

> **Available since:** 0.1.0 · **Platforms:** Windows x64

## Entities and components

A scene is a set of **entities**. Each entity holds **components**: data such as `Transform`, `MeshRenderer` or `RigidBody`. The fields of every component are described by reflection. The same description drives:

- the inspector;
- saving and loading scenes;
- MCP tool schemas;
- ZovexScript type checking.

All built-in components are listed in the [components reference](components.md). `component_types` returns the same list with JSON schemas.

## Hierarchy

An entity can have a parent (`Parent` component, or `entity_set_parent`). A child's `Transform` is relative to its parent. A parent cycle is refused.

## Scenes

Scenes are JSON files (`.zxscene`) in the project.

| Command | What it does |
|---|---|
| `scene_new` | Starts an empty scene |
| `scene_load` | Loads a scene file |
| `scene_save` | Saves the open scene |
| `scene_info` | Lists the entities of the open scene |

When a scene is loaded, references between entities are remapped to the new ids. A broken or invalid scene file is refused, and the scene that was open stays unchanged.

A running game can go on in another scene ([Changing scenes](../gameplay/scenes.md)).

## Prefabs

Since 0.1.5 an entity with everything below it can be kept in a file and placed many times. The copies follow the file and keep their own changes ([Prefabs](../gameplay/prefabs.md)).

## Example: create an entity

In the editor's Console tab (or as MCP tool calls):

```
entity_create {"name": "Crate", "position": [0, 2, 0], "components": ["MeshRenderer"]}
scene_save {}
```

`entity_create` takes a name, an optional parent id and position, and a list of component **names** that are added with default values. Set field values afterwards with `component_set`.

{% hint style="info" %}
Each `zovex call` opens the project in a new process. Scene changes made with `zovex call` are not saved and are lost when that process exits. For editing, use the editor or an MCP session, which keep the scene open, and save with `scene_save`. `zovex call` is suited to reading state, tests and settings that commands write to disk directly (for example `project_set`).
{% endhint %}
