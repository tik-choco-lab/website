# tik-choco-lab website

Source of <https://tik-choco-lab.github.io/website/>, the entry page for developers who want to try MistLib.
The page links to the MistLib repositories instead of copying their tutorials, so update links here when those READMEs move.

The home page exists in English (`docs/index.md`), Japanese (`docs/ja/index.md`) and Chinese (`docs/zh/index.md`).
Change all three together. CJK headings that are linked need an explicit id such as `{ #choose-a-package }`.
The "What has been tested" section quotes published evaluation reports. Keep each result next to what it does not cover,
and update it when a report changes or a fix reaches a release.

## Build

```sh
pip install mkdocs-material
mkdocs serve          # preview at http://127.0.0.1:8000/website/
mkdocs build --strict # check links between pages
```

## Deploy

GitHub Pages serves the `gh-pages` branch. Run `mkdocs gh-deploy` from `master` to publish.
