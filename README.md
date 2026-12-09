# tik-choco-lab website

Source of <https://tik-choco-lab.github.io/website/>, the entry page for developers who want to try MistLib.
The page links to the MistLib repositories instead of copying their tutorials, so update links here when those READMEs move.

## Build

```sh
pip install mkdocs-material
mkdocs serve          # preview at http://127.0.0.1:8000/website/
mkdocs build --strict # check links between pages
```

## Deploy

GitHub Pages serves the `gh-pages` branch. Run `mkdocs gh-deploy` from `master` to publish.
