# AGENTS.md

Maintainer rules for this repository are in [README.md](README.md). In short:

- Change `docs/index.html`, `docs/ja/index.html`, `docs/zh/index.html` and `docs/llms.txt` together.
- Link to the product repositories instead of copying their instructions.
- Before finishing, run `python3 scripts/check_docs.py --links`.
  A failure about a pinned version means a page and the published packages disagree; fix the page.
- Do not deploy. Merging to `master` publishes the site, and that is done by maintainers.
