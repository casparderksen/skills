# Mode `setup-claude-md`

Write a first `CLAUDE.md`, or refactor an existing one into a lean file of rules, commands, and
links. Read [`SKILL.md`](../SKILL.md) first. Its routing table gives the home of each fact.
`CLAUDE.md` loads into every session, so it holds only what each session needs.

If the user skips this mode, and no `CLAUDE.md` has the rule "Follow the `living-docs` skill.",
propose a `CLAUDE.md` with only that rule, or to add only that rule. Without it, the skill does
not trigger. If the user declines, do not ask again.

## Template

Write `CLAUDE.md` from [`assets/CLAUDE.template.md`](../assets/CLAUDE.template.md).

- Copy the template text word for word. Fill or remove each `<placeholder>`. Never invent
  content.
- 50 lines at most, template text included. Move the rest of the project content to the files
  that `CLAUDE.md` links to.
- Intro: one paragraph: tech stack, and why the architecture exists. Leave out an unknown why,
  and a why that an ADR holds: `## Docs` links the ADRs.
- `## Rules`: "Follow the `living-docs` skill." first. Then one line for each standing rule: a
  non-obvious constraint or warning, without code names.
- `## Commands`: only the most used and important, for example build, test, analysis gate,
  format, and docs build. Move install, release, and other commands to `CONTRIBUTING.md`. Create
  it if it is missing.
- `## Docs`: link only to files that exist. Name the `docs/` folders of each module only if a
  module has one. Use Markdown links, not `@` imports: these load the file into every session.
- Remove empty sections.
- Leave out facts that have another home, and content that the code or directory listings show.
- Keep the commands and rules in `CONTRIBUTING.md` and the READMEs also. They are for people.

## No `CLAUDE.md`

1. Draft the file from the build files, `README.md`, `CONTRIBUTING.md`, CI files, and docs.
2. Ask the user, one question at a time, about what the repository does not show: the what and
   why, standing rules, and commands that you could not confirm.
3. Show the draft. Stop. Write it after the user confirms.

## Existing `CLAUDE.md`

Classify each piece of `CLAUDE.md` and of the files it links to:

- What and why, standing rule, most used or important command: keep it in `CLAUDE.md`. A
  decision that meets the criteria of `adr-for-agents` moves to an ADR, with its why.
- Same as template text, code lists, content from directory listings or source code, session
  notes: delete it.
- Already in its home: delete it.
- Each other piece, for example a rule that states behavior, design rationale, a term, or how to
  contribute: move it to its home in the routing table of `SKILL.md`, with the skill that the
  table names.

1. Show the user the classification, what you delete, what moves where, and the new draft.
   Write nothing before the user confirms.
2. Write each piece to its destination, with the skill that the table names. Then rewrite
   `CLAUDE.md` from the template.

## Multi-module projects

- Root `CLAUDE.md`: repository-wide rules and commands, and links to the modules.
- Module `CLAUDE.md`: commands and rules of that module only, and links to `<module>/README.md`
  and `<module>/docs/internal/` if they exist. No template text: agents load the root
  `CLAUDE.md` also.
- Module topics go to `<module>/README.md` or `<module>/docs/internal/`. Topics that span
  modules go to `docs/internal/`.

## Common mistakes

| Mistake | Fix |
|---|---|
| Behavior, design rationale, a term, or how to contribute in `CLAUDE.md` | Move it to its home in the routing table. |
| Why of a decision in the intro and in an ADR | Keep it in the ADR only. |
| Template text changed or left out | Copy it word for word. |
| Files written before the user confirms | Show the draft first. |
