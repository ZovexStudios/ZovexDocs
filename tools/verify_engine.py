#!/usr/bin/env python3
"""Check the documentation against a real Zovex Engine build (run locally, not in CI).

The engine is private, so public CI cannot run these checks. Run them before a release:

    python tools/verify_engine.py --zovex C:\\path\\to\\release\\bin\\zovex.exe [--write] [--runtimes DIR]

What it does:
  1. Creates a throw-away 3D Mixed project (ZovexScript + Rust) in a temporary folder, so the
     commands of every module are registered (never touches your projects; needs engine 0.1.2+).
  2. Generates the reference tables from the engine itself:
       - core/components.md      <- `zovex call component_types`
       - zovexscript/engine-api.md <- `zovex call script_api`
       - core/commands.md        <- `zovex commands`
     With --write the generated blocks are written; without it, a difference is an error.
  3. Compiles every ```zescript code block with `zovex script check`
     (blocks preceded by <!-- no-check --> are skipped, e.g. deliberate error examples).
  4. Checks every ```rust block as the project's native/src/lib.rs with `cargo check --offline`
     against the SDK copy in that project (blocks preceded by <!-- no-check --> are skipped).
     Needs a Rust toolchain; without one the check fails and says so.
  5. Checks that every `zovex <command>` mentioned in the docs is a real CLI command, that every
     `zovex <command> <subcommand>` in code is listed in `zovex --help` (or `zovex hub help`),
     and every backticked engine command name (snake_case) used as a tool is registered.
  6. Builds a throw-away ZovexScript game the way the docs describe (engine 0.1.3+): `zovex build`
     with the release's precompiled runtimes (or --runtimes), then `zovex package verify`. The keys
     of the real build.json must be the ones building/packages.md documents, the twelve stages of
     `zovex build report` must be the bold names listed in building/game-builds.md, and
     `zovex runtime list` must verify the four configurations of building/configurations.md.

Only the Python standard library is used.
"""

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEGIN = "<!-- generated:{name}:begin -->"
END = "<!-- generated:{name}:end -->"


def run(zovex, *args, project=None):
    cmd = [zovex, *args] + (["--project", str(project)] if project else [])
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout, p.stderr


def md_pages():
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "node_modules" not in p.parts)


def replace_block(path, name, body, write, errors):
    text = path.read_text(encoding="utf-8")
    b, e = BEGIN.format(name=name), END.format(name=name)
    if b not in text or e not in text:
        errors.append(f"{path.relative_to(ROOT)}: missing generated block '{name}'")
        return
    head, rest = text.split(b, 1)
    _, tail = rest.split(e, 1)
    new = f"{head}{b}\n{body.rstrip()}\n{e}{tail}"
    if new != text:
        if write:
            path.write_text(new, encoding="utf-8", newline="\n")
            print(f"updated {path.relative_to(ROOT)} [{name}]")
        else:
            errors.append(f"{path.relative_to(ROOT)}: block '{name}' is out of date (run with --write)")


def components_table(data):
    out = ["| Component | Field | Type | Values |", "|---|---|---|---|"]
    for t in data:
        for i, f in enumerate(t["fields"]):
            values = ", ".join(f"`{v}`" for v in f["schema"].get("enum", []))
            out.append(f"| {'**' + t['name'] + '**' if i == 0 else ''} | `{f['name']}` | {f['type']} | {values} |")
    return "\n".join(out)


def script_api_table(data):
    out = ["| Function | Description |", "|---|---|"]
    for f in data["functions"]:
        doc = f["doc"].replace("|", "\\|").replace("<", "&lt;")
        out.append(f"| `{f['signature']}` | {doc} |")
    out += ["", "Components, reached through `self.<Component>.<field>` and in the same way through any other entity:", "",
            "| Component | Fields |", "|---|---|"]
    for c in data["components"]:
        out.append(f"| `{c['name']}` | {', '.join('`' + x + '`' for x in c['fields'])} |")
    return "\n".join(out)


def commands_table(text):
    out = ["| Command | Permission | Dangerous | Description |", "|---|---|---|---|"]
    names = []
    for line in text.splitlines():
        m = re.match(r"^(\w+)\s+(\S+)\s+(.*)$", line.strip())
        if not m:
            continue
        name, perm, desc = m.groups()
        dangerous = desc.startswith("[dangerous]")
        desc = desc.removeprefix("[dangerous]").strip().replace("|", "\\|").replace("<", "&lt;")  # <name> would be a tag
        names.append(name)
        out.append(f"| `{name}` | {perm} | {'yes' if dangerous else ''} | {desc} |")
    return "\n".join(out), names


