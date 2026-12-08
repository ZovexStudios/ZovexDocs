#!/usr/bin/env python3
"""Checks the published GitBook site against this repository; can also transfer it through the API.

Since 2026-12-08 the site's space is built by GitBook's site-level Git Sync (gitbook-docs.yaml):
every push to main is imported. Until then every Git Sync operation failed, and pages were
transferred through change requests with the commands below (an API transfer, not Git Sync). After
each push, run `verify` against the published site.

The page tree follows SUMMARY.md, as Git Sync builds it:
  - README.md is the root page (slug "readme");
  - every "## Group" is a page group at its id: the `<a href="#id" id="id"></a>` anchor of the heading,
    otherwise the heading's title in lower case with spaces as hyphens; it must equal the folder of its
    pages (tools/check_docs.py checks). With Git Sync it has no page of its own: its URL redirects to
    the group's first page. Through the API, which cannot create page groups, it is a page that lists
    the group's pages;
  - every other entry is a page at <parent>/<stem> (a README.md entry is named after its folder),
    nested like SUMMARY.md;
  - a page's title is its SUMMARY.md title, which must equal the file's first heading.

API workflow, for a space without Git Sync (the GitBook calls go through the GitBook MCP server or API):
  1. Create a change request in the space; save the space's page list (list_pages) as pages.json.
  2. python3 tools/gitbook_publish.py inserts . pages.json  -> {"changes": [...]} with the missing pages
     whose parent exists; apply it, refresh pages.json, repeat until it prints no changes.
  3. python3 tools/gitbook_publish.py updates . pages.json OUTDIR  -> batch files of update_page changes
     with every page's Markdown; apply each file (links resolve once all pages exist).
  4. python3 tools/gitbook_publish.py deletes . pages.json  -> pages no longer in SUMMARY.md (review!).
  5. Merge the change request, then verify the rendered site:
     python3 tools/gitbook_publish.py verify . https://<published site URL>
     (for an unpublished site: PREVIEW_TOKEN=<token> ... verify . https://sites.gitbook.com/preview/<site>)
     It checks that every page loads with a heading, that internal links point at known pages, that
     each page's Markdown export has the same words as its source file, and that each group's URL
     leads to the group's first page (Git Sync) or to its list page (API).

    python3 tools/gitbook_publish.py structure .        # print the page tree this tool derives
"""

import difflib
import html
import http.cookiejar
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request


def summary_tree(docs):
    """Root title/path and the groups of SUMMARY.md with nested items."""
    root, groups, stack = None, [], []
    for line in (docs / "SUMMARY.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r'^## (.+?)(?:\s*<a href="#([\w-]+)" id="\2"></a>)?\s*$', line)
        if m:
            groups.append({"group": m.group(1).strip(), "id": m.group(2), "items": []})
            stack = []
            continue
        m = re.match(r"^(\s*)\* \[(.+?)\]\((.+?)\)\s*$", line)
        if not m:
            continue
        item = {"title": m.group(2), "path": m.group(3), "children": []}
        if not groups:
            root = item
            continue
        depth = len(m.group(1)) // 2
        if depth == 0:
            groups[-1]["items"].append(item)
            stack = [item]
        else:
            stack[depth - 1]["children"].append(item)
            stack = stack[:depth] + [item]
    return root, groups


def entries(docs):
    """[(source path or None, gitbook path, parent gitbook path or None, title, body)] in SUMMARY order."""
    root, groups = summary_tree(docs)
    out = [(root["path"], "readme", None, root["title"], (docs / root["path"]).read_text(encoding="utf-8"))]

    def stem(path):
        parts = path.split("/")
        return parts[-2] if parts[-1] == "README.md" and len(parts) > 1 else parts[-1][:-3]

    def walk(items, parent):
        for it in items:
            gb = f"{parent}/{stem(it['path'])}"
            out.append((it["path"], gb, parent, it["title"], (docs / it["path"]).read_text(encoding="utf-8")))
            walk(it["children"], gb)

    for g in groups:
        d = g["items"][0]["path"].split("/")[0]
        lines = [f"# {g['group']}", ""] + [f"* [{it['title']}]({it['path'][len(d) + 1:]})" for it in g["items"]]
        out.append((None, d, None, g["group"], "\n".join(lines) + "\n"))
        walk(g["items"], d)
    return out


def page_ids(pages_json):
    """{gitbook path: page id} from a list_pages response (nested "pages")."""
    data = json.load(open(pages_json, encoding="utf-8"))
    found = {}

    def visit(nodes):
        for n in nodes:
            if n.get("path") is not None and n.get("id"):
                found[n["path"]] = n["id"]
            visit(n.get("pages") or [])

    visit(data.get("pages", data if isinstance(data, list) else []))
    return found


def cmd_inserts(docs, pages_json):
    ids, changes = page_ids(pages_json), []
    tree = entries(docs)
    for src, gb, parent, title, _ in tree:
        if gb in ids or (parent is not None and parent not in ids):
            continue
        siblings = [e[1] for e in tree if e[2] == parent]
        change = {"operation": "insert_page", "title": title, "slug": gb.rsplit("/", 1)[-1], "document": {},
                  "at": siblings.index(gb)}
        if parent is not None:
            change["into"] = ids[parent]
        changes.append(change)
    print(json.dumps({"changes": changes}, ensure_ascii=False))


def cmd_updates(docs, pages_json, outdir, maxbytes=18000):
    ids = page_ids(pages_json)
    missing = [gb for _, gb, _, _, _ in entries(docs) if gb not in ids]
    if missing:
        sys.exit(f"pages missing in GitBook (run inserts first): {missing}")
    batches, cur, size = [], [], 0
    for _, gb, _, _, body in entries(docs):
        n = len(body.encode("utf-8"))
        if cur and (size + n > maxbytes or len(cur) == 50):
            batches.append(cur)
            cur, size = [], 0
        cur.append({"operation": "update_page", "page": ids[gb], "document": {"markdown": body}})
        size += n
    batches.append(cur)
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    for i, b in enumerate(batches):
        f = out / f"updates_{i}.json"
        f.write_text(json.dumps({"changes": b}, ensure_ascii=False), encoding="utf-8")
        print(f.name, len(b), "pages", f.stat().st_size, "bytes")


def cmd_deletes(docs, pages_json):
    ids, wanted = page_ids(pages_json), {e[1] for e in entries(docs)}
    stale = sorted(p for p in ids if p not in wanted)
    top = [p for p in stale if not any(p.startswith(q + "/") for q in stale)]  # deleting a page deletes its children
    print(json.dumps({"changes": [{"operation": "delete_page", "page": ids[p]} for p in top]}))
    for p in top:
        print("stale:", p, file=sys.stderr)


def words(md):
    # GitBook's Markdown export adds an index note, pads table separators, writes `*` bullets and
    # <autolinks>; none of that is content, so it is normalized away before comparing words.
    md = re.sub(r"(?m)^> For the complete documentation index.*$", " ", md)
    md = re.sub(r"\]\([^)]*\)", "]", md)  # link targets are rewritten by GitBook
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)  # generated-table markers are dropped
    md = re.sub(r"<((?:https?://|mailto:)?[^\s<>]+@[^\s<>]+|https?://[^\s<>]+)>", r"\1", md)
    md = html.unescape(md).replace("\\|", "|").replace("\\", "")
    return [w for w in re.findall(r"[\w.@%+<>=-]+", md) if w.strip("-")]


