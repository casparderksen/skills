---
name: contributing-docs
description: >
  Rules for CONTRIBUTING.md: prerequisites, contribution workflow, release procedure, and project
  criteria. Use when you write or edit CONTRIBUTING.md. Use when you document build commands, a
  release procedure, or a contribution workflow.
---

# Contributing docs

Write in the style of the Google Developer Documentation Style Guide. Never cite specs, plans,
or untracked files.

`CONTRIBUTING.md` gives the rules and procedures for contributing: prerequisites, contribution
workflow, release procedure, and project criteria. Its audience is human and agent contributors.

- A procedure is a list of numbered steps. Each step holds the commands that it runs.
- The most used and important commands are in `CLAUDE.md`. `CONTRIBUTING.md` links to these
  commands and does not repeat them. A command that belongs to one procedure stays in the step
  of that procedure.
- When a skill covers a topic, name the skill and do not restate its rules. For example: "Java
  code follows the `java` skill."
- `CONTRIBUTING.md` holds no behavior, terms, decisions, or usage. Put them in the
  requirements, the glossary, the ADRs, and the user docs.

## Common mistakes

| Mistake | Fix |
|---|---|
| Most used build, test, or format commands in `CONTRIBUTING.md` | Put these commands in `CLAUDE.md` `## Commands`. Link to them. |
| Release step without its command | Write the command into the step. |
| Rules of a skill restated in `CONTRIBUTING.md` | Name the skill. |
