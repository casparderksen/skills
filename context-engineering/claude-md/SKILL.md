---
name: claude-md
description: >
  Writes a first CLAUDE.md, or refactors an existing one into a lean file of rules, commands, and
  links. Use when you write a first CLAUDE.md for a repository. Use when you refactor, shorten, or
  audit an existing CLAUDE.md. Use when a CLAUDE.md is long, or holds design decisions,
  reference docs, or code references. Use when you add a standing rule or a command for agents.
  Use when the user says "my CLAUDE.md is too long" or "move stuff out of CLAUDE.md".
---

# CLAUDE.md

`CLAUDE.md` loads into every session. Every line costs tokens. `CLAUDE.md` is the entry point for
progressive disclosure: agents start here and follow its links only when a task needs more.

`CLAUDE.md` holds only what an agent needs each time: the what and why, the standing rules, the
most used and important commands, and links. The `living-docs` skill gives the rules to place
all other facts: requirements, terms, decisions, READMEs, internal docs, user docs, and how to
contribute. Put each fact in its home from its routing table.

## Modes

- **`new`**: no `CLAUDE.md` exists. Write the first one from the repository and an interview.
- **`refactor`**: a `CLAUDE.md` exists. Route its content to the correct homes and rewrite it.

## Targets

- Write 50 lines at most.
- Write one line for each standing rule. A standing rule is a non-obvious constraint or warning.
- Do not include facts that have another home in the routing table. Examples: decisions,
  behavior, domain terms, how a module works, and large topics.
- Do not include code references: class, method, field, or other code names.
- Remove all content that an agent can get from directory listings or source code, without
  project history or context.

## Template

```markdown
# <Project>

<One paragraph: what and why: tech stack, and why the architecture exists.>

## Rules

- Follow the `living-docs` skill.
- <one line per rule>

## Commands

| Command | Purpose |
|---|---|

## Docs

- Contributing: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Overview: [`README.md`](README.md)
- Terms: [`GLOSSARY-MAP.md`](GLOSSARY-MAP.md) or [`GLOSSARY.md`](GLOSSARY.md)
- Requirements: [`REQUIREMENTS-MAP.md`](REQUIREMENTS-MAP.md) or [`REQUIREMENTS.md`](REQUIREMENTS.md)
- Decisions: [`docs/adr/`](docs/adr/)
- Large or specialist topics: [`docs/internal/`](docs/internal/)
```

- Link only to files that exist.
- The first rule is always "Follow the `living-docs` skill."
- `## Commands`: put only the most used and important commands here: build, test, analysis
  gate, format, and docs build. Keep the other commands for contributing in `CONTRIBUTING.md`.
- Use Markdown links. Never use `@` imports. An `@` import loads the file into every session.
- Omit a section that has no content. Never invent content.

## Mode `new`

1. Read the repository: build files, `README.md`, `CONTRIBUTING.md`, CI files, existing docs.
2. Draft the file from the template with what the repository shows.
3. Interview the user, one question at a time, about what the repository does not show: the
   what and why, standing rules, and commands that you could not confirm.
4. Write the file.

## Mode `refactor`

### Step 1: Classify

Read `CLAUDE.md` and the files it links to. Classify each piece by the routing table of the
`living-docs` skill:

| Piece | Destination |
|---|---|
| What and why: tech stack, and why the architecture exists | `CLAUDE.md` intro, one paragraph |
| Standing rule for agents: non-obvious constraint or warning | `CLAUDE.md` `## Rules`, one line, without code references |
| Most used or important command | `CLAUDE.md` `## Commands` |
| Any other fact, for example behavior, terms, decisions, or how to contribute | Its home in the routing table, with the skill of that home |
| Class and method lists, content derivable from directory listings or source code | Delete |
| Session notes | Delete |

If a rule has a code reference, write the rule without the reference. If the rule states
behavior, move the rule to the requirements.

### Step 2: Confirm

Show the user:

1. The classification table.
2. What you delete.
3. What moves, and where.
4. The new `CLAUDE.md` draft.

Write nothing before the user confirms.

### Step 3: Write

Write each piece with the skill that owns its home. Then rewrite `CLAUDE.md` from the template.

## Multi-module projects

- Root `CLAUDE.md`: repository-wide rules and commands, and links to the modules.
- Module `CLAUDE.md`: commands and rules of that module only, and a link to
  `<module>/docs/internal/`.
- Module topics go to `<module>/README.md` or `<module>/docs/internal/`. Topics that span
  modules go to `docs/internal/`.

## Common mistakes

| Mistake | Fix |
|---|---|
| Code references in a rule | Write the rule without code references. |
| Behavior rule in `## Rules` | Move the rule to `REQUIREMENTS.md`. |
| How to contribute in `CLAUDE.md` | Move the content to `CONTRIBUTING.md`. Link to it. |
| Design rationale in `CLAUDE.md` | Write an ADR with the `adr-for-agents` skill. |
| `@` import of a document | Use a Markdown link. The agent reads the file when a task needs it. |
| No "Follow the `living-docs` skill" rule | Add this rule as the first rule. |
| Write files before the user confirms | Show the draft first. |
