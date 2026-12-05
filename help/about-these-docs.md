# About these docs

These docs live in the public [ZovexDocs](https://github.com/ZovexStudios/ZovexDocs) repository and are published with GitBook.

## How they are checked

| Check | Where | Tool |
|---|---|---|
| Navigation, links and anchors, version consistency, "Available since" lines, sensitive content | Every push (GitHub Actions) | `tools/check_docs.py` |
| ZovexScript examples compile; reference tables match the engine; CLI commands and engine commands exist | Locally, before each release, with an engine build | `tools/verify_engine.py` |

The engine is private, so engine-backed checks never run in public CI, and the CI holds no secrets.

## What is not documented here

Engine source code, internal architecture details and unreleased plans are not part of these public docs.

## Feedback

Send corrections to **contact@zovexstudios.com**.
