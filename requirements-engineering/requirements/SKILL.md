---
name: requirements
description: >
  Writes EARS requirements with stable ids in REQUIREMENTS.md, and traces them to tagged tests.
  Use only when the project has a REQUIREMENTS.md or REQUIREMENTS-MAP.md, when the CLAUDE.md of
  the project says to follow living-docs, or when the user asks for requirements. In such a
  project, use when you add, change, or remove behavior of a system. Use when you write or edit
  a REQUIREMENTS.md, its group files, or REQUIREMENTS-MAP.md. Use when you turn a spec, plan, or
  user request into requirement changes. Use when you tag tests with requirement ids (req:F1.2,
  req:outbox/F1.2), check traceability between requirements and tests, or add req: test tags to
  an existing codebase. Use when a project has no REQUIREMENTS.md, and the user asks to draft,
  extract, reverse-engineer, set up, or bootstrap requirements from existing code, tests, docs,
  or old specs.
---

# Requirements

Requirements are EARS statements with stable ids, in one `REQUIREMENTS.md` for each component.
Each test at the interface of a component has a tag with the id of each requirement that it
verifies. `scripts/check-requirements.py` reports requirements without a test, and tags without
a requirement.

| Term | Definition |
|---|---|
| system | The whole software product, made of one or more components. |
| component | The smallest part of the system whose interface shows behavior to a consumer outside it. It lies inside one bounded context, and has its own `REQUIREMENTS.md`. |
| bounded context | A boundary within which one set of terms applies. It holds one or more components. |
| interface | The operations that a component offers to its consumers. |
| requirement | One EARS statement with a stable id. Kinds: functional (`Fn.m`, what it does at its interface), quality (`Qn.m`, how well, for one ISO/IEC 25010 characteristic), and constraint (`Cn.m`, a restriction on the solution, for example a platform). Its scope is a component or the system. |
| group | The statements of one interface operation or use case (functional), one ISO/IEC 25010 characteristic (quality), or one subject (constraint), under one heading with its id and title. |
| group file | A file that holds one functional group of a `REQUIREMENTS.md`. |
| requirements delta | A list of requirement changes: new, reworded, or removed. |
| assumption | A fact about the environment (other systems, users, hardware, input data) that the component relies on and does not check. Id `An`. Not a requirement. |
| contract | A file that the team edits to define the shape of an interface: OpenAPI, AsyncAPI, JSON Schema, or `.proto`. The code is generated from it or tested against it. A file generated from code is not a contract. |
| rule set | A file that the team edits to define the business rules of a computation: conditions, formulas, and parameters, for example a DMN decision model. The code runs it or is tested against it. A file generated from code is not a rule set. |

## Modes

- **`change`**: add, change, or remove behavior. Follow this file.
- **`setup`**: the project has no `REQUIREMENTS.md`. Draft the first requirements from the code,
  tests, and docs. Follow [`references/setup.md`](references/setup.md).

## Components and placement

A component is, for example: the root package of a bounded context in hexagonal or DDD code (its
inbound ports are its interface; an adapter only if its protocol is a contract, for example a
public HTTP API or a message format), the public API of a published library artifact, a CLI
command, or a BCE business component.

- One component: one `docs/requirements/REQUIREMENTS.md`, no map, bare ids (`F1.2`).
- Several components: `REQUIREMENTS-MAP.md` at the repository root lists them. The
  `REQUIREMENTS.md` of each component is in `<module>/docs/requirements/` of the module that
  holds it. If a module holds several components, each has a subfolder:
  `<module>/docs/requirements/<component>/`. Ids have the component name as prefix:
  `outbox/F1.2`.
- Requirements with system scope go in the root `docs/requirements/REQUIREMENTS.md`. A map lists
  it under the reserved name `system`, with the prefix `system`: `system/Q1.1`.
- Create a file only when you need it: the map for the second component, and in a repository
  with a map, the root file for the first requirement with system scope.

To split one component into several, do these steps in one commit: move the statements to the
`REQUIREMENTS.md` of each new component and keep their numbers; keep the system-scope
statements in the root file; write `REQUIREMENTS-MAP.md`; add the prefix to each `req:` tag; if
`CLAUDE.md` links `REQUIREMENTS.md`, link `REQUIREMENTS-MAP.md` instead.

## `REQUIREMENTS.md`

Start from [`references/requirements-template.md`](references/requirements-template.md). Keep
its section order. Omit each empty section and group.

