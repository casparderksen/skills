# `REQUIREMENTS.md` template

Replace each `{placeholder}`.

```markdown
# {Component name}

{One sentence: what the component does for its consumers.}

## Interface

Contract: [`{contract file}`]({path}) (if a contract defines the interface)

- `{verb-noun}`: {what the operation does} ({group ids})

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

## Assumptions

- A1: {Environment fact that the component relies on and does not check.}

## References

- [{Source}]({url}): {what it governs} (governs F1.1, F2.3)

## Out of scope

- {Behavior that this component does not own} (owned by `{component}`).
```

## Group file template

```markdown
# F{n}: {Verb-noun title}

- F{n}.1: When {trigger}, the {component} shall {response}.
```
