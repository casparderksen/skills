---
name: living-docs
description: >
  Keeps the documentation, the requirements, the glossary, and the ADRs up to date with each
  change. Sets up living docs in a project: writes a first CLAUDE.md, or refactors an existing
  one into a lean file of rules, commands, and links. Use only when the user asks for
  living-docs, or when the CLAUDE.md of the project says to follow living-docs. Do NOT trigger
  automatically in other projects. In these projects, use when you write a spec, design, plan,
  or change proposal. Use when you apply a spec or plan. Use when you decide where a fact, rule,
  term, decision, or guideline belongs. Use when a spec, plan, or design document disagrees with
  REQUIREMENTS.md, GLOSSARY.md, an ADR, or a README. Use when you add a standing rule or a
  command for agents, or when the CLAUDE.md is long.
---

# Living docs

## Modes

- **`change`**: keep the documentation up to date with each change. Follow this file.
- **`bootstrap`**: set up living docs in a project. Write a first `CLAUDE.md`, or refactor an
  existing one. Follow [`references/bootstrap.md`](references/bootstrap.md).

## Goals

1. **Trustworthy context.** Agents get context that is current, small, and specific.
2. **Facilitate review.** Reviewers see the requirements that a change affects.
3. **Traceability.** Each requirement traces to its tests. The `requirements` check shows each
   requirement that has no test.
4. **Compatibility.** The skill works with planning frameworks that treat a spec as a change,
   not as the truth.

## Principles

1. **Ubiquitous language.** Use one term for each concept, and one concept for each term. The
   glossary holds the terms.
2. **Documentation is current.** The requirements specify the required behavior. The code is the
   source of truth for the actual behavior. Update the documentation with each change. Specs are
   history.
3. **One home per fact.** Each fact lives in one document. Other documents link to it. The
   routing table names each home.
4. **Progressive disclosure.** Agents load a small entry point first. They follow links only
   when a task needs more.
5. **Clear writing.** Each audience has its own writing rules.

The sections below explain each principle.

## Terms

| Term | Definition |
|---|---|
| spec | A document that describes one change, from a small fix to a whole project. After you apply the change, the spec is history. |
| documentation delta | The section at the end of a spec that lists the changes to documentation that the change makes. |
| requirement | One EARS statement with a stable id. There are three kinds: functional, quality, and constraint. Its scope is a component or the system. |
| system | The whole software product, made of one or more components. |
| component | The smallest part of the system whose interface shows behavior to a consumer outside it. It lies inside one bounded context. It has its own `REQUIREMENTS.md`. |
| bounded context | A boundary within which one set of terms applies. It holds one or more components. It has its own `GLOSSARY.md`. |
| interface | The operations a component offers to its consumers. |
| ADR | Architecture decision record. It records one decision. |

## Ubiquitous language

Use the term from `GLOSSARY.md` in code, documentation, and requirements. Never use a term from
the `_Avoid_` list of an entry. When a concept has no term yet, define one with the `glossary`
skill.

## Documentation is current

Specs, plans, and other change documents describe a change. After you apply the change, these
documents are history. Never use them as a source for requirements. The documentation is the
source of requirements.

When a spec and the documentation disagree, the documentation wins. Answer from the
documentation. If you mention the spec, call it history. Do not offer to correct the spec.

When the documentation and the code disagree, the difference is drift. Report the drift to the
user. Do not change the documentation to match the code without the approval of the user.
Exception: make the user docs consistent with the code and the requirements without approval.
When the requirements and the code disagree, ask the user.

## Update with each change

Each change updates the documentation that it affects, in the same branch. Use the routing
table to find each home. During a change, update
the requirements, the glossary, and the ADRs first. Update the READMEs and the user docs last.

| Phase | Update |
|---|---|
| Design: spec, plan, or interview | Write the documentation delta. Write each resolved term into the glossary, and each decision into an ADR, at once. The `glossary` and `adr-for-agents` skills give the rules. At the end, apply the requirements of the delta. Commit the glossary, the ADRs, and the requirements. |
| Implementation: for each behavior | Write a failing test tagged with the requirement id. Then write the code. If a requirement or decision changes, update it in its own commit before the code. |
| End of implementation: before merge | Update the READMEs, the user docs, and `CONTRIBUTING.md`. Run the `requirements` check. |

This order works with Claude plan mode, superpowers, and the skills of Matt Pocock. These
frameworks treat a spec as a change. GitHub Spec Kit and OpenSpec treat the spec as the truth.
These two frameworks are not compatible, because their specs are a second home for behavior.

End each spec with a `## Documentation delta` section. It lists the documentation that the
change updates:

```markdown
## Documentation delta

### Requirements

- outbox/F2.3 (new): If delivery of a **message** fails for 24 hours, then the outbox shall drop
  the **message** and log a warning.
- outbox/F2.1 (removed)
- outbox/F2.4 (new, replaces F2.1): While the broker is unreachable, …

### Docs

- `docs/user/relaying.md`: add the 24-hour limit and the warning.
```