Sections:

- **Interface.** Each operation as verb-noun, with no transport. Each operation traces to
  exactly one functional group.
- **Contract.** Link it once under **Interface**. Keep the verb-noun names. The contract is the
  only home of the shape:
  - Statements use its field names. Never repeat its types, formats, required flags, enums, or
    status codes. State only what it cannot: conditions, order, side effects, states, timing.
  - One constraint for each contract: `The <component> shall conform to [<file>](<path>).` Tag
    the tests that validate against the contract.
  - A contract of another party goes under **References**.
- **Rule set.** Link it in the functional group whose behavior it defines, with one statement:
  `When <trigger>, the <component> shall apply the rule set [<file>](<path>).` The rule set is
  the only home of its rules and parameters. Never repeat them. State only what it cannot, for
  example order, rounding, or capping. Tag the tests that verify the rule set.
- **Functional requirements.** One group for each interface operation or use case, with a
  verb-noun title.
- **Quality requirements.** One group for each ISO/IEC 25010:2023 characteristic, in ISO order:
  functional suitability, performance efficiency, compatibility, interaction capability,
  reliability, security, maintainability, flexibility, safety. A quality statement about one
  operation goes here and names it.
- **Constraints.** One group for each subject, for example platform or databases. Business rules
  are functional requirements, not constraints.
- **Assumptions.** Optional. No `shall`, tag, or marker. If the component must handle the fact
  being false, write an `If … then` statement instead. Write no code for a case that an
  assumption excludes. If a change, bug report, or test contradicts an assumption: stop, quote
  it, and ask the user.
- **References.** Optional. External sources of requirements: regulation, standards, or internal
  policy. Each entry names the ids of the statements it governs. When a statement gets a new
  id, update the ids. Tests do not verify the sources.
- **Out of scope.** Never omit. Behavior that the component does not own, and its owner.

Statements:

- **Statement line.** `- <Kn.m>: <EARS statement>`. `K` is `F`, `Q`, or `C`. Each kind has its
  own numbers. Each statement is in exactly one group.
- **Tables.** Use a rule or state table instead of statement lines for three or more statements
  of a group that differ only in condition and response values, or for one state machine with
  three or more states. Format: [`references/tables.md`](references/tables.md).
- **EARS.** Only these patterns:
  - Ubiquitous: `The <component> shall <response>.`
  - Event-driven: `When <trigger>, the <component> shall <response>.`
  - Unwanted behavior: `If <condition>, then the <component> shall <response>.`
  - State-driven: `While <state>, the <component> shall <response>.`
  - Optional feature: `Where <feature is included>, the <component> shall <response>.`
  - Complex: a combination of these.

  Use only `shall`, never `should` or `may`. The subject is the component name. Write error and
  edge cases with `If … then` or `While`.
- **Terms.** If the project has a `GLOSSARY.md`, use its terms, in bold.
- **Reason.** Optional `_(why: …)_`: one clause with the reason, or an assumption id
  (`_(why: A2)_`). It is not a trace target. A reason that needs rejected alternatives is an ADR.
- **Verification marker.** A test is the default verification. If no automated test can verify
  a statement, end it with `_(verified by: inspection)_`, `_(verified by: analysis)_`, or
  `_(verified by: demonstration)_`. It then needs no tag. A statement that a test can verify
  never has a marker.
- **Excluded content.** No entities (the glossary owns them), decisions (ADRs own them),
  examples, data models, or diagrams. An example that defines behavior is a statement or table
  row.
- **Citations.** Never cite specs, plans, untracked files, or ADRs.

## Group files

If a `REQUIREMENTS.md` has more than 10 functional groups, move each functional group to a group
file in the same folder. Add each new functional group as a group file. The `REQUIREMENTS.md`
keeps all other sections.

- File name: `<group id>-<slug>.md`, for example `F2-elderly-reduction.md`. The slug is the group
  title in kebab-case. You can shorten a long title.
- Content: the group heading as title, then its statements: `# F2: Calculate elderly reduction`.
- In `REQUIREMENTS.md`, a link line replaces each group, in the same place:
  `- [F2: Calculate elderly reduction](F2-elderly-reduction.md)`.
- Ids and tags do not change. Move all groups in one commit.
- If the number of functional groups goes down to 10 or fewer, keep the group files.
- Each rule for `REQUIREMENTS.md` applies to its group files.

## `REQUIREMENTS-MAP.md`

