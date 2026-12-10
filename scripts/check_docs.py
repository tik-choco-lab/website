#!/usr/bin/env python3
"""Check that the site's version pins and links match what is published.

The site copies a few version numbers from other repositories so that readers
and coding agents can install without guessing. This script fails when those
copies drift:

1. Every `@tik-choco/<package>@<version>` in docs/ exists on npm.
2. The engine and Web wrapper pins equal the pair that the hosted tutorial and
   demos use (`wrappers/web/package.json` on mistlib-examples `main`), and every
   `just fetch <version>` names that engine.
3. The mistlib-unity version on its `main` branch appears on every page that
   describes the Unity package.
4. The English, Japanese and Chinese home pages and llms.txt mention the same
   set of pinned versions.
5. With --links, every external https link in docs/ answers with HTTP < 400
   (anchors and hosts that block automated requests are not checked).

Standard library only. Run from the repository root: python3 scripts/check_docs.py [--links]
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGES = [DOCS / "index.md", DOCS / "ja" / "index.md", DOCS / "zh" / "index.md", DOCS / "llms.txt"]
RAW = "https://raw.githubusercontent.com/tik-choco-lab"
UA = {"User-Agent": "tik-choco-lab-website-check"}

PIN = re.compile(r"@tik-choco/([a-z0-9-]+)@(\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")
FETCH = re.compile(r"just fetch (\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")
LINK = re.compile(r"\]\((https://[^)\s]+)\)")
# Hosts that refuse automated requests. npm packages are checked through the registry instead.
SKIP_HOSTS = ("https://www.npmjs.com/", "https://assetstore.unity.com/")

errors = []


def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    with urllib.request.urlopen(req, timeout=30) as res:
        return res.status, res.read() if method == "GET" else b""


def fetch_json(url):
    return json.loads(fetch(url)[1])


def pins(text):
    return set(PIN.findall(text)) | {("just fetch", v) for v in FETCH.findall(text)}


def main(check_links):
    texts = {p: p.read_text(encoding="utf-8") for p in PAGES}
    all_docs = {p: p.read_text(encoding="utf-8") for p in DOCS.rglob("*") if p.suffix in (".md", ".txt")}

    web = fetch_json(f"{RAW}/mistlib-examples/main/wrappers/web/package.json")
    engine = web["peerDependencies"]["@tik-choco/mistlib"]
    expected = {"mistlib": engine, "mistlib-web": web["version"], "just fetch": engine}
    unity = fetch_json(f"{RAW}/mistlib-unity/main/Packages/com.tik-choco.mistlib/package.json")["version"]
    print(f"hosted demos: engine {engine}, mistlib-web {web['version']}; mistlib-unity {unity}")

    seen = set()
    for path, text in all_docs.items():
        rel = path.relative_to(ROOT)
        for name, version in pins(text):
            if name in expected and version != expected[name]:
                errors.append(f"{rel}: {name} {version}, but the hosted demos use {expected[name]}")
            if name != "just fetch" and (name, version) not in seen:
                seen.add((name, version))
                try:
                    fetch(f"https://registry.npmjs.org/@tik-choco%2F{name}/{version}", "HEAD")
                except urllib.error.HTTPError as e:
                    errors.append(f"{rel}: @tik-choco/{name}@{version} is not on npm ({e.code})")

    sets = {p: pins(t) for p, t in texts.items()}
    base = sets[PAGES[0]]
    for path, found in sets.items():
        if found != base:
            errors.append(f"{path.relative_to(ROOT)}: pinned versions {sorted(found)} differ from docs/index.md {sorted(base)}")
        if "mistlib-unity" in texts[path] and f"`{unity}`" not in texts[path]:
            errors.append(f"{path.relative_to(ROOT)}: mentions mistlib-unity but not its current version `{unity}`")

    if check_links:
        urls = sorted({u.split("#")[0] for t in all_docs.values() for u in LINK.findall(t)
                       if not u.startswith(SKIP_HOSTS)})
        for url in urls:
            try:
                fetch(url, "HEAD")
            except urllib.error.HTTPError as e:
                if e.code == 405:
                    continue
                errors.append(f"link {url}: HTTP {e.code}")
            except Exception as e:  # network errors are reported, not ignored
                errors.append(f"link {url}: {e}")
        print(f"checked {len(urls)} links")

    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main("--links" in sys.argv[1:]))
