# Contributing

This guide explains how to add or change a skill in this repository.

## Prerequisites

- [Claude Code](https://claude.com/claude-code) with the `skill-creator` plugin, to write skills
  and run their evals.
- Python 3.9 or later, to run the tests of the requirements check.

## Repository layout

Each skill is a folder inside a category folder, for example `development/java/`. The folder
holds:

- `SKILL.md`: the frontmatter and the instructions of the skill.
- `references/` (optional): files that the agent reads only when a task needs them.
- `scripts/` (optional): code that the skill runs.
- `assets/` (optional): files that the skill uses in its output, for example templates.

The skill folder is distributed to users. The tests of the scripts are in the top-level `tests/`
folder, and are not distributed.

## Add or change a skill

1. Write or change the skill with the `skill-creator` skill. Follow the `living-docs` skill for
   the writing rules and the citation rules.
2. Run the evals with and without the skill. Compare the outputs to check that the skill
   improves the result.
3. If you change the requirements check, run its tests:
   `python3 -m unittest discover -s tests -p 'test_*.py'`.
4. Update the documents that the change affects, as the `living-docs` skill describes. For
   example, record a decision in `docs/adr/` with the `adr-for-agents` skill, or define a new
   term in [`GLOSSARY.md`](docs/glossary/GLOSSARY.md).
5. List each new skill in the Overview of [`README.md`](README.md). If the skill is based on
   other work, credit the source. Add the skill to the Usage section of `README.md`: when it
   triggers automatically, and its modes, if it has any.
