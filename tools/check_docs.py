#!/usr/bin/env python3
"""Static checks for the documentation (runs in CI; standard library only, no secrets).

    python tools/check_docs.py

Checks:
  - navigation: every SUMMARY.md link exists, appears once, and every page is listed; each
    SUMMARY.md title equals its page's first heading, and each group's id (the URL segment of its
    pages) is the folder of its pages;
  - links: relative links and #anchors point at existing files and headings;
  - fences: no ```text, which GitBook changes;
  - versions: VERSION matches README.md, has a release page, and no page claims
    "Available since" a version newer than VERSION; reference pages carry that line;
  - sensitive content: local paths, keys, tokens, private e-mail addresses, internal
    source paths, prices;
  - files: no tracked Python bytecode (it records local paths), engine binaries, game packages
    or Rust source files (the engine is private; examples live in the pages);
  - platforms: Windows x64 is the only platform; a line naming another one must call it planned,
    not supported or not available (or sit under such a heading).
"""

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".github", "tools", "node_modules", ".gitbook"}
# Pages that are not feature references and so need no "Available since" line.
NO_SINCE = {"README.md", "SUMMARY.md", "releases/README.md", "releases/versioning.md",
            "help/faq.md", "help/troubleshooting.md", "help/known-limitations.md",
            "help/about-these-docs.md", "security/reporting.md"}

SENSITIVE = [
    (r"[A-Za-z]:\\Users\\", "local user path"),
    (r"/(?:c|d)/Users/", "local user path"),
    (r"Projelerim", "local project path"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"\bgithub_pat_[A-Za-z0-9_]{20,}", "GitHub token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS key"),
    (r"\bsk-[A-Za-z0-9]{20,}", "API key"),
    (r"\b[0-9a-f]{64}\.private\b|private\.hex\s*[:=]\s*[0-9a-f]{16,}", "private key material"),
    (r"users\.noreply\.github\.com", "personal e-mail address"),
    (r"\bcrates/zovex_|\bsrc/[a-z_]+\.rs\b", "internal source path"),
    (r"[$€£]\s?\d|\b\d+\s?(?:USD|EUR|TRY)\b", "price"),
]
ALLOWED_EMAILS = {"contact@zovexstudios.com"}
FORBIDDEN_FILES = re.compile(r"(^|/)__pycache__/|\.(pyc|pyo|exe|dll|pdb|lib|zxpak|rs)$", re.I)
OTHER_PLATFORMS = re.compile(r"\b(linux|macos|mac os|android|ios|playstation|xbox|nintendo)\b", re.I)
NOT_AVAILABLE = re.compile(r"planned|not supported|unsupported|not available", re.I)


def tracked_files():
    """The repository's tracked files; without Git (an exported copy), every file."""
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
        return [f for f in out.decode("utf-8").split("\0") if f]
    except (OSError, subprocess.CalledProcessError):
        return [x.relative_to(ROOT).as_posix() for x in ROOT.rglob("*") if x.is_file() and ".git" not in x.parts]


def pages():
    out = []
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT)
        if not set(rel.parts[:-1]) & SKIP_DIRS:
            out.append(rel.as_posix())
    return sorted(out)


def slug(heading):
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return re.sub(r"\s", "-", s)


