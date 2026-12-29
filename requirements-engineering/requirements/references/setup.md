# Mode `setup`

Draft the first requirements of an existing project, in the format of
[`SKILL.md`](../SKILL.md). Read it first: it gives the file formats, the id rules, the tag syntax,
and the check. The code can have bugs, and a statement that only the code supports can make a
bug into a contract. Thus each statement names its source, and the user confirms each step.

## Steps

If a step says stop, stop and wait for the user.

1. **Read the sources:**
   - the public interface of the code, and its tests;
   - contracts, for example OpenAPI or JSON Schema. A file generated from code is code;
   - rule sets, for example DMN;
   - user docs and `README.md` files;
   - `GLOSSARY-MAP.md` and the `GLOSSARY.md` files, for the terms;
   - `VISION.md`, if it exists: its users and goals point to interface operations. Draft no
     statement for behavior that a non-goal excludes;
   - old specs and plans, as history. Check each claim against the code.

   Do not use ADRs: they hold decisions, not behavior.
2. **Propose the components and the map.** List each component with its interface operations.
   With several components, show the proposed `REQUIREMENTS-MAP.md`. **Stop. Write no statement
   until the user confirms the components and the map.**
3. **Draft one component at a time.** After each EARS statement, show its sources:
   `[source: test test_resets_after_window]`, `[source: README]`, `[source: code Outbox.send]`,
   `[source: spec 2024-03-relay.md]`.
   - If sources disagree, ask the user which one is correct. Do not choose.
   - Flag each statement or assumption that only the code supports: `[code only: confirm]`. It
     can be a bug.
   - Use a rule or state table where **Tables** in [`SKILL.md`](../SKILL.md) says so.
   - Propose assumptions, with sources: inputs and systems that the code relies on and does not
     check.
   - **Stop. Wait for the user to confirm the statements of the component.**
4. **Write `REQUIREMENTS.md`**, in the folder that **Components and placement** in
   [`SKILL.md`](../SKILL.md) gives, with the confirmed statements, without the source notes. Add
   `req:` tags to the existing tests that assert a statement. A test that asserts several facts
   gets one tag for each fact. Report it: each test must assert one fact.
5. **Run the check**, as `SKILL.md` says. A non-zero exit code is expected here.

## Limits

- Do not write new tests. Do not change production code. A bug fix or a new test is a later
  change, with its own requirements delta. Characterization tests are out of scope.
- If the docs and the code disagree, report the difference. Do not fix either.

## Report

End with one list for each item:

- Statements and assumptions that only the code supports, and the answer of the user for each.
- Disagreements between sources, and the answer of the user for each.
- `gap` findings of the check.
- Interface tests that match no statement.
- Tests that assert several facts.

## Common mistakes

| Mistake | Fix |
|---|---|
| Statements before the user confirms the components | Propose the components first. Stop. |
| Statement without a source | Name the source after each statement. |
| Code behavior as contract, without a flag | Mark it `[code only: confirm]`, and ask the user. |
| Failing tests for the bugs that you found | Report the bugs. Do not write tests. |
| Code changed to match the docs | Report the drift. Do not change the code. |
