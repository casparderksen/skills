---
name: adr-for-agents
description: >
  Writes short ADRs, one decision per file, that agents load as context, and audits them. Use
  when you write, review, audit, or compress ADRs that AI agents load as context. Use when
  the user says "write an ADR for the agents", "add this to docs/adr for context loading", or
  "review/audit/tighten the ADRs". Use when another skill, for example living-docs, must record a
  decision. Use when a project has no ADRs, and the user asks to draft, extract, set up, or
  reverse-engineer them. Do NOT use when the user wants a human-readable ADR. Use
  adr-for-humans for that.
---

# ADR for agents

Agents read the ADRs that agents write. Keep each ADR short: one paragraph with the context, the
decision, and why. More text fills the context window of each agent that loads the ADR.

## Modes

- **`change`**: write, change, or audit ADRs. Follow this file.
- **`setup`**: no ADRs yet. Follow [`references/setup.md`](references/setup.md).

## When to write an ADR

Write an ADR only if all three criteria are true:

1. **Hard to reverse.** A change of course later has a significant cost.
2. **Surprising without context.** A future reader asks "why did they do it this way?"
3. **Real trade-off.** There were real alternatives, and you chose one for specific reasons.

If one criterion is false, do not write an ADR. A decision that is easy to reverse needs no
record. An obvious choice needs no reason. The only possible path needs no ADR.

### What qualifies

- **Architectural shape**: "The repository is a monorepo." "The write model is event-sourced."
- **Integration between contexts**: "Ordering and Billing communicate through domain events, not
  through synchronous HTTP."
- **Technology with lock-in**: database, message bus, auth provider, deployment target. Not each
  library: only the choices that take a quarter to replace.
- **Boundaries and ownership**: "The Customer context owns customer data. Other contexts refer
  to it by id only."
- **Deviations from the obvious path**: "Data access uses manual SQL, not an ORM, because X."
- **Rejected alternatives whose reason is not obvious**: record them under Considered Options,
  so that nobody proposes them again in six months.

A requirement from outside, for example a response time, a regulation, or a platform, is not a
decision. If the project has a `REQUIREMENTS.md`, propose a statement for it in your reply. Do
not write it. Write an ADR only for a decision that the requirement causes, if the decision meets
the three criteria. The ADR can name the requirement as its reason.

## Output style

Write short and direct sentences. Write 120 words at most for each ADR. Under the title, write
one paragraph of 1–3 sentences: the context, the decision, and why. Add these sections only when
they add value:

- **`## Considered Options`**: only when the rejected options are worth remembering. Write one
  bullet for each rejected option: `- {Option} — {why it lost}`.
- **`## Consequences`**: only when an effect that is not obvious needs attention.

Each statement traces to what the user said or to what the code shows. Keep the strength of the
words of the user: "bit us twice" becomes "caused bugs twice", not "two production incidents". If
the user gave no reason for a rejected option, write the reason that the user gave for the
decision.

```markdown
# Event-Driven Architecture

Each service publishes domain events and consumes the events of other services. The services
must react to changes in real time and stay resilient under uneven traffic. Each service must
change without direct dependencies on other services.

## Considered Options

- Synchronous HTTP — an outage of one service stops each service that calls it.
```

Do not write these parts, because they make the ADR long and become out of date:

- Frontmatter. Git records when an ADR was added and changed.
- Lineage text, for example "Supersedes ADR-0004".
- Citations of other ADRs, specs, plans, or untracked files.
- History, for example "previously we did X". Put a replaced approach under Considered Options.

**One decision for each file.** If you write "and also…", write separate ADRs. Small ADRs with
one decision each load, get references, and change independently.

**To change a decision, rewrite its ADR in place.** Keep the number. Replace the paragraph and
the optional sections. If the title no longer fits, change the slug with `git mv`. Git keeps
the old version. If only one part of an ADR with several decisions changes, split the ADR first.
Then rewrite the part that changed.

## Auditing existing ADRs

Read each file. Flag these problems:

- More than 120 words.
- A paragraph under the title of more than 3 sentences.
- `##` sections other than `## Considered Options` and `## Consequences`.
- Frontmatter.
- Lineage text, or citations of other ADRs. Search with `grep -E 'Supersede|Amends|Refines|Replaces|ADR 0'`.
- More than one decision in one file.

Report the problems, grouped by type, before you rewrite. The user can then give directions.
When you split an ADR, give each new decision the next free number.

## Placement

- Put an ADR about one module in `<module>/docs/adr/`. In a repository with one module, use the
  root `docs/adr/`.
- Put an ADR about the system, or about more than one module, in the root `docs/adr/`.
- Numbers start at `0001` in each folder. Find the highest number in that folder, and add one.
- Create a folder only when you write its first ADR. Do not write a map or an index file.

## Format

The file name is `NNNN-slug.md`, in the folder that the placement rules select. The slug is the
title in kebab-case. You can shorten a long title.

Start each ADR from [`references/adr-template.md`](references/adr-template.md).
