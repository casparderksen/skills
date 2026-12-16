---
name: adr-for-agents
description: >
  Use when writing, reviewing, auditing, or compressing ADRs that AI agents load as context.
  Trigger when the user says "write an ADR for the agents", "add this to docs/adr for context
  loading", "review/audit/tighten the ADRs", or when another skill (e.g. refactor-claude-md)
  needs to persist a decision. Do NOT use when the user wants a human-readable ADR — use
  adr-writer for that.
---

# ADR Writer (for agents)

ADRs written by agents are consumed by agents. Keep each one short: the decision, a brief
rationale, and the options that lost. Rationale and options are there so the *why* is never
forgotten; anything beyond them pollutes the context window of every agent that loads the record.

---

## When to write an ADR

All three must be true:

1. **Hard to reverse** — changing course later carries meaningful cost
2. **Surprising without context** — a future reader would wonder "why on earth did they do it this way?"
3. **Real trade-off** — genuine alternatives existed and one was chosen for specific reasons

If any criterion is missing, skip it. Easy reversals don't need records. Obvious choices don't need justification. The inevitable path doesn't need an ADR.

### What qualifies

- **Architectural shape.** "We're using a monorepo." "The write model is event-sourced, the read model is projected into Postgres."
- **Integration patterns between contexts.** "Ordering and Billing communicate via domain events, not synchronous HTTP."
- **Technology choices that carry lock-in.** Database, message bus, auth provider, deployment target. Not every library — just the ones that would take a quarter to swap out.
- **Boundary and scope decisions.** "Customer data is owned by the Customer context; other contexts reference it by ID only."
- **Deliberate deviations from the obvious path.** "We're using manual SQL instead of an ORM because X." Anything where a reasonable reader would assume the opposite.
- **Constraints not visible in the code.** "We can't use AWS because of compliance requirements." "Response times must be under 200ms because of the partner API contract."
- **Rejected alternatives when the rejection is non-obvious.** Picked REST over GraphQL for subtle reasons? Record it under Options considered, or someone re-proposes GraphQL in six months.

---

## Output style

Terse and direct. 120 words max per ADR. Every ADR has exactly these parts, in this order
(see Format):

1. **Decision** — 1–3 sentences under the title: what holds.
2. **`## Rationale`** — 1–2 sentences: the forces that decided it (constraint, failure, cost).
3. **`## Options considered`** — one bullet per rejected option: `- {Option} — {why it lost}`.
   If the user named no alternative, list the obvious one the decision rules out.

Every statement traces to what the user said or the code shows. Keep the user's strength of
wording: "bit us twice" stays "caused bugs twice", not "two production incidents". If no reason
for a rejected option was given, write the reason the user gave for the decision.

```markdown
# Data Access Uses jOOQ, Not JPA/Hibernate

Write data access as explicit SQL with jOOQ. Do not introduce JPA or Hibernate.

## Rationale

Hibernate lazy loading caused bugs twice; with jOOQ every query is visible where it runs.

## Options considered

- JPA/Hibernate — implicit lazy loading caused bugs twice.
```

Leave out — these bloat the record and go stale: frontmatter (git records when an ADR was added
and changed), lineage prose ("Supersedes ADR-0004"), cross-ADR reference chains the reader must
traverse, and history ("previously we did X") — a replaced approach goes under Options considered.

**One decision per file.** If you're writing "and also…", write separate ADRs. Small
single-decision records load, reference, and change independently.

**Changing a decision: rewrite its ADR in place.** Keep the number; replace decision, rationale,
and options (re-slug with `git mv` if the title no longer fits). Git holds the old version. If only
part of a multi-decision ADR changes, split it first, then rewrite the part that changed.

---

## Auditing existing ADRs

Read each file and flag: over 120 words; Rationale over 2 sentences; missing `## Rationale` or `## Options considered`;
`##` sections other than those and `## Consequences`; frontmatter; lineage prose or reference
chains (grep `Supersede|Amends|Refines|Replaces|ADR 0`); multiple decisions in one file. Report grouped by smell before rewriting, so the user can steer.
When splitting, give each new decision the next free number and re-slug if the title no longer fits.

---

## Format

ADRs live in `docs/adr/` as `0001-slug.md`. Scan for the highest number and increment. Create the
directory lazily — only when writing the first ADR.

```markdown
# {Short title of the decision}

{REQUIRED. 1–3 sentences: the decision.}

## Rationale

{REQUIRED. 1–2 sentences: why.}

## Options considered

- {REQUIRED, ≥1. Rejected option} — {why it lost}

## Consequences

{OPTIONAL. 1 sentence: a non-obvious downstream effect. Omit the section otherwise.}
```

No frontmatter.
