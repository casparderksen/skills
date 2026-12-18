# Sub-skills of living-docs Work Standalone

The `living-docs` skill routes each fact to a sub-skill, for example `requirements`, `glossary`,
or `readme-docs`. Each sub-skill works without `living-docs` and without other skills, so that a
user can install and use it alone. Thus a sub-skill states the terms and the citation rules that
it needs, also when `living-docs` states them too.

## Considered Options

- Sub-skills refer to `living-docs` for shared terms and rules — a sub-skill without
  `living-docs` misses rules and terms.
