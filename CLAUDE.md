# Skills

Agent skills for engineering and architecture, in the Agent Skills format: one folder for each
skill, with `SKILL.md` and optional `references/`, `scripts/`, and `assets/`. Skills are
Markdown. The requirements check is Python 3.9 or later, with the standard library only.

## Rules

- Follow the `living-docs` skill.
- The frontmatter `name` of a skill equals the name of its folder.
- Keep the trigger conditions in skill descriptions and the hard rules in skills. The style
  advice of `skill-creator` does not replace them.
- Each sub-skill of `living-docs` works standalone: it needs no other skill. A trigger condition
  in its description can name `living-docs`.
- Put the tests of skill scripts in `tests/`, not in the skill folder. The skill folder is
  distributed to users.

## Commands

| Command | Purpose |
|---|---|
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Test the scripts of the skills |

## Docs

- Overview: [`README.md`](README.md)
- How to contribute: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Glossary: [`GLOSSARY.md`](docs/glossary/GLOSSARY.md)
- Decisions: [`docs/adr/`](docs/adr/)
