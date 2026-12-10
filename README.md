# tik-choco-lab website

Source of <https://tik-choco-lab.github.io/website/>, the entry page for developers who want to try MistLib.
The page links to the MistLib repositories instead of copying their tutorials, so update links here when those READMEs move.

The site is hand-written HTML and one stylesheet (`docs/assets/style.css`) under `docs/`, published as it is.
There is no build step, so the header and footer are repeated in every page.

The home page exists in English (`docs/index.html`), Japanese (`docs/ja/index.html`) and Chinese (`docs/zh/index.html`).
Change all three together. A heading that is linked needs the same `id`, such as `id="choose-a-package"`, on all three pages.
`docs/llms.txt` is the organization-wide index for coding agents (<https://tik-choco-lab.github.io/website/llms.txt>,
[llms.txt format](https://llmstxt.org/)). It lists each product's role, dependencies and install line and links to
the products' own `llms.txt`, Agent Skills and API docs instead of copying them. Update it together with the
"Products and how they fit" tables on the three home pages.

Version pins on these pages are copies. The source of truth is `wrappers/web/package.json` on mistlib-examples `main`
(the pair the hosted tutorial and demos load) and `mistlib-unity`'s package version. When either changes, update all
three pages and `llms.txt`; `scripts/check_docs.py` fails until they match.

The "What has been tested" section quotes published evaluation reports. Keep each result next to what it does not cover,
and update it when a report changes or a fix reaches a release.

## Preview and check

```sh
python3 -m http.server 8000 --directory docs  # preview at http://localhost:8000/
python3 scripts/check_docs.py          # check internal links (offline) and version pins (reads GitHub and npm)
python3 scripts/check_docs.py --links  # also check external links
```

The `check` workflow runs the last command on every push to `develop` or `main`, on every pull request and every
Monday, so a release in another repository that makes a pin stale shows up as a failed run. Links to `mistlib` files
that exist only on its `develop` branch fail until mistlib publishes them to `main`; publish this site after that.

## Before publishing

Check these before merging `develop` to `main`:

- `python3 scripts/check_docs.py --links` passes with no 404s. As of 2026-12-10, `COMPATIBILITY.md`, `CONNECTIVITY.md`, `llms.txt` and `skills/README.md` exist only on mistlib's `develop` branch and must reach `main` first.
- Linked README anchors exist on the linked branch; `check_docs.py` does not check external anchors. As of 2026-12-10, `mistlib-unity` `#which-mistlib-package` exists only on its `develop` branch.
- Pinned versions match published packages (`check_docs.py` checks this) and the hosted tutorial loads the same pair.
- Every result in "What has been tested" names its source report and what it does not cover; fixes on `develop` branches are labelled unreleased and updated or removed once released.
- The first-time path (tutorial on two tabs, then two devices) works using `main` branches and published packages only, without `develop` checkouts.

## Deploy

GitHub Pages serves `docs/` on `main` (setting: Deploy from a branch, `main`, `/docs`), so merging to `main`
publishes the site.

The Pages source is currently the old `gh-pages` branch. When first publishing this version, maintainers must switch
the setting once; after that `gh-pages` is unused.