Start from [`references/requirements-map-template.md`](references/requirements-map-template.md).
The link text is the component name and id prefix: lowercase letters, digits, and `-`. `system`
is reserved and comes first. Write a purpose of one line for each component. No requirements and
no relationships in the map. With several bounded contexts, use one `## <Bounded context>`
heading for each, instead of `## Components`.

## Ids and change

Ids are stable, also for table rows and assumptions (`An`). Never renumber. Never reuse a
removed id.

| Change | Action |
|---|---|
| New behavior | Add a statement. Its id follows the highest id ever issued in the group. Find removed ids with `git log -p -- <file>`. Without history, use the highest id in the file, and tell the user. |
| New wording, same meaning | Edit the statement. Keep the id. |
| New meaning: wider, narrower, new condition, new response | Delete the statement. Add a new id. Tests that cite the old id fail the check until you update them. |
| New kind, for example functional to quality | Delete the statement. Add a new id of the new kind. |
| Behavior removed | Delete the statement, with no tombstone. Delete its tests in the code commit. |

The meaning changed if a test that verifies the old statement does not verify the whole new
statement.

- Never edit requirements to match the code. Report the drift to the user.
- If two branches issue the same new id, renumber the ids of the newer branch, and update its
  tags.

## Requirements delta

Do not add behavior without a requirement. Write each requirement change as a requirements delta
before you change tests or code: in the spec, or if there is no spec, to the user.

```markdown
### Requirements

- outbox/F1.3 (new): If the message key is empty, then the outbox shall reject the send.
- outbox/F1.2 (reworded): If no transaction is active, then the outbox shall reject the send.
- outbox/F2.2 (removed): While the broker is unreachable, the outbox shall retry the send every
  minute.
- outbox/F2.4 (new, replaces F2.2): While the broker is unreachable, …
```

- `(reworded)` is only for the same meaning. A new meaning is a `(removed)` line and a
  `(new, replaces …)` line.
- A `(removed)` line quotes the removed statement, so that the reviewer sees what goes.
- A table row: write the full EARS statement of lead-in and row.
- An assumption: the same lines, for example `outbox/A2 (new): …`.
- If the project has a `VISION.md`, read it before you write a delta. If the delta adds behavior
  that a non-goal excludes, or removes behavior that a goal needs, stop. Quote the non-goal or
  goal, and ask the user. Never change `VISION.md` to fit a requirement.
- Apply the delta to `REQUIREMENTS.md`. Commit it first, with the contract and rule set changes
  and no test or code. Then, for each behavior, write a failing test tagged with the id, then
  the code.

## Tests and tags

- Each test at the interface of a component has one tag for each requirement that it verifies.
  Tests of internals have no tag.
- An edge case of an existing statement gets another test with the same id. An edge case that
  shows a missing statement needs the `If … then` or `While` statement first.
- Test names follow the convention of the project. The tag holds the id.
- The literal text `req:<id>` must be in the test source. Tag syntax:
  [Java (JUnit 5)](references/test-tags-java.md), [Python (pytest)](references/test-tags-python.md),
  [TypeScript (Playwright)](references/test-tags-typescript.md).
- A commit that implements a requirement names its id: `feat(outbox/F1.3): reject empty message
  key`, or with no map `feat(F1.3): …`.

## Check

```bash
python3 <directory of this skill>/scripts/check-requirements.py
```

Run it from the repository root once, when the change is complete: before its last commit or
its pull request. Gaps are expected during the implementation. Exit code 0 means no failing
finding. The scan reads all files except Markdown, and skips hidden and build output
directories.

Each finding line names its kind, file, line, and problem, for example `gap` (a statement with
no tagged test and no marker) or `unknown-id` (a tag that names no statement). `verified-by`
lines list statements verified without a test. They are not failures.

Also use your judgment: each interface operation has a functional group, and each tagged test
asserts what its statement says.

## Common mistakes

| Mistake | Fix |
|---|---|
| Widen a statement and keep its id | The meaning changed. Remove it and add a new id. |
| Test, code, and requirement in one commit | Commit the requirements change first. |
| Code before the tagged test | Write the failing tagged test first. |
| Marker on a statement that a test can verify | Remove the marker. Write the test. |
| Tag on a test of an internal class | Remove the tag. |
| Statement repeats the shape of the contract | Name the field only. |
| Code for a case that an assumption excludes | Remove it, or replace the assumption with an `If … then` statement. |
