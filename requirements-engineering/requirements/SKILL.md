---
name: requirements
description: >
  Writes EARS requirements with stable ids in REQUIREMENTS.md, and traces them to tagged tests.
  Use only when the project has a REQUIREMENTS.md or REQUIREMENTS-MAP.md, when the CLAUDE.md of
  the project says to follow living-docs, or when the user asks for requirements. In such a
  project, use when you add, change, or remove behavior of a
  system. Use when you write or edit a REQUIREMENTS.md or REQUIREMENTS-MAP.md. Use when you turn
  a spec, plan, or user request into requirement changes. Use when you tag tests with
  requirement ids (req:F1.2, req:outbox/F1.2). Use when you check traceability between
  requirements and tests. Use when a project has no REQUIREMENTS.md, and the user asks to
  draft, extract, reverse-engineer, or bootstrap requirements from existing code, tests, docs,
  or old specs. Use when the user asks to add requirement traceability (req: test tags) to an
  existing codebase.
---

# Requirements

Requirements are EARS statements with stable ids, in one `REQUIREMENTS.md` for each component.
Each test at the interface of a component has a tag with the id of the requirement that it
verifies. `scripts/check-requirements.py` reports requirements without a test and tags without a
requirement.

| Term | Definition |
|---|---|
| requirement | One EARS statement with a stable id. There are three kinds: functional, quality, and constraint. Its scope is a component or the system. |
| system | The whole software product, made of one or more components. |
| component | The smallest part of the system whose interface shows behavior to a consumer outside it. It lies inside one bounded context. It has its own `REQUIREMENTS.md`. |
| bounded context | A boundary within which one set of terms applies. It holds one or more components. |
| interface | The operations a component offers to its consumers. |
| requirements delta | A list of requirement changes: new, reworded, or removed. |
| functional requirement | What the component or system does at its interface (`Fn.m`). |
| quality requirement | How well the component or system does it, for one ISO/IEC 25010 quality characteristic (`Qn.m`). |
| constraint | A restriction on the solution that is neither behavior nor quality, for example a supported platform (`Cn.m`). |

## Modes

- **`change`**: add, change, or remove behavior. Follow this file.
- **`bootstrap`**: the project has no `REQUIREMENTS.md`. Draft the first requirements from the
  existing code, tests, and docs. Follow [`references/bootstrap.md`](references/bootstrap.md).

## Components

Examples of components:

- Hexagonal or DDD code: the root package of a bounded context. Its inbound ports are its
  interface. An adapter is a component only if its protocol is a contract, for example a public
  HTTP API or a message format.
- Library: the public API of each published artifact.
- CLI: the command.
- BCE: the business component.

## Placement

- One component: put one `REQUIREMENTS.md` at the root. Do not write a map. Use bare ids
  (`F1.2`).
- Several components: `REQUIREMENTS-MAP.md` at the root lists each component. Put the
  `REQUIREMENTS.md` of each component in the folder that holds the component. Each id has the
  component name as prefix: `outbox/F1.2`.
- Put the requirements whose scope is the system in the root `REQUIREMENTS.md`. If there is a
  map, the map lists this file under the reserved name `system`. Its ids have the prefix
  `system`: `system/Q1.1`.
- Create a file only when you need it. Create the map when the second component appears. In a
  repository with a map, create the root file when the first requirement with system scope
  appears.

To split one component into several, do all steps in one commit:

1. Move the statements from the root `REQUIREMENTS.md` to the `REQUIREMENTS.md` of the new
   component folder. Keep the numbers.
2. Keep statements with system scope in the root `REQUIREMENTS.md`.
3. Write `REQUIREMENTS-MAP.md`.
4. Add the component prefix to each `req:` tag.

## `REQUIREMENTS.md`

Start from [`references/requirements-template.md`](references/requirements-template.md).

- `## Interface`: write each operation as verb-noun, without reference to a transport. Each
  operation traces to exactly one functional group.
- Three requirement sections, in this order:
  - `## Functional requirements`: groups `### Fn: <title>`. Write one group for each interface
    operation or use case. Use a verb-noun title.
  - `## Quality requirements`: groups `### Qn: <title>`. Write one group for each ISO/IEC
    25010:2023 quality characteristic. Use the name of the characteristic as the title. Use the
    ISO order: functional suitability, performance efficiency, compatibility, interaction
    capability, reliability, security, maintainability, flexibility, safety.
  - Put a quality statement about one operation in the quality group. Name the operation in the
    statement.
  - `## Constraints`: groups `### Cn: <title>`. Group the constraints by subject, for example
    platform, databases, or regulation.
- Omit each section and group that has no statements, except `## Out of scope`. Each statement
  belongs to exactly one group.
- Statement line: `- <Kn.m>: <EARS statement>`, where `K` is `F`, `Q`, or `C`. Each kind has its
  own numbers.
- Use only these EARS patterns:
  - Ubiquitous: `The <component> shall <response>.`
  - Event-driven: `When <trigger>, the <component> shall <response>.`
  - Unwanted behavior: `If <condition>, then the <component> shall <response>.`
  - State-driven: `While <state>, the <component> shall <response>.`
  - Optional feature: `Where <feature is included>, the <component> shall <response>.`
  - Complex: a combination of the patterns above.
- Use `shall` only. Do not use `should` or `may`. The subject is the component name.
- Use `If … then` and `While` for error cases and edge cases.
- If the project has a `GLOSSARY.md`, use its terms, in bold.
- `_(why: …)_` is optional. Write one clause: the reason for the rule. It is not a trace target.
  If the reason needs rejected alternatives, write an ADR instead.
