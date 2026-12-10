# tik-choco-lab website

Source of <https://tik-choco-lab.github.io/website/>, the entry page for developers who want to try MistLib.
The page links to the MistLib repositories instead of copying their tutorials, so update links here when those READMEs move.

The home page exists in English (`docs/index.md`), Japanese (`docs/ja/index.md`) and Chinese (`docs/zh/index.md`).
Change all three together. CJK headings that are linked need an explicit id such as `{ #choose-a-package }`.
`docs/llms.txt` is the organization-wide index for coding agents (<https://tik-choco-lab.github.io/website/llms.txt>,
[llms.txt format](https://llmstxt.org/)). It lists each product's role, dependencies and install line and links to
the products' own `llms.txt`, Agent Skills and API docs instead of copying them. Update it together with the
"Products and how they fit" tables on the three home pages.

Version pins on these pages are copies. The source of truth is `wrappers/web/package.json` on mistlib-examples `main`
(the pair the hosted tutorial and demos load) and `mistlib-unity`'s package version. When either changes, update all
three pages and `llms.txt`; `scripts/check_docs.py` fails until they match.

The "What has been tested" section quotes published evaluation reports. Keep each result next to what it does not cover,
and update it when a report changes or a fix reaches a release.

## Build

```sh
pip install mkdocs-material
mkdocs serve          # preview at http://127.0.0.1:8000/website/
mkdocs build --strict # check links between pages
python3 scripts/check_docs.py --links  # check version pins against npm and other repos, and external links
```

The `check` workflow runs both on every push and pull request and every Monday, so a release in another
repository that makes a pin stale shows up as a failed run. Links to `mistlib` files that exist only on its
`develop` branch fail until mistlib publishes them to `main`; publish this site after that.

## Deploy

GitHub Pages serves the `gh-pages` branch. Run `mkdocs gh-deploy` from `master` to publish.