def anchors(text):
    return {slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*$", text, re.M)}


def version_tuple(v):
    return tuple(int(x) for x in v.split("."))


def main():
    errors = []
    all_pages = pages()
    texts = {p: (ROOT / p).read_text(encoding="utf-8") for p in all_pages}

    # Navigation.
    summary = texts.get("SUMMARY.md", "")
    nav = re.findall(r"^\s*[*-] \[[^\]]+\]\(([^)\s]+)", summary, re.M)
    seen = set()
    for link in nav:
        if link.startswith("http"):
            continue
        if link in seen:
            errors.append(f"SUMMARY.md: '{link}' is listed twice")
        seen.add(link)
        if link not in texts:
            errors.append(f"SUMMARY.md: '{link}' does not exist")
    for p in all_pages:
        if p != "SUMMARY.md" and p not in seen:
            errors.append(f"{p}: not listed in SUMMARY.md")
    # GitBook's Git Sync builds the site from SUMMARY.md: a page's title is its SUMMARY.md title (the
    # file's first heading is dropped), and a group's id is the URL segment of its pages.
    groups = []
    for line in summary.splitlines():
        m = re.match(r'^## (.+?)(?:\s*<a href="#([\w-]+)" id="\2"></a>)?\s*$', line)
        if m:
            groups.append((m.group(1), m.group(2), set()))
            continue
        m = re.match(r"^\s*[*-] \[([^\]]+)\]\(([^)\s]+)", line)
        if not m or m.group(2).startswith("http"):
            continue
        h1 = re.search(r"^# (.+?)\s*$", texts.get(m.group(2), ""), re.M)
        if m.group(2) in texts and (not h1 or h1.group(1) != m.group(1)):
            errors.append(f"SUMMARY.md: title '{m.group(1)}' differs from the first heading of {m.group(2)}")
        if groups:
            groups[-1][2].add(m.group(2).split("/")[0])
    for title, gid, folders in groups:
        if gid is None and not re.fullmatch(r"[A-Za-z0-9 -]+", title):
            errors.append(f'SUMMARY.md: group \'{title}\' needs an id: ## {title} <a href="#id" id="id"></a>')
        elif folders != {gid or title.lower().replace(" ", "-")}:
            errors.append(f"SUMMARY.md: group '{title}' has the id '{gid or title.lower().replace(' ', '-')}' "
                          f"(its URL segment), but its pages are in {sorted(folders)}")

    # Links and anchors.
    for p, text in texts.items():
        base = pathlib.PurePosixPath(p).parent
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
            target = m.group(1)
            if re.match(r"^(https?|mailto):", target):
                continue
            path, _, frag = target.partition("#")
            dest = (base / path).as_posix() if path else p
            dest = str(pathlib.PurePosixPath(dest))
            parts = []
            for part in dest.split("/"):
                if part == "..":
                    if parts:
                        parts.pop()
                elif part != ".":
                    parts.append(part)
            dest = "/".join(parts)
            if not (ROOT / dest).exists():
                errors.append(f"{p}: broken link '{target}'")
            elif frag and dest.endswith(".md") and slug(frag) not in anchors(texts.get(dest, "")):
                errors.append(f"{p}: missing anchor '{target}'")

    # GitBook stores a ```text fence as a plain one: the published page would differ from its source.
    for p, text in texts.items():
        for m in re.finditer(r"^ *```text *$", text, re.M):
            line = text[: m.start()].count("\n") + 1
            errors.append(f"{p}:{line}: a listing takes a fence without 'text'")

    # Versions.
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append(f"VERSION: '{version}' is not X.Y.Z")
    else:
        if f"Zovex Engine {version}" not in texts.get("README.md", ""):
            errors.append(f"README.md: does not name the documented version {version}")
        if f"releases/v{version}.md" not in texts:
            errors.append(f"releases/v{version}.md: missing release page for VERSION")
        for p, text in texts.items():
            for v in re.findall(r"Available since:?\**\s*(\d+\.\d+\.\d+)", text):
                if version_tuple(v) > version_tuple(version):
                    errors.append(f"{p}: 'Available since {v}' is newer than VERSION {version}")
            if p not in NO_SINCE and not p.startswith("releases/v") and "Available since" not in text:
                errors.append(f"{p}: no 'Available since' line")

    # Sensitive content.
    for p, text in texts.items():
        for pat, what in SENSITIVE:
            for m in re.finditer(pat, text):
                line = text[: m.start()].count("\n") + 1
                errors.append(f"{p}:{line}: possible {what}: '{m.group(0)}'")
        for m in re.finditer(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
            if m.group(0).lower() not in ALLOWED_EMAILS:
                line = text[: m.start()].count("\n") + 1
                errors.append(f"{p}:{line}: e-mail address '{m.group(0)}' is not an official contact")

    # Files that must not be in a public repository.
    for f in tracked_files():
        if FORBIDDEN_FILES.search(f):
            errors.append(f"{f}: compiled, binary or source file in the public repository")

    # Other platforms are planned or unsupported, never available.
    for p, text in texts.items():
        section = ""
        for n, line in enumerate(text.splitlines(), 1):
            heading = re.match(r"^#{1,6}\s+(.+)", line)
            if heading:
                section = heading.group(1)
            elif OTHER_PLATFORMS.search(line) and not NOT_AVAILABLE.search(line + " " + section):
                errors.append(f"{p}:{n}: names another platform without 'Planned' or 'not supported': "
                              f"'{line.strip()[:80]}'")

    for e in errors:
        print("ERROR", e)
    print(f"checked {len(all_pages)} pages, {len(nav)} navigation entries: {'FAILED' if errors else 'OK'}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
