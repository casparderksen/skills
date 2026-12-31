---
name: readme-docs
description: >
  Rules for the README.md files and the docs/internal/ topics that people read in the
  repository. Use when you write or edit a root or module README.md, or a document in
  docs/internal/. Use when you document how a module works. Use when you decide where
  repository documentation belongs. Use when a project or module has no README.md, and
  the user asks to draft, extract, set up, or reverse-engineer it.
---

# README docs

Write in the style of the Google Developer Documentation Style Guide. Never cite specs, plans,
untracked files, or ADRs.

The file name of a topic in `docs/internal/` tells what the topic holds, in kebab-case. Agents
find a topic by its file name.

## Modes

- **`change`**: write or change a `README.md` or a topic. Follow this file.
- **`setup`**: READMEs or `docs/internal/` topics are missing. Follow
  [`references/setup.md`](references/setup.md).

## Root `README.md`

The root `README.md` is the front door of the project. It gives a global overview of what the
system does. Its audience is people who meet the project for the first time. Keep each part
short:

1. What the system does, and why. If `VISION.md` exists, summarize it in one or two sentences,
   and link to it.
2. Quickstart: the shortest path to a first result, with its commands.
3. Modules: one line per module, linked to its `README.md`. Links to the topics in
   `docs/internal/`.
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

## All READMEs

- Summarize behavior. Never copy requirement statements or ids. A link to a `REQUIREMENTS.md` is
  allowed.
- If the user docs have a page on the quickstart or the comparison, keep the README part to a
  few lines, and link to the page.

## Common mistakes

| Mistake | Fix |
|---|---|
| Release steps in `README.md` | Put the release steps in `CONTRIBUTING.md`. |
| README that copies requirements or cites an ADR | Summarize the behavior, and link to the user docs. Keep the requirement in `REQUIREMENTS.md`. |
| Long design topic in a module README | Move the topic to `docs/internal/<topic>.md` and link to it. |
