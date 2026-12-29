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

Agents get context that is current, small, and specific. Reviewers see the requirements that a
change affects. Each requirement traces to its tests.

## Modes

- **`change`**: keep the documentation up to date with each change. Follow this file.
- **`setup`**: write a first `CLAUDE.md`, or refactor an existing one. Follow
  [`references/setup.md`](references/setup.md).

## Terms

| Term | Definition |
|---|---|
| spec | A document that describes one change, from a small fix to a whole project. After you apply the change, the spec is history. |
| documentation delta | The section at the end of a spec that lists the changes to documentation that the change makes. |
| requirement | One EARS statement with a stable id, in a `REQUIREMENTS.md` or one of its group files. |

## Ubiquitous language

Use one term for each concept, and one concept for each term. Code, documentation, and
requirements use the terms of `GLOSSARY.md`. The `glossary` skill gives the rules.

## Documentation is current

The requirements specify the required behavior. The code is the source of truth for the actual
behavior. Specs, plans, and other change documents are history after you apply the change. Never
treat them as the truth.

- When a spec and the documentation disagree, the documentation wins. Answer from the
  documentation. If you mention the spec, call it history. Do not offer to correct the spec.
- When the documentation and the code disagree, report the drift to the user. Do not change the
  documentation to match the code without the approval of the user. Exception: make the user
  docs consistent with the code and the requirements without approval.
- When the requirements and the code disagree, ask the user.

## Update with each change

Each change updates the documentation that it affects, in the same branch.

| Phase | Update |
|---|---|
| Design: spec, plan, or interview | Write the documentation delta. Write each resolved term into the glossary at once. Write each decision that meets the criteria of the `adr-for-agents` skill into an ADR at once. At the end, apply the requirements, contracts, and rule sets of the delta. Commit the glossary, ADRs, requirements, contracts, and rule sets, with no code. |
| Implementation: for each behavior | Write a failing test tagged with the requirement id. Then write the code. If a requirement, decision, contract, or rule set changes, update it in its own commit before the code. |
| End of implementation: before merge | Update the READMEs, the user docs, and `CONTRIBUTING.md`. Run the `requirements` check. |

This order works with frameworks that treat a spec as a change, for example Claude plan mode,
superpowers, and the skills of Matt Pocock. GitHub Spec Kit and OpenSpec are not compatible:
their specs are the truth, and thus a second home for behavior.

End each spec with a `## Documentation delta` section:

```markdown
## Documentation delta

### Requirements

- outbox/F2.3 (new): If delivery of a **message** fails for 24 hours, then the outbox shall drop
  the **message** and log a warning.

### Docs

- `docs/user/relaying.md`: add the 24-hour limit and the warning.
```

- Requirements: the requirements delta, in the format of the `requirements` skill, and other
  changes to `REQUIREMENTS.md` files and `REQUIREMENTS-MAP.md`, for example a purpose line.
- Docs: the contracts, rule sets, user-doc pages, and READMEs to change.

Write `None` under a part that has no change. A spec never edits the documentation itself.

## One home per fact

Each fact lives in one document. Other documents link to it. Three exceptions, which you update
in the same change:

- Requirements and user docs describe the same behavior: the requirements for agents and tests,
  the user docs for people.
- `CLAUDE.md` repeats the most used commands and the standing rules of `CONTRIBUTING.md` and the
  READMEs.
- The root `README.md` summarizes `VISION.md` in one or two sentences.

