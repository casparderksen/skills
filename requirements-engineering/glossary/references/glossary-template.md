# Glossary templates

## `GLOSSARY.md`

Replace each `{placeholder}`. Repeat the entry block for each term.

```markdown
# {Bounded context name}

{One or two sentences: what this bounded context is and why it exists.}

## Language

**{Term}**:
{One or two sentences: what the term is. Bold each other glossary term.}
_Avoid_: {synonym}, {synonym}
```

## `GLOSSARY-MAP.md`

Use this map only in a repository with several bounded contexts. Write one line for each bounded
context.

```markdown
# Glossary Map

## Bounded contexts

- [{Bounded context name}](./{module}/GLOSSARY.md): {one-line purpose of the bounded context}
```
