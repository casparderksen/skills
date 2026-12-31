---
name: contributing-docs
description: >
  Rules for CONTRIBUTING.md: prerequisites, contribution workflow, release procedure, and project
  criteria. Use when you write or edit CONTRIBUTING.md. Use when you document build commands, a
  release procedure, or a contribution workflow. Use when a project has no CONTRIBUTING.md, and
  the user asks to draft, extract, set up, or reverse-engineer it.
---

# Contributing docs

Write in the style of the Google Developer Documentation Style Guide. Never cite specs, plans,
or untracked files.

`CONTRIBUTING.md` gives the rules and procedures for contributing: prerequisites, contribution
workflow, release procedure, and project criteria. Its audience is people who contribute.

## Modes

- **`change`**: write or change `CONTRIBUTING.md`. Follow this file.
- **`setup`**: no `CONTRIBUTING.md` yet. Follow [`references/setup.md`](references/setup.md).

## Rules

- A procedure is a list of numbered steps. Each step holds the commands that it runs, also when
  `CLAUDE.md` has them. If you cannot confirm a command from the build files, CI files,
  `CLAUDE.md`, or the user, ask the user. Never invent a command.
- When a skill covers a topic, name the skill and do not restate its rules. For example: "Java
  code follows the `java` skill."
- `CONTRIBUTING.md` holds no behavior, terms, decisions, or usage. Put them in the
  requirements, the glossary, the ADRs, and the user docs.

## Common mistakes

| Mistake | Fix |
|---|---|
| Release step without its command | Write the command into the step. If you cannot confirm it, ask the user. |
| Rules of a skill restated in `CONTRIBUTING.md` | Name the skill. |
