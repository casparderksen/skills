---
name: product-vision
description: >
  Writes and updates the product vision in VISION.md with a guided interview of the product
  owner: vision sentence, problem, users, goals, non-goals, ranked quality goals, and context.
  Use only when the project has a VISION.md, or when the user asks for a product vision. Use
  when the user wants to write, change, or review the vision, the product goals, the non-goals,
  the target users, or the product scope. Use when a project has no VISION.md, and the user asks
  to draft or set up a product vision. Do NOT use for the requirements of one feature, a
  roadmap, or marketing copy.
---

# Product vision

`VISION.md` at the repository root is one page: why the product exists, for whom, and where it
stops. The product owner decides the content. You interview the product owner. People read the
vision. Agents read it only to draft or change requirements. Only the product owner changes it.

## Modes

- **`change`**: change, complete, or review `VISION.md`. Follow this file.
- **`setup`**: the project has no `VISION.md`. Follow [`references/setup.md`](references/setup.md).

## Sections

Start from [`references/vision-template.md`](references/vision-template.md). Keep this order.
Leave out each section that the product owner did not answer. Mode `change` can add it later.

| Section | Content |
|---|---|
| Title and vision sentence | One sentence: the future that the product makes for its users. |
| `## Problem` | Two to four sentences: the problem, who has it, and why it matters. |
| `## Users` | One line for each user group (people who use the product for the same need): who they are, and what they need. |
| `## Goals` | One line for each outcome. Add a target (number and date) only if the product owner gives one. |
| `## Non-goals` | One line for each thing that the product does not do, even when users ask for it. Add the reason if the product owner gives one. |
| `## Quality goals` | Numbered, most important first, five at most. Each names one ISO/IEC 25010:2023 characteristic, and what it means for this product. |
| `## Context` | One line for each external system: its name, and what the product exchanges with it. |

- Write 500 words at most.
- Write in the style of the Google Developer Documentation Style Guide. Write concrete facts:
  who does what, and how much. Do not write marketing words.
- If the project has a `GLOSSARY.md`, use its terms.
- Never cite specs, plans, untracked files, or ADRs.

## Interview rules

These rules apply in both modes.

- Ask one question in each message. Give your proposal and its source. Ask the product owner to
  confirm or correct it: "The README says the product is for platform teams [source: README].
  Is that the main user group?"
- Never invent content or targets. If the product owner has no answer, go to the next section.
- **Goals:** for each goal, ask once for a number and a date. If there is none, keep the goal
  without a target. Never propose a number.
- **Non-goals:** ask for at least one. Propose candidates: features that similar products often
  have, and requests that the product owner rejected.
- **Quality goals:** the product owner ranks them. If the answer is "all are important", ask
  which one wins when the first two conflict, with an example: "A faster release, or a security
  review before each release?" If the product owner does not rank, leave out the section.
- Check the draft against the common mistakes. Show the draft. Write it only after the product
  owner approves it.

## Mode `change`

1. Read `VISION.md`. Ask the product owner what changed. For a review, report each finding
   against the common mistakes first.
2. Interview only the sections that the change affects, and the missing sections that the
   product owner wants to add.
3. Show the diff. Write it only after the product owner approves it.
4. A new or changed non-goal can limit how the product is built or run, for example hosting,
   data location, or platform. If no system constraint in `REQUIREMENTS.md` covers it, propose
   one EARS statement. Do not write it, and do not give it an id or a marker.

## Common mistakes

| Mistake | Fix |
|---|---|
| Roadmap: phases, releases, dates of features | Keep the outcome. The plan goes in the roadmap or the issue tracker. |
| Feature list | Write the need of the user group. Features go in `README.md`. |
| Mission of the company | Write the future for the users of this product. |
| `shall` statement, requirement id, or system constraint | Remove it. It belongs in `REQUIREMENTS.md`. |
| Definition of a term, or a decision with its alternatives | Move it to `GLOSSARY.md` or an ADR. |
| Content or target that the product owner did not give | Remove it. Ask the product owner. |
| Placeholder or `TODO` | Leave out the section. |
| Quality goals not ranked, or more than five | Ask the product owner to rank them. Keep five at most. |
| Personas, or stakeholders who do not use the product | Write one line for each user group. |
| External system without what the product exchanges with it | Add the exchange. |
| Marketing words: "seamless", "best-in-class", "revolutionary" | Replace each claim with a fact that a reader can check: who does what, and how much. "Seamlessly empowers clinics" becomes "Managers plan a week in 30 minutes". Ask the product owner for the fact. |
| Change to `VISION.md` to fit a spec or a requirement | Stop. Tell the user that the change conflicts with the vision. |
