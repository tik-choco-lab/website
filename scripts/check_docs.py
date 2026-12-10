#!/usr/bin/env python3
"""Check the site's internal links, version pins and external links.

The site is hand-written HTML with no build step, and it copies a few version
numbers from other repositories so that readers and coding agents can install
without guessing. This script fails when the pages are broken or those copies
drift:

1. Every relative href/src in docs/**/*.html points to an existing file (a path
   ending in `/` means its index.html), every `#fragment` matches an `id` on the
   target page, and no page repeats an id. Links written as absolute URLs of this
   site are checked the same way. This check needs no network.
2. Every `@tik-choco/<package>@<version>` in docs/ exists on npm.
3. The engine and Web wrapper pins equal the pair that the hosted tutorial and
   demos use (`wrappers/web/package.json` on mistlib-examples `main`), and every
   `just fetch <version>` names that engine.
4. The mistlib-unity version on its `main` branch appears on every page that
   describes the Unity package.
5. The English, Japanese and Chinese home pages and llms.txt mention the same
   set of pinned versions.
6. With --links, every external https link in docs/ answers with HTTP < 400
   (anchors and hosts that block automated requests are not checked).

Checks 2-4 read the published versions from GitHub and npm.

Standard library only. Run from the repository root: python3 scripts/check_docs.py [--links]
"""
import html
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGES = [DOCS / "index.html", DOCS / "ja" / "index.html", DOCS / "zh" / "index.html", DOCS / "llms.txt"]
SITE = "https://tik-choco-lab.github.io/website/"
RAW = "https://raw.githubusercontent.com/tik-choco-lab"
UA = {"User-Agent": "tik-choco-lab-website-check"}

PIN = re.compile(r"@tik-choco/([a-z0-9-]+)@(\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")
FETCH = re.compile(r"just fetch (\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")
HTML_LINK = re.compile(r'href="(https://[^"]+)"')
TEXT_LINK = re.compile(r"\]\((https://[^)\s]+)\)")
# Hosts that refuse automated requests. npm packages are checked through the registry instead.
SKIP_HOSTS = ("https://www.npmjs.com/", "https://assetstore.unity.com/")

errors = []


class Page(HTMLParser):
    """Collects the ids and the href/src values of one page."""

    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.duplicates = []
        self.refs = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id":
                if value in self.ids:
                    self.duplicates.append(value)
                self.ids.add(value)
            elif name in ("href", "src"):
                self.refs.append(value or "")


def check_internal():
    pages = {p.resolve(): Page(p.read_text(encoding="utf-8")) for p in DOCS.rglob("*.html")}
    for path, page in sorted(pages.items()):
        rel = path.relative_to(ROOT)
        for dup in page.duplicates:
            errors.append(f"{rel}: duplicate id \"{dup}\"")
        for ref in page.refs:
            base, local = path.parent, ref
            if ref.startswith(SITE):
                base, local = DOCS, ref[len(SITE):] or "./"
            url = urlsplit(local)
            if url.scheme or url.netloc:
                continue
            if url.path.startswith("/"):
                errors.append(f"{rel}: {ref} is root-relative; the site is served under /website/")
                continue
            target = path
            if url.path:
                target = (base / unquote(url.path)).resolve()
                if url.path.endswith("/") or url.path in (".", ".."):
                    target = target / "index.html"
            if not target.is_relative_to(DOCS) or not target.is_file():
                errors.append(f"{rel}: {ref} points to a missing file")
            elif url.fragment and (target not in pages or unquote(url.fragment) not in pages[target].ids):
                errors.append(f"{rel}: {ref} has no matching id")
    print(f"checked internal links on {len(pages)} pages")


def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    with urllib.request.urlopen(req, timeout=30) as res:
        return res.status, res.read() if method == "GET" else b""


def fetch_json(url):
    return json.loads(fetch(url)[1])


def pins(text):
    return set(PIN.findall(text)) | {("just fetch", v) for v in FETCH.findall(text)}


def external_links(path, text):
    if path.suffix == ".html":
        # URLs of this site are checked against the local files instead.
        return [u for u in map(html.unescape, HTML_LINK.findall(text)) if not u.startswith(SITE)]
    return TEXT_LINK.findall(text)


def main(check_links):
    check_internal()
    for e in errors:  # shown now so that a network failure below cannot hide them
        print("ERROR", e)
    internal = len(errors)

    texts = {p: p.read_text(encoding="utf-8") for p in PAGES}
    all_docs = {p: p.read_text(encoding="utf-8") for p in DOCS.rglob("*") if p.suffix in (".html", ".txt")}

    web = fetch_json(f"{RAW}/mistlib-examples/main/wrappers/web/package.json")
    engine = web["peerDependencies"]["@tik-choco/mistlib"]
    expected = {"mistlib": engine, "mistlib-web": web["version"], "just fetch": engine}
    unity = fetch_json(f"{RAW}/mistlib-unity/main/Packages/com.tik-choco.mistlib/package.json")["version"]
    print(f"hosted demos: engine {engine}, mistlib-web {web['version']}; mistlib-unity {unity}")
    unity_token = re.compile(rf"(?<![\d.]){re.escape(unity)}(?!\.?\d|-)")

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
            errors.append(f"{path.relative_to(ROOT)}: pinned versions {sorted(found)} differ from docs/index.html {sorted(base)}")
        if "mistlib-unity" in texts[path] and not unity_token.search(texts[path]):
            errors.append(f"{path.relative_to(ROOT)}: mentions mistlib-unity but not its current version {unity}")

    if check_links:
        urls = sorted({u.split("#")[0] for p, t in all_docs.items() for u in external_links(p, t)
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

    for e in errors[internal:]:
        print("ERROR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main("--links" in sys.argv[1:]))
