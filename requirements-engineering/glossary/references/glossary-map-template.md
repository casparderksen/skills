# `GLOSSARY-MAP.md` template

Use this map only in a repository with several bounded contexts. Write one line for each bounded
context. Do not write the `system` line until the root `docs/glossary/GLOSSARY.md` exists. If a
module holds several bounded contexts, add `{bounded context}/` to the path. Replace each
`{placeholder}`.

```markdown
# Glossary Map

## Bounded contexts

- [system](docs/glossary/GLOSSARY.md): terms with one meaning in all bounded contexts
- [{Bounded context name}]({module}/docs/glossary/GLOSSARY.md): {one-line purpose of the bounded context}
```
