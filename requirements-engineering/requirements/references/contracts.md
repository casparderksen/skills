# Contracts and rule sets

Rules for a component with a contract or a rule set. The terms are in [`SKILL.md`](../SKILL.md).

## Contract

Link it once under **Interface**. Keep the verb-noun names. The contract is the only home of the
shape:

- Statements use its field names. Never repeat its types, formats, required flags, enums, or
  status codes. State only what it cannot: conditions, order, side effects, states, timing.
- One constraint for each contract: `The <component> shall conform to [<file>](<path>).` Tag the
  tests that validate against the contract.
- A contract of another party goes under **References**.
- The code is generated from the contract, or tested against it.

## Rule set

The only home of its rules and parameters: conditions, formulas, and parameters. The code runs it,
or is tested against it.

- One statement in its functional group links it:
  `When <trigger>, the <component> shall compute <result> with [<file>](<path>).`
- State only what the rule set cannot, for example rounding or capping.
- Tag the tests that verify it.

## Common mistakes

| Mistake | Fix |
|---|---|
| Statement repeats the shape of the contract | Name the field only. |