| Fact | Home | Update when | Skill |
|---|---|---|---|
| Product vision: why the product exists, users, goals, non-goals, quality goals, context | `VISION.md` | The product owner changes the direction | `product-vision` |
| Required behavior, constraints, and assumptions | `REQUIREMENTS.md` and its group files in `docs/requirements/` of the root or the module; `REQUIREMENTS-MAP.md` at the root lists the components | Behavior changes; a component is added or removed | `requirements` |
| Interface shape: operations, messages, fields, types | Contract that the team edits (OpenAPI, AsyncAPI, JSON Schema, `.proto`); `REQUIREMENTS.md` links it | The interface changes | — |
| Business rules of a computation: conditions, formulas, parameters | Rule set that the team edits (for example DMN); a functional group in `REQUIREMENTS.md` links it | The business rules change | `requirements` |
| Domain term | `GLOSSARY.md` in `docs/glossary/` of the root or the module; `GLOSSARY-MAP.md` at the root lists the system and the bounded contexts | A term is added, changed, or removed | `glossary` |
| Decision | `docs/adr/` or `<module>/docs/adr/` | A decision meets the criteria of the `adr-for-agents` skill | `adr-for-agents` |
| Global overview: what the system does, modules, status, open issues | Root `README.md` | The overview no longer matches the system | `readme-docs` |
| How a module works | `<module>/README.md`; large or specialist topics in `docs/internal/` or `<module>/docs/internal/` | The structure of the module changes | `readme-docs` |
| How to contribute | `CONTRIBUTING.md` | The way to contribute changes | `contributing-docs` |
| Rules of conduct and how to report a violation | `CODE_OF_CONDUCT.md` | The reporting contact or the enforcement process changes | `code-of-conduct` |
| Use of the system | `docs/user/` | Behavior or configuration changes; a bug or limitation is found (known limitation on the page of the feature) | `user-docs` |
| Standing rule for agents; the most used and important commands | `CLAUDE.md` | A rule or one of these commands is added or changed | — |

Content without its own document:

| Content | Where it goes |
|---|---|
| Example that defines behavior | Statement or table row in `REQUIREMENTS.md` |
| Illustrative example, sample input and output | Nowhere. Tagged tests verify the statement. |
| Data model | Concepts and relations: `GLOSSARY.md`. Data rules: statements, the contract, or the rule set. Storage: the code. |
| Flow across components | Required behavior: system-scope requirements. How components do it: `docs/internal/`. |
| User stories, mockups, research notes | The spec, as history. A qualifying decision: an ADR. |
| Open questions | Issue tracker, or open issues in the root `README.md`. Never the requirements. |

## Progressive disclosure

Extra context costs tokens and degrades the agent. To find context for a task:

1. Start at `CLAUDE.md`.
2. Find the modules that the task touches. Read the `README.md` of each module, and the
   `REQUIREMENTS.md` and `GLOSSARY.md` in its `docs/requirements/` and `docs/glossary/`, if they
   exist. Read only the group files that the task touches.
3. List the files in `docs/adr/` and `docs/internal/` of each module. Read only the files whose
   names match the task.
4. Read `VISION.md` only when you draft or change requirements.
5. Follow a link only when the task needs the fact behind it. Stop when you have enough.

To write documentation, keep each level small, and move details one level down. Each level links
to the one below:

1. `CLAUDE.md` links to the root documentation: `README.md`, `CONTRIBUTING.md`, `VISION.md`, the
   glossary, the requirements, `docs/adr/`, and `docs/internal/`.
2. The root `README.md` and the maps link to each module. The root `README.md` also links to the
   topics in `docs/internal/`.
3. A module `README.md` links to its topics in `<module>/docs/internal/`.

## Clear writing

- Agent docs follow the ASD-STE100 writing rules, without the controlled dictionary:
  requirements, ADRs for agents, `CLAUDE.md`, the glossary, and skills. One meaning for each word
  and short sentences prevent ambiguity and use fewer tokens. Use the fewest words that keep the
  meaning.
- Human docs follow the Google Developer Documentation Style Guide: user docs, READMEs,
  `CONTRIBUTING.md`, `VISION.md`, and ADRs for humans.

## Citation rules

Documentation is self-contained, so that it does not drift.

- Documentation never cites specs, plans, or untracked files.
- `README.md` files, `CLAUDE.md`, user docs, `VISION.md`, `REQUIREMENTS.md`, and `GLOSSARY.md`
  never cite an ADR. No ADR for agents cites another ADR.
- User docs never link into the repository.

## Common mistakes

| Mistake | Fix |
|---|---|
| Answer from a spec, or weigh a spec against the documentation | The documentation wins. The spec is history. |
| Edit `REQUIREMENTS.md` before the user approves the spec | Write the spec. Put the change in its documentation delta. |
| Spec without a `## Documentation delta` section | Add the section, with both parts. |
| Code commit before the requirements, glossary, ADR, and contract commit | Commit them first, without code. |
| Documentation that links to a spec or plan | Write the fact into the documentation. |
| Fact repeated in two documents, outside the three exceptions | Keep the fact in its home from the routing table. Link to it. |
| Data model, examples file, or diagram next to the requirements | Route it by the table of content without its own document. |
| Load all documentation at the start of a task | Start at `CLAUDE.md`. Follow links only as far as the task needs. |
