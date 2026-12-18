# `REQUIREMENTS.md` template

Replace each `{placeholder}`.

```markdown
# {Component name}

{One sentence: what the component does for its consumers.}

## Interface

- `{verb-noun}`: {what the operation does}

## Functional requirements

### F1: {Verb-noun title of an interface operation or use case}

- F1.1: When {trigger}, the {component} shall {response}.
- F1.2: If {unwanted condition}, then the {component} shall {response}. _(why: {reason})_

## Quality requirements

### Q1: {ISO/IEC 25010 quality characteristic}

- Q1.1: While {state}, the {component} shall {response}.
- Q1.2: The {component} shall {response}. _(verified by: {inspection | analysis | demonstration})_

## Constraints

### C1: {Subject}

- C1.1: The {component} shall {response}.

## References

- [{Standard}]({url}): {what it governs} (governs F1.1)

## Out of scope

- {Behavior that this component does not own} (owned by `{component}`).
```