- `## References` is optional. List the external standards that the component conforms to. Tests
  do not verify them.
- Do not write a `## Entities` section, because the glossary owns terms. Do not write a
  `## Decisions` section, because ADRs own decisions.

### Verification marker

A test is the default verification. If no automated test can verify a statement, end the
statement with one marker: `_(verified by: inspection)_`, `_(verified by: analysis)_`, or
`_(verified by: demonstration)_`. A statement with a marker needs no tag. A statement that a
test can verify never has a marker.

## `REQUIREMENTS-MAP.md`

Start from [`references/requirements-map-template.md`](references/requirements-map-template.md).

- The link text is the component name and the id prefix. Use lowercase letters, digits, and `-`.
- The name `system` is reserved. It comes first.
- Write a purpose of one line for each component.
- Do not put requirements or a relationships section in the map.
- If there are several bounded contexts, group the components under one `## <Bounded context>`
  heading for each bounded context, instead of `## Components`.

## Ids and change

Ids are stable. Never renumber. Never reuse a removed id.

| Change | Action |
|---|---|
| New behavior | Add a statement. Its id continues after the highest id ever issued in the group. Use `git log -p -- <file>` to find removed ids. |
| New wording, same meaning | Edit the statement. Keep the id. |
| Meaning changes: wider, narrower, new condition, new response | Delete the statement. Add a new id. Tests that cite the old id fail the check until you update them. |
| Kind changes (for example functional to quality) | Delete the statement. Add a new id of the new kind. |
| Behavior removed | Delete the statement. Do not leave a tombstone. Delete its tests in the code commit. |

To decide if the meaning changes, ask this question: does a test that verifies the old statement
still verify the whole new statement? If the new statement needs a new test case, the meaning
changed.

- Do not add behavior without a requirement. Propose the requirement change first.
- Never edit requirements to match the code. Report the drift to the user.
- If two branches issue the same new id, the branches conflict in `REQUIREMENTS.md`. Then
  renumber the ids of the newer branch, and update its tags.

## Requirements delta

Write each requirement change as a requirements delta before you change tests or code. If there
is a spec, put the delta in the spec. If there is no spec, show the delta to the user.

```markdown
### Requirements

- outbox/F1.3 (new): If the message key is empty, then the outbox shall reject the send.
- outbox/F1.2 (reworded): If no transaction is active, then the outbox shall reject the send.
- outbox/F2.2 (removed)
- outbox/F2.4 (new, replaces F2.2): While the broker is unreachable, …
```

Use `(reworded)` only for a change with the same meaning. Write a meaning change as a
`(removed)` line and a `(new, replaces …)` line.

Apply the delta in its own first commit, with no test or code change. Then, for each behavior,
write a failing test tagged with the id. Then write the code.

## Tests and tags

- Each test at the interface of a component has one tag for each requirement that it verifies.
  Tests of internals have no tag.
- An edge case can be an instance of an existing statement. Then write another test with the
  same id.
- An edge case can show a missing statement. Then add the `If … then` or `While` statement
  first.
- Test names follow the naming convention of the project. The tag holds the id.
- The literal text `req:<id>` must be in the test source. The tag syntax for each test framework
  is in:
  - Java (JUnit 5): [`references/test-tags-java.md`](references/test-tags-java.md)
  - Python (pytest): [`references/test-tags-python.md`](references/test-tags-python.md)
  - TypeScript (Playwright):
    [`references/test-tags-typescript.md`](references/test-tags-typescript.md)
- A commit that implements a requirement names its id: `feat(outbox/F1.3): reject empty message
  key`. If there is no map: `feat(F1.3): reject empty message key`.

## Check

Run from the repository root:

```bash
python3 <directory of this skill>/scripts/check-requirements.py
```

Run the check once, when the change is complete: before the last commit of the change, or before
the pull request. Do not run the check during the implementation, because gaps are expected until
the last behavior is complete. Exit code 0 means that there is no failing finding.

The scan reads all files except Markdown files. It skips directories whose name starts with `.`.
It also skips these directories: `target`, `build`, `dist`, `node_modules`, `coverage`,
`playwright-report`, and `test-results`.

| Finding | Meaning |
|---|---|
| `gap` | Statement with no tagged test and no marker |
| `unknown-id` | Tag names no statement (drift or typo) |
| `malformed-id` | Tag text is not a valid id |
| `prefix-mismatch` | Bare id in a repository with a map, or prefixed id without a map |
| `marker-and-tag` | Statement has a marker and a tag |
| `duplicate-id` | Same id defined twice in one component |
| `missing-component` | Map lists a file that does not exist or is outside the repository, or the map does not list the root `REQUIREMENTS.md` as `system` |
| `duplicate-component` | Map lists the same component name twice |
| `unreadable` | Requirements file or map is not UTF-8 |
| `empty-scan` | No requirements found, a mapped component has no statements, or no source files scanned |
| `verified-by` | Statement verified without a test. The check lists it. It is not a failure. |

Also use your judgment. Check that each interface operation has a functional group. Check that
each tagged test asserts what its statement says.

To run the check in CI on pull requests to `main`, see [`references/ci.md`](references/ci.md).

## Common mistakes

| Mistake | Fix |
|---|---|
| Widen a statement and keep its id | The meaning changed. Remove the statement and add a new id. |
| Test, code, and requirement in one commit | Commit the requirements delta first, without tests or code. |
| Code before the tagged test | Write the failing tagged test first. |
| Marker on a statement that a test can verify | Remove the marker. Write the test. |
| Tag on a test of an internal class | Remove the tag. |
| `should` or `may` in a statement | Use only `shall`. |
