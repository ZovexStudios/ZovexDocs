# About these docs

These docs live in the public [ZovexDocs](https://github.com/ZovexStudios/ZovexDocs) repository and are published with GitBook at [docs.zovexstudios.com](https://docs.zovexstudios.com). That address redirects to the GitBook site (`zovex-studios.gitbook.io`).

## How they are checked

| Check | Where | Tool |
|---|---|---|
| Navigation, links and anchors, version consistency, "Available since" lines, sensitive content | Every push (GitHub Actions) | `tools/check_docs.py` |
| ZovexScript examples compile; reference tables match the engine; CLI commands and engine commands exist | Locally, before each release, with an engine build | `tools/verify_engine.py` |
| Every page of the published site loads, its links point at known pages, and its text matches this repository | After each push that GitBook imports | `tools/gitbook_publish.py verify` |
| `docs.zovexstudios.com` resolves, uses HTTPS and redirects page addresses to the site | Before each release | `tools/check_domain.py` |

The engine is private, so engine-backed checks never run in public CI, and the CI holds no secrets.

## What is not documented here

Engine source code, internal architecture details and unreleased plans are not part of these public docs.

## Feedback

Send corrections to **contact@zovexstudios.com**.
