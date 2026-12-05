#!/usr/bin/env python3
"""Static checks for the documentation (runs in CI; standard library only, no secrets).

    python tools/check_docs.py

Checks:
  - navigation: every SUMMARY.md link exists, appears once, and every page is listed;
  - links: relative links and #anchors point at existing files and headings;
  - versions: VERSION matches README.md, has a release page, and no page claims
    "Available since" a version newer than VERSION; reference pages carry that line;
  - sensitive content: local paths, keys, tokens, private e-mail addresses, internal
    source paths, prices.
"""

import pathlib
import re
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

    for e in errors:
        print("ERROR", e)
    print(f"checked {len(all_pages)} pages, {len(nav)} navigation entries: {'FAILED' if errors else 'OK'}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
