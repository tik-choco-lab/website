# AGENTS.md

Maintainer rules for this repository are in [README.md](README.md). In short:

- Change `docs/index.md`, `docs/ja/index.md`, `docs/zh/index.md` and `docs/llms.txt` together.
- Link to the product repositories instead of copying their instructions.
- Before finishing, run `mkdocs build --strict` and `python3 scripts/check_docs.py --links`.
  A failure about a pinned version means a page and the published packages disagree; fix the page.
- Do not deploy. Publishing (`mkdocs gh-deploy` from `master`) is done by maintainers.
