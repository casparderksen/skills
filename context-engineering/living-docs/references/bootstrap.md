# Mode `bootstrap`

Set up living docs in a project: write a first `CLAUDE.md`, or refactor an existing one into a
lean file of rules, commands, and links. Read [`SKILL.md`](../SKILL.md) first. Its routing table
gives the home of each fact.

`CLAUDE.md` loads into every session. Thus it holds only what an agent needs in each session: the
what and why, the standing rules, the most used and important commands, and links. It is the
entry point for progressive disclosure: agents start here and follow its links only when a task
needs more. All other facts go to their home in the routing table.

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

## No `CLAUDE.md`

1. Read the repository: build files, `README.md`, `CONTRIBUTING.md`, CI files, existing docs.
2. Draft the file from the template with what the repository shows.
3. Interview the user, one question at a time, about what the repository does not show: the
   what and why, standing rules, and commands that you could not confirm.
4. Write the file.

## Existing `CLAUDE.md`

### Step 1: Classify

Read `CLAUDE.md` and the files it links to. Classify each piece:

| Piece | Destination |
|---|---|
| What and why: tech stack, and why the architecture exists | `CLAUDE.md` intro, one paragraph |
| Standing rule for agents: non-obvious constraint or warning | `CLAUDE.md` `## Rules`, one line, without code references |
| Most used or important command | `CLAUDE.md` `## Commands` |
| Required behavior | `REQUIREMENTS.md`, with the `requirements` skill |
| Domain term | `GLOSSARY.md`, with the `glossary` skill |
| Decision or design rationale | `docs/adr/`, with the `adr-for-agents` skill |
| Global overview, how a module works, or a large topic | `README.md` or `docs/internal/`, with the `readme-docs` skill |
| How to contribute | `CONTRIBUTING.md`, with the `contributing-docs` skill |
| Use of the system | `docs/user/`, with the `user-docs` skill |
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

Write each piece to its destination, with the skill that the table names. Then rewrite
`CLAUDE.md` from the template.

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
