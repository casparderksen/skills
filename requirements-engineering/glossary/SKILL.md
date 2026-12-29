---
name: glossary
description: >
  Finds and defines the terms of the domain in GLOSSARY.md, and flags terms to avoid. Use only
  when the project has a GLOSSARY.md or GLOSSARY-MAP.md, when the CLAUDE.md of the project says
  to follow living-docs, or when the user asks for a glossary. In such a project, use when you
  discuss or name domain terms. Use when you write or edit GLOSSARY.md or GLOSSARY-MAP.md. Use
  when the user uses a vague term, a term with several meanings, or an avoided term. Use when
  you name things in code, docs, or requirements.
  Use when a project has no GLOSSARY.md, and the user asks to draft, extract, set up, or bootstrap
  a glossary from existing code, docs, or requirements.
---

# Glossary

Find the concepts of the domain, and define them in `GLOSSARY.md`. Challenge terms. Make fuzzy
terms precise. Write each resolved term into `GLOSSARY.md` at once, not at the end of the
session.

## Modes

- **`change`**: add, change, or remove terms. Follow this file.
- **`setup`**: the project has no `GLOSSARY.md`. Draft the first glossary from the existing
  code, docs, and requirements. Follow [`references/setup.md`](references/setup.md).

## Use the glossary terms

Code, docs, and requirements use the terms of `GLOSSARY.md`. When the user, the code, or a
document deviates, tell the user at once, and name the glossary term:

- An `_Avoid_` term: "The glossary says **Order**, and lists 'purchase' under _Avoid_. Do you
  mean **Order**?"
- Another meaning: "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is
  it?"
- Another name in the code: "The code calls it `Purchase`. The glossary says **Order**. Which is
  right?"
- A vague term, or a term with several meanings: propose a precise term. "You say 'account'. Do
  you mean the **Customer** or the **User**?"

If the boundary of a definition is not clear, test it with an edge case: "A **Customer** sends
back half of an **Order**. Is that a **Cancellation** or a **Return**?" Make the user state where
one concept ends and the next begins.

## File structure

A bounded context is a boundary within which one set of terms applies. Most repositories have a
single bounded context: one `docs/glossary/GLOSSARY.md`. A repository with several bounded
contexts has a `GLOSSARY-MAP.md` at the repository root. The map links to the `GLOSSARY.md` of
each bounded context, in `<module>/docs/glossary/` of the module that holds it. If a module holds
several bounded contexts, each has a subfolder: `<module>/docs/glossary/<bounded context>/`.

Terms with one meaning in all bounded contexts go in the root `docs/glossary/GLOSSARY.md`. The
map lists it first, under the reserved name `system`. A term with different meanings goes in the
glossary of each bounded context, never in the system glossary.

```
/
├── GLOSSARY-MAP.md
├── docs/glossary/GLOSSARY.md        # system
├── ordering/
│   ├── docs/glossary/GLOSSARY.md
│   └── src/
└── billing/
    ├── docs/glossary/GLOSSARY.md
    └── src/
```

- If neither file exists, create `docs/glossary/GLOSSARY.md` when the first term is resolved.
- In a repository with a map, create the root `docs/glossary/GLOSSARY.md` for the first term
  with system scope.
- When you create `GLOSSARY-MAP.md`: move each term to the glossary of its bounded context, and
  keep the terms with system scope in the root file. If `CLAUDE.md` links `GLOSSARY.md`, link
  the map instead.
- With several bounded contexts, find the bounded context of the current topic. If it is not
  clear, ask the user.

Start a `GLOSSARY.md` from [`references/glossary-template.md`](references/glossary-template.md),
and a `GLOSSARY-MAP.md` from
[`references/glossary-map-template.md`](references/glossary-map-template.md).

## Entry rules

- One canonical term for each concept. List its other words under `_Avoid_`. An `_Avoid_` word
  stays on its one list, and is never a term. Give a new concept another term.
- One or two sentences for each definition. Tell what the term is, not what it does.
- In a definition, make each other glossary term bold: `**Order**`. Let the sentence tell how
  the two terms relate.
- Only terms of this domain. No general programming concepts, for example timeouts, error
  types, or utility patterns, also when the project uses them often.
- No implementation details, for example a library, an API, a class, or a file format.
- If terms form natural groups, put each group under a subheading. If not, use one flat list.
- Never cite specs, plans, untracked files, or ADRs.

## Common mistakes

| Mistake | Fix |
|---|---|
| Use an `_Avoid_` term without comment | Flag the term and name the glossary term. |
| Implementation detail in a definition | Remove the detail. |
| Define what a term does | Define what the term is. |
| Collect glossary changes for the end of the session | Update `GLOSSARY.md` when the term is resolved. |
