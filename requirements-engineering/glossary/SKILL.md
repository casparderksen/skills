---
name: glossary
description: >
  Finds and defines the terms of the domain in GLOSSARY.md, and flags terms to avoid. Use only
  when the project has a GLOSSARY.md or GLOSSARY-MAP.md, when the CLAUDE.md of the project says
  to follow living-docs, or when the user asks for a glossary. In such a project, use when you
  discuss or name domain terms. Use when you write or edit GLOSSARY.md or GLOSSARY-MAP.md. Use
  when the user uses a vague term, a term with several meanings, or an avoided term. Use when you name things in code, docs, or requirements. Use
  when a project has no GLOSSARY.md, and the user asks to draft, extract, or bootstrap a
  glossary from existing code, docs, or requirements.
---

# Glossary

Find the concepts of the domain and define them in the glossary. Challenge terms. Make fuzzy
terms precise. Write each resolved term into `GLOSSARY.md` at once.

## Modes

- **`change`**: add, change, or remove terms. Follow this file.
- **`bootstrap`**: the project has no `GLOSSARY.md`. Draft the first glossary from the existing
  code, docs, and requirements. Follow [`references/bootstrap.md`](references/bootstrap.md).

## Use glossary terms everywhere

Code, docs, and requirements use the terms of `GLOSSARY.md`. The user, the code, or a document
can use a term from the `_Avoid_` list of an entry. Then flag the term at once, and name the
glossary term: "The glossary says **Order**, and lists 'purchase' under _Avoid_. Do you mean
**Order**?"

If the user uses a term that conflicts with `GLOSSARY.md`, tell the user at once. "Your glossary
defines 'cancellation' as X, but you seem to mean Y. Which is it?"

## File structure

A bounded context is a boundary within which one set of terms applies. Most repositories have a
single bounded context: one `GLOSSARY.md` at the root.

A repository with several bounded contexts has a `GLOSSARY-MAP.md` at the root. The map links to
the `GLOSSARY.md` of each bounded context. Each `GLOSSARY.md` is in the module that holds the
bounded context:

```
/
├── GLOSSARY-MAP.md
├── src/
├── ordering/
│   ├── GLOSSARY.md
│   └── src/
└── billing/
    ├── GLOSSARY.md
    └── src/
```

- If `GLOSSARY-MAP.md` exists, read it to find the bounded contexts.
- If only a root `GLOSSARY.md` exists, the repository has one bounded context.
- If neither exists, create a root `GLOSSARY.md` when the first term is resolved.
- If there are several bounded contexts, find the bounded context of the current topic. If it is
  not clear, ask the user.

Start a `GLOSSARY.md` from [`references/glossary-template.md`](references/glossary-template.md).
Start a `GLOSSARY-MAP.md` from
[`references/glossary-map-template.md`](references/glossary-map-template.md).

## During the session

### Make fuzzy terms precise

If the user uses a vague term or a term with several meanings, propose a precise canonical term.
"You say 'account'. Do you mean the **Customer** or the **User**? These are different things."

### Test a definition with a scenario

If the boundary of a definition is not clear, make a specific edge case that tests the
boundary: "A **Customer** sends back half of an **Order**. Is that a **Cancellation** or a
**Return**?" Make the user state where one concept ends and the next begins.

### Check the terms in the code

When the code names a concept, check that the code uses the glossary term with the same
meaning. If the code does not, tell the user: "The code calls it `Purchase`. The glossary says
**Order**. Which is right?"

## Entry rules

- Write one canonical term for each concept. List the other words for the concept under
  `_Avoid_`.
- Write one or two sentences for each definition. Tell what the term is, not what it does.
- In a definition, make each other glossary term bold: `**Order**`. Let the sentence tell how
  the two terms relate.
- Write only terms of this domain. Do not add general programming concepts, for example
  timeouts, error types, or utility patterns. This rule applies also when the project uses them
  frequently.
- If terms form natural groups, put each group under a subheading. If not, use one flat list.
- Do not write implementation details. `GLOSSARY.md` is not a spec or a scratch pad. It is only
  a glossary.

## Common mistakes

| Mistake | Fix |
|---|---|
| Use an `_Avoid_` term without comment | Flag the term and name the glossary term. |
| Put an implementation detail (a library, an API, a class) in `GLOSSARY.md` | Remove the detail. |
| Define what a term does | Define what the term is. |
| Collect glossary changes for the end of the session | Update `GLOSSARY.md` when the term is resolved. |
