# `REQUIREMENTS-MAP.md` template

Replace each `{placeholder}`. Do not write the `system` line until
`docs/requirements/REQUIREMENTS.md` exists. If a module holds several components, add
`{component}/` to the path.

```markdown
# Requirements Map

{Project}: {one sentence: what the system does}.

## Components

- [system](docs/requirements/REQUIREMENTS.md): {purpose of the requirements with system scope}
- [{component}]({module}/docs/requirements/REQUIREMENTS.md): {one-line purpose}
```
