# Mode `bootstrap`

Draft the first requirements of an existing project, in the format of
[`SKILL.md`](../SKILL.md). Read it first. It gives the file formats, the id rules, the tag
syntax, and `check-requirements.py`.

The existing code can have bugs. A statement that only the code supports can make a bug into a
contract. Thus each statement names its source, and the user confirms each step.

## Steps

Do the steps in this order. If a step tells you to stop, stop and wait for the user.

1. **Read the sources.**
   - The public interface of the code, and its tests.
   - User docs and `README.md` files.
   - `GLOSSARY.md`, for the terms.
   - Old specs and plans. Read them as history. Check each claim against the code.
   - Do not use ADRs as a source. ADRs hold decisions, not behavior.
2. **Propose the components and the map.** List each component with its interface operations.
   If there are several components, show the `REQUIREMENTS-MAP.md` that you propose. **Stop.
   Write no statement until the user confirms the components and the map.**
3. **Draft one component at a time.** Write EARS statements. After each statement, show its
   sources in the draft: `[source: test test_resets_after_window]`, `[source: README]`,
   `[source: code Outbox.send]`, `[source: spec 2024-03-relay.md]`.
   - If sources disagree, ask the user which source is correct. Do not choose.
   - Flag each statement that only the code supports: `[code only: confirm]`. The behavior can
     be a bug.
   - **Stop. Wait for the user to confirm the statements of the component.**
4. **Write `REQUIREMENTS.md`** with the confirmed statements. Remove the source notes. Then add
   `req:` tags to the existing tests that assert a statement.
   - A test that asserts several facts gets one tag for each fact. Report the test as a
     violation of the rule "one fact per test" of the `software-design` skill.
5. **Run the check** from the repository root, as the Check section of `SKILL.md` says. A
   non-zero exit code is expected here. Report:
   - statements without a test (`gap`);
   - interface tests that match no statement.

## Limits

- Do not write new tests. Do not change production code. A bug fix or a new test is a later
  change, with its own requirements delta.
- Characterization tests for legacy code are out of scope.
- If the docs and the code disagree, report the difference. Do not fix the docs or the code.

## Report

End with one list for each item:

- Statements that only code supports, and the user's answer for each.
- Disagreements between sources, and the user's answer for each.
- `gap` findings from the check.
- Interface tests that match no statement.
- Tests that assert several facts.

## Common mistakes

| Mistake | Fix |
|---|---|
| Draft statements before the user confirms the components | Propose the components first. Stop. |
| Statement without a source | Name the source after each statement. |
| Code behavior written as contract without a flag | Mark the statement `[code only: confirm]` and ask the user. |
| Write failing tests for the bugs you found | Report the bugs. Do not write tests. |
| Fix the code to match the docs | Report the drift. Do not change the code. |
| Use an ADR as a source of behavior | ADRs hold decisions. Do not use them as a source. |