def cmd_verify(docs, base):
    base = base.rstrip("/")
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    opener.addheaders = [("User-Agent", "Mozilla/5.0 (zovex-docs-verify)")]
    if os.environ.get("PREVIEW_TOKEN"):
        opener.open(f"{base}/?token={os.environ['PREVIEW_TOKEN']}", timeout=60).read()

    def get(url):
        for attempt in range(4):  # transient network errors (TLS resets) are retried; HTTP errors are not
            try:
                with opener.open(url, timeout=60) as r:
                    return r.status, r.read().decode("utf-8", "replace"), r.geturl().rstrip("/")
            except urllib.error.HTTPError as e:
                return e.code, "", url
            except (urllib.error.URLError, OSError) as e:
                if attempt == 3:
                    print(f"network error on {url}: {e}", file=sys.stderr)
                    return 0, "", url
                time.sleep(2 * (attempt + 1))

    tree = entries(docs)
    known = {"" if gb == "readme" else gb for _, gb, _, _, _ in tree}
    failures, targets, differing, compared, groups = [], set(), [], 0, 0
    for src, gb, _, _, body in tree:
        url_path = "" if gb == "readme" else gb
        status, page, final = get(f"{base}/{url_path}".rstrip("/"))
        if src is None and final != f"{base}/{gb}":
            # Git Sync: a page group has no page of its own, its URL redirects to the group's first page.
            groups += 1
            first = next(e[1] for e in tree if e[2] == gb)
            if status != 200 or final != f"{base}/{first}":
                failures.append((gb, status, final))
            continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
        if status != 200 or not m:
            failures.append((gb, status))
        for link in re.findall(r'href="' + re.escape(base) + r'/?([^"?#]*)', page):
            if not link.startswith("~gitbook") and not link.endswith((".md", ".txt", ".xml")):
                targets.add(link.rstrip("/"))
        md_status, md, _ = get(f"{base}/{gb}.md")
        if md_status != 200:
            failures.append((gb + ".md", md_status))
            continue
        compared += 1
        a, b = words(body), words(md)
        if a != b:
            differing.append((gb, a, b))
    unknown = sorted(targets - known)
    print(f"pages: {len(tree)} ({groups} groups redirect to their first page)  load failures: {len(failures)}  "
          f"internal link targets: {len(targets)}  unknown: {unknown}  compared: {compared}  "
          f"differing from source: {len(differing)}")
    for f in failures:
        print("FAIL", f)
    for gb, a, b in differing:
        print("DIFF", gb)
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != "equal":
                print(f"   {tag}: source={' '.join(a[i1:i2])[:120]!r} site={' '.join(b[j1:j2])[:120]!r}")
    return 1 if failures or unknown or differing else 0


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    mode, docs = argv[1], pathlib.Path(argv[2])
    if mode == "structure":
        for src, gb, parent, title, _ in entries(docs):
            print(f"{gb:45} <- {src or '(generated section page)'}  [{title}]")
    elif mode == "inserts":
        cmd_inserts(docs, argv[3])
    elif mode == "updates":
        cmd_updates(docs, argv[3], argv[4], *(int(x) for x in argv[5:6]))
    elif mode == "deletes":
        cmd_deletes(docs, argv[3])
    elif mode == "verify":
        sys.exit(cmd_verify(docs, argv[3]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