def build_checks(a, tmp, errors):
    """A real ZovexScript game build, as building/game-builds.md describes it."""
    project = tmp / "BuildCheck"
    code, out, err = run(a.zovex, "new", str(project), "--template", "3d")
    if code != 0:
        errors.append(f"cannot create the build check project: {err or out}")
        return
    game = tmp / "BuildCheckGame"
    extra = ["--runtimes", a.runtimes] if a.runtimes else []
    code, out, err = run(a.zovex, "build", "--out", str(game), *extra, project=project)
    if code != 0:
        errors.append("game build failed (pass a release's bin\\zovex.exe or --runtimes):\n" + (out + err)[-3000:])
        return
    code, out, err = run(a.zovex, "package", "verify", str(game))
    if code != 0:
        errors.append(f"package verify refused the build:\n{out}{err}")

    manifest = json.loads((game / "build.json").read_text(encoding="utf-8"))
    text = (ROOT / "building/packages.md").read_text(encoding="utf-8")
    section = text.split("\n## build.json", 1)[1].split("\n## ", 1)[0]
    documented = set()
    for cell in re.findall(r"^\| ([^|]+) \|", section, re.M):
        documented |= set(re.findall(r"`([a-z_]+)`", cell))
    if set(manifest) - documented:
        errors.append(f"building/packages.md: build.json keys not documented: {sorted(set(manifest) - documented)}")
    if documented - set(manifest):
        errors.append(f"building/packages.md: documented build.json keys a build does not write: "
                      f"{sorted(documented - set(manifest))}")

    code, out, err = run(a.zovex, "build", "report", project=project)
    stages = [x["name"] for x in json.loads(out)["stages"]]
    text = (ROOT / "building/game-builds.md").read_text(encoding="utf-8")
    section = text.split("\n## The stages of a build", 1)[1].split("\n## ", 1)[0]
    listed = re.findall(r"^\d+\. \*\*([^*]+)\*\*", section, re.M)
    if listed != stages:
        errors.append(f"building/game-builds.md: stages {listed} differ from the engine's {stages}")

    code, out, err = run(a.zovex, "runtime", "list", *extra)
    runtimes = {r["configuration"]: r["status"] for r in json.loads(out)} if code == 0 else {}
    text = (ROOT / "building/configurations.md").read_text(encoding="utf-8")
    for configuration in ("debug", "development", "test", "shipping"):
        if runtimes.get(configuration) != "ok":
            errors.append(f"runtime list: the {configuration} runtime is {runtimes.get(configuration, 'missing')}")
        if configuration.capitalize() not in text:
            errors.append(f"building/configurations.md: does not describe {configuration.capitalize()}")
    print(f"built a game ({manifest['configuration']}, {len(manifest['files'])} files, {len(stages)} stages), "
          f"package verified, runtimes: {', '.join(f'{k} {v}' for k, v in runtimes.items())}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zovex", required=True, help="path to zovex.exe")
    ap.add_argument("--write", action="store_true", help="update generated blocks")
    ap.add_argument("--runtimes", help="runtime catalog, if --zovex is not a release's bin\\zovex.exe")
    a = ap.parse_args()
    errors = []
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="zovexdocs_"))
    try:
        project = tmp / "DocsCheck"
        code, out, err = run(a.zovex, "new", str(project), "--template", "3d", "--language", "mixed")
        if code != 0:
            sys.exit(f"cannot create a temporary project: {err or out}")

        code, out, _ = run(a.zovex, "call", "component_types", project=project)
        replace_block(ROOT / "core/components.md", "components", components_table(json.loads(out)), a.write, errors)
        code, out, _ = run(a.zovex, "call", "script_api", project=project)
        replace_block(ROOT / "zovexscript/engine-api.md", "script-api", script_api_table(json.loads(out)), a.write, errors)
        code, out, _ = run(a.zovex, "commands", project=project)
        table, registered = commands_table(out)
        replace_block(ROOT / "core/commands.md", "commands", table, a.write, errors)

        # ZovexScript examples must compile.
        blocks = 0
        for page in md_pages():
            text = page.read_text(encoding="utf-8")
            for m in re.finditer(r"(<!-- no-check -->\s*)?```zescript\n(.*?)```", text, re.S):
                if m.group(1):
                    continue
                blocks += 1
                f = project / "scripts" / f"doc_example_{blocks}.zescript"
                f.write_text(m.group(2), encoding="utf-8")
                code, out, err = run(a.zovex, "script", "check", str(f), project=project)
                if code != 0:
                    line = text[: m.start()].count("\n") + 1
                    errors.append(f"{page.relative_to(ROOT)}:{line}: zescript example does not compile:\n{out}{err}")
        print(f"compiled {blocks} ZovexScript examples")

        # Rust examples must compile against the SDK copy of the project (nothing is run).
        cargo = os.environ.get("CARGO") or shutil.which("cargo")
        lib = project / "native" / "src" / "lib.rs"
        env = dict(os.environ, CARGO_TARGET_DIR=str(tmp / "target"))
        rust_blocks = 0
        for page in md_pages():
            text = page.read_text(encoding="utf-8")
            for m in re.finditer(r"(<!-- no-check -->\s*)?```rust\n(.*?)```", text, re.S):
                if m.group(1):
                    continue
                rust_blocks += 1
                line = text[: m.start()].count("\n") + 1
                if not cargo:
                    errors.append(f"{page.relative_to(ROOT)}:{line}: cargo not found; the Rust example cannot be checked")
                    continue
                lib.write_text(m.group(2), encoding="utf-8")
                p = subprocess.run([cargo, "check", "--quiet", "--offline"], cwd=project / "native", env=env,
                                   capture_output=True, text=True, encoding="utf-8")
                if p.returncode != 0:
                    errors.append(f"{page.relative_to(ROOT)}:{line}: rust example does not compile:\n{p.stderr}")
        print(f"checked {rust_blocks} Rust examples")

        # CLI commands mentioned in the docs must exist.
        _, help_text, help_err = run(a.zovex, "--help")
        help_text += help_err
        cli = set(re.findall(r"^\s{2}([a-z][a-z-]+)\b", help_text, re.M))
        for page in md_pages():
            for m in re.finditer(r"\bzovex ([a-z][a-z-]+)", page.read_text(encoding="utf-8")):
                if m.group(1) not in cli:
                    errors.append(f"{page.relative_to(ROOT)}: unknown CLI command 'zovex {m.group(1)}'")

        # Engine commands named as `name` next to call/tool wording must be registered.
        known = set(registered) | {"example_text_stats", "greeter_hello"}
        for page in md_pages():
            text = page.read_text(encoding="utf-8")
            for m in re.finditer(r"zovex call ([a-z_]+)", text):
                if m.group(1) not in known:
                    errors.append(f"{page.relative_to(ROOT)}: 'zovex call {m.group(1)}' is not a registered command")
            for m in re.finditer(r"`([a-z]+_[a-z_]+)`\s*(?:tool|command)", text):
                if m.group(1) not in known:
                    errors.append(f"{page.relative_to(ROOT)}: `{m.group(1)}` is not a registered command")
        print(f"{len(registered)} registered engine commands, {len(cli)} CLI commands")

        # Subcommands written in code (`zovex runtime list`, `zovex.exe cache info`) must exist.
        subs = {}
        for m in re.finditer(r"^\s{2}([a-z][a-z-]+) ([a-z][a-z-]+(?: \| [a-z][a-z-]+)*)", help_text, re.M):
            subs.setdefault(m.group(1), set()).update(x.strip() for x in m.group(2).split("|"))
        _, hub_text, hub_err = run(a.zovex, "hub", "help")
        subs["hub"] = {"help"}
        for line in (hub_text + hub_err).splitlines():
            if re.match(r"^\s{2}[a-z]", line):
                for alternative in line.strip().split(" | "):
                    subs["hub"].add(re.match(r"[a-z][a-z-]*", alternative).group(0))
        for page in md_pages():
            text = page.read_text(encoding="utf-8")
            for code in re.finditer(r"```.*?```|`[^`\n]+`", text, re.S):
                for m in re.finditer(r"\bzovex(?:\.exe)? ([a-z][a-z-]+) ([a-z][a-z-]+)\b", code.group(0)):
                    cmd, sub = m.groups()
                    if cmd in subs and sub not in subs[cmd]:
                        errors.append(f"{page.relative_to(ROOT)}: unknown subcommand 'zovex {cmd} {sub}'")
        print(f"subcommands known for: {', '.join(sorted(subs))}")

        build_checks(a, tmp, errors)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for e in errors:
        print("ERROR", e)
    print("engine check:", "FAILED" if errors else "OK")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
