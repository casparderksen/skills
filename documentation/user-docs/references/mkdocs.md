# MkDocs

The configuration file is `docs/mkdocs.yml`. Keep an existing configuration file where it is. The page source is `docs/user/`.

```yaml
site_name: <Project>
docs_dir: user          # relative to docs/mkdocs.yml

validation:
  anchors: warn         # with --strict, a link to a missing heading fails the build

nav:
  - Getting started: getting-started/index.md
  - Concepts: concepts/index.md
  - How-to guides: how-to/index.md
  - Reference: reference/index.md
```

Build in strict mode. In strict mode, each warning fails the build:

```bash
mkdocs build --strict -f docs/mkdocs.yml
```

If `CLAUDE.md` exists, add this command to its `## Commands`.