- Requirements: the requirements delta, in the format of the `requirements` skill.
- Docs: user-doc pages and READMEs to change.

Write `None` under a part that has no change. Keep both parts. A spec never edits the
documentation itself.

## One home per fact

Do not restate a fact. Exception: requirements and user docs describe the same behavior for
different audiences. Requirements are the contract for agents and tests. The user docs explain it
to people. Update
both in the same change.

Second exception: for agents, `CLAUDE.md` repeats commands and rules of `CONTRIBUTING.md` and the
READMEs. Update both in the same change.

## Routing table

| Fact | Home | Update when | Skill |
|---|---|---|---|
| Required behavior (what the system must do) | `REQUIREMENTS.md`; `REQUIREMENTS-MAP.md` lists the components | Behavior changes; a component is added or removed | `requirements` |
| Domain term | `GLOSSARY.md`; `GLOSSARY-MAP.md` lists the bounded contexts | A term is added, changed, or removed | `glossary` |
| Decision | `docs/adr/` or `<module>/docs/adr/` | A decision meets the criteria of the `adr-for-agents` skill | `adr-for-agents` |
| Global overview: what the system does, modules, status, open issues | Root `README.md` | The overview no longer matches the system | `readme-docs` |
| How a module works | `<module>/README.md`; large or specialist topics in `docs/internal/` or `<module>/docs/internal/` | The structure of the module changes | `readme-docs` |
| How to contribute | `CONTRIBUTING.md` | The way to contribute changes | `contributing-docs` |
| Rules of conduct and how to report a violation | `CODE_OF_CONDUCT.md` | The reporting contact or the enforcement process changes | `code-of-conduct` |
| Use of the system | `docs/user/` | Behavior or configuration changes; a bug or limitation is found (known limitation on the page of the feature) | `user-docs` |
| Standing rule for agents; the most used and important commands | `CLAUDE.md` | A rule or one of these commands is added or changed | — |

## Progressive disclosure

Context must be small and specific. Extra context costs tokens and degrades the agent.

To find context for a task:

1. Start at `CLAUDE.md`.
2. Find the modules that the task touches. Read the `README.md`, `REQUIREMENTS.md`, and
   `GLOSSARY.md` of each module, if they exist.
3. List the files in `docs/adr/` and `docs/internal/` of each module. Read only the files whose
   names match the task.
4. Follow a link only when the task needs the fact behind it. Stop when you have enough.

To write documentation:

- Keep each level small. Move details one level down.
- Link to the next level. Each level links to the one below:
  1. `CLAUDE.md` links to the root documentation: `README.md`, `CONTRIBUTING.md`, the glossary,
     the requirements, `docs/adr/`, and `docs/internal/`.
  2. The root `README.md` and the maps link to each module. The root `README.md` also links to
     the topics in `docs/internal/`.
  3. A module `README.md` links to its topics in `<module>/docs/internal/`.

## Clear writing

- Agent docs follow the ASD-STE100 writing rules, without the controlled dictionary. This rule
  applies to requirements, ADRs for agents, `CLAUDE.md`, the glossary, and skills. One meaning
  for each word and short sentences prevent ambiguity and use fewer tokens. Use the fewest words
  that keep the meaning.
- Human docs follow the Google Developer Documentation Style Guide. This rule applies to user
  docs, READMEs, `CONTRIBUTING.md`, and ADRs for humans.

## Citation rules

Documentation is self-contained, so that it does not drift.

- Documentation never cites specs, plans, or untracked files.
- `README.md` files, `CLAUDE.md`, user docs, `REQUIREMENTS.md`, and `GLOSSARY.md` never cite an
  ADR. No ADR for agents cites another ADR.
- User docs never link into the repository.
- `CLAUDE.md` links to `README.md` and `CONTRIBUTING.md`. It repeats only their most used
  commands and standing rules.

## Common mistakes

| Mistake | Fix |
|---|---|
| Answer from a spec, or weigh a spec against the documentation | The documentation wins. The spec is history. |
| Edit `REQUIREMENTS.md` when asked for a spec | Write the spec. Put the change in its documentation delta. |
| Spec without a `## Documentation delta` section | Add the section, with both parts. |
| Code commit before the requirements, glossary, and ADR commit | Commit the requirements, glossary, and ADRs first, without code. |
| Documentation that links to a spec or plan | Write the fact into the documentation. |
| Fact repeated in two documents, except in user docs and `CLAUDE.md` | Keep the fact in its home from the routing table. Link to it. |
| Load all documentation at the start of a task | Start at `CLAUDE.md`. Follow links only as far as the task needs. |
| Synonym for a glossary term, or one word for two concepts | Use the glossary term. Define a missing term with the `glossary` skill. |
