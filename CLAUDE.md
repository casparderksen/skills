# Skills

Agent skills for engineering and architecture, in the Agent Skills format: one folder for each
skill, with `SKILL.md` and optional `references/` and `scripts/`. Skills are Markdown. The
requirements check is Python 3.9 or later, with the standard library only.

## Rules

- Follow the `living-docs` skill.
- The frontmatter `name` of a skill equals the name of its folder.
- Keep the trigger conditions in skill descriptions and the hard rules in skills. The style
  advice of `skill-creator` does not replace them.

## Commands

| Command | Purpose |
|---|---|
| `python3 -m unittest discover -s requirements-engineering/requirements/scripts -p 'test_*.py'` | Test the requirements check |

## Docs

- Overview: [`README.md`](README.md)
- How to contribute: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Glossary: [`GLOSSARY.md`](GLOSSARY.md)
- Decisions: [`docs/adr/`](docs/adr/)
