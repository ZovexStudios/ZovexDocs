# Crash reports

> **Available since:** 0.2.0 · **Platforms:** Windows x64

A program that ends because of an error leaves a report: games, the editor, the Hub and `zovex`. It covers panics of Rust code, access violations and other hardware errors, a stack that ran out, and a damaged heap, on every thread.

**The report stays on the computer.** Nothing sends it.

```
Zovex crash report

what      access violation: writing to 0x40
where     native_fall_native-….dll+0x4230
thread    main (6612)
when      2026-12-23 10:49:50, 1.0 s after the start
program   zovex_game 0.2.0 (development)
system    Windows 10.0 build 26300
processor …, 20 threads, 16068 MB of memory
project   Native Fall
graphics  …, Direct3D 12, shader model 6.7, driver …
memory    137 MB in use

The calls, the last one first:
  native_fall_native-….dll+0x4230  native_fall_native::look_up_the_score, native\src\lib.rs line 9
  …

The last lines of the log:
…
```

## Where they are

| Program | Folder |
|---|---|
| A built game | `%LOCALAPPDATA%\ZovexGames\<game>\crashes\`, beside its [saved games](../gameplay/saved-games.md) |
| A game that runs from its project, and the editor with a project open | `.zovex\crashes\` of the project |
| `zovex`, the Hub, and the editor before a project is open | `%LOCALAPPDATA%\ZovexEngine\crashes\` |

A message names the file, except in automated runs. A program writes at most three reports, and the engine never deletes one.

A report has no texts of the game other than the last 200 lines of its log. It can have folder names, so look at it before you send it to someone.

## The place in your Rust code

New Rust and mixed projects are built with line tables, so a report names the function and the line. A project made before 0.2.0 gets them with these lines in `native\Cargo.toml`:

```toml
[profile.release]
debug = "line-tables-only"
```

- The names come from the symbol file (PDB) beside the library, never from a server. A library in a built game comes without it.
- A name with "near" is the next known function before that place, and may be the wrong one.
- The engine's own functions have no names in the reports: releases have no symbol files.

## The editor

After an internal error the editor writes the unsaved scene and scripts to `.zovex\recovered\` of the project (`recovered-2` and so on when there is one). The saved files stay as they were. After an access violation or a damaged heap it does not, because nothing in the memory can be trusted then.

## Limitations

- Not covered: what ends a program at once, without asking anyone, such as the task manager, `std::process::abort` or no memory left; and errors in a plugin that handles them itself.
- When the heap is damaged, there are no names, and no message appears.
