---
name: repo-docs
description: >
  Rules for the documents that people read in the repository: README.md, CONTRIBUTING.md, and
  docs/internal/. Use when you write or edit a root or module README.md, CONTRIBUTING.md, or a
  document in docs/internal/. Use when you document build commands, a release procedure, a
  contribution workflow, or how a module works. Use when you decide where repository
  documentation belongs.
---

# Repository docs

Follow the routing table and the citation rules of the `living-docs` skill. Write in the style of
the Google Developer Documentation Style Guide.

The file name of a topic in `docs/internal/` tells what the topic holds, in kebab-case. Agents
find a topic by its file name.

## Root `README.md`

The root `README.md` is the front door of the project. It gives a global overview of what the
system does. Its audience is people who meet the project for the first time. Keep each part
short:

1. What the system does, and why.
2. Quickstart: the shortest path to a first result, with its commands.
3. Modules: one line per module, linked to its `README.md`.
4. Link to the user docs.
5. Status, for example maturity or supported versions.
6. Comparison with alternatives.
7. License.
8. Open issues.

## Module `README.md`

A module `README.md` tells how the module works inside. Its audience is maintainers. Describe
the structure, the interfaces, and the extension points of the module. Describe how the parts
work together. Move a large or specialist topic to `<module>/docs/internal/<topic>.md` and link
to it.

## `CONTRIBUTING.md`

`CONTRIBUTING.md` gives the rules and procedures for contributing: prerequisites, contribution
workflow, release procedure, and project criteria. Its audience is human and agent contributors.

- A procedure is a list of numbered steps. Each step holds the commands that it runs.
- The most used and important commands are in `CLAUDE.md`. `CONTRIBUTING.md` links to these
  commands and does not repeat them. A command that belongs to one procedure stays in the step
  of that procedure.
- When a skill covers a topic, name the skill and do not restate its rules. For example: "Java
  code follows the `java` skill."
- `CONTRIBUTING.md` holds no behavior, terms, decisions, or usage. Use the routing table of the
  `living-docs` skill to find their homes.

## All READMEs

- Summarize behavior. Never copy requirement statements or ids.

## Common mistakes

| Mistake | Fix |
|---|---|
| Most used build, test, or format commands in `README.md` or `CONTRIBUTING.md` | Put these commands in `CLAUDE.md` `## Commands`. Keep the quickstart commands in the root `README.md`. |
| Release steps in `README.md` | Put the release steps in `CONTRIBUTING.md` as numbered steps. |
| Release step without its command | Write the command into the step. |
| README that copies requirements or cites an ADR | Summarize the behavior, and link to the user docs. Keep the requirement in `REQUIREMENTS.md`. |
| Long design topic in a module README | Move the topic to `docs/internal/<topic>.md` and link to it. |
