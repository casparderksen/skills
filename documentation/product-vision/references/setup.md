# Mode `setup`

Draft the first `VISION.md` in a guided interview of the product owner. Read
[`SKILL.md`](../SKILL.md) first: it gives the sections, the interview rules, and the common
mistakes. The existing docs describe the product as it is, not as the product owner wants it.
Thus each proposal names its source, and the product owner confirms each section.

## Steps

If a step says stop, stop and wait for the product owner.

1. **Read the sources**, if the project has any: `README.md` files, user docs, `CLAUDE.md`,
   the `REQUIREMENTS.md` files, and the `GLOSSARY.md` files for the terms. Read old specs and
   plans as history. Do not use ADRs: they hold decisions, not the vision. For `## Context`
   only, read the code and configuration: HTTP clients and endpoints, SDK dependencies, and the
   names of settings and environment variables. Use names, not values. Do not read `.env` or
   other secret files. List only systems outside the product: its own database is not one.
   Code shows no intent: use it for no other section.
2. **Prepare a proposal for each section**, with its source: `[source: README]`,
   `[source: requirements system/C1.1]`, `[source: config application.yml]`. A section with no
   source has no proposal. Docs list features. Propose the outcome for the users, not the
   feature.
3. **Interview one section at a time**, in the order of `SKILL.md`. Give the proposal, or ask an
   open question if there is none. **Stop after each question.** If sources disagree, show both
   and ask. If the product owner has no answer, leave out the section.
4. **Check the draft** against the common mistakes. Fix each mistake.
5. **Show the full draft**, without source notes. **Stop. Write `VISION.md` only after the
   product owner approves it.** Start from [`vision-template.md`](vision-template.md).

Do not change other docs. Report what to change.

## Report

End with one list for each item:

- Sections that you left out. Mode `change` can add them.
- Disagreements between the sources and the product owner, and the answer for each.
- Facts in other docs that conflict with the vision, for example a feature in `README.md` that
  is now a non-goal.
- Non-goals that limit how the product is built or run, for example hosting, data location, or
  platform, and that no system constraint in `REQUIREMENTS.md` covers. Propose one EARS
  statement for each, for example "The system shall run on a server of the clinic." Do not
  write it, and do not give it an id or a marker.
- Text in the root `README.md` that repeats the vision. Propose a summary of one or two
  sentences, with a link to `VISION.md`.

## Common mistakes

| Mistake | Fix |
|---|---|
| Several questions in one message | Ask one question. Wait for the answer. |
| Proposal without a source | Name the source, or ask an open question. |
| Section filled from the sources without the product owner | Ask the product owner to confirm each section. |
| `VISION.md` written before approval | Show the draft. Stop. |
