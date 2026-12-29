# Mode `setup`

Draft the first glossary of an existing project, in the format of [`SKILL.md`](../SKILL.md).
Read it first. It gives the file structure and the entry rules.

The existing code and docs can use one word for two concepts, or two words for one concept. A
term that only one source uses can be a mistake. Thus each term names its sources, and the user
confirms each step.

## Steps

Do the steps in this order. If a step tells you to stop, stop and wait for the user.

1. **Read the sources.**
   - `README.md` files and user docs.
   - `REQUIREMENTS.md` files, if they exist.
   - The names in the public interface of the code: modules, packages, types, and operations.
   - Old specs and plans. Read them as history. Check each term against the code and the docs.
2. **Propose the bounded contexts and the map.** List each bounded context with its module. If
   there are several bounded contexts, show the `GLOSSARY-MAP.md` that you propose. **Stop.
   Write no term until the user confirms the bounded contexts and the map.**
3. **Draft one bounded context at a time.** Write the entries. After each entry, show its
   sources in the draft: `[source: README]`, `[source: code Order]`,
   `[source: requirements F1.2]`.
   - If sources use different words for one concept, propose one canonical term. List the other
     words under `_Avoid_`. Ask the user which term is correct. Do not choose.
   - If sources use one word for two concepts, ask the user to name each concept.
   - Flag each term that only one source uses: `[one source: confirm]`.
   - Propose the terms with one meaning in all bounded contexts for the system glossary.
   - **Stop. Wait for the user to confirm the entries of the bounded context.**
4. **Write each `GLOSSARY.md`** in the folder that **File structure** in
   [`SKILL.md`](../SKILL.md) gives, with the confirmed entries. Start from
   [`glossary-template.md`](glossary-template.md). Remove the source notes. If there are several
   bounded contexts, write `GLOSSARY-MAP.md` from
   [`glossary-map-template.md`](glossary-map-template.md).

## Limits

- Do not rename code. Do not change docs or requirements. A rename is a later change.
- Write only terms of the domain. The entry rules of `SKILL.md` apply.

## Report

End with one list for each item:

- Terms that only one source uses, and the user's answer for each.
- Concepts with several words, and the canonical term for each.
- Names in the code, docs, or requirements that use an `_Avoid_` term.

## Common mistakes

| Mistake | Fix |
|---|---|
| Draft terms before the user confirms the bounded contexts | Propose the bounded contexts first. Stop. |
| Term without a source | Name the source after each entry. |
| Choose between two words for one concept without asking | Propose a canonical term and ask the user. |
| Rename code or edit docs to match the glossary | Report the names. Do not change them. |
| Add general programming concepts | Write only terms of the domain. |
