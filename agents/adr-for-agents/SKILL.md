---
name: adr-for-agents
description: >
  Write, review, or compress ADRs intended to be read by AI agents — minimal, decision-focused,
  no extended rationale. Use when the audience is an agent that needs to load the decision as
  context, not a human reading for understanding. Trigger when the user says "write an ADR for
  the agents", "add this to docs/adr for context loading", "review/audit/tighten the ADRs", or
  when another skill (e.g. refactor-claude-md) needs to persist a decision. Do NOT use when the
  user wants a human-readable ADR — use adr-writer for that.
---

# ADR Writer (for agents)

ADRs written by agents are consumed by agents. Keep each one short: the decision, plus at most
one clause of *why*. Extended rationale pollutes the context window of every agent that loads it —
the point of the record is *that* a decision holds and what it is, not to re-argue it.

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
- **Rejected alternatives when the rejection is non-obvious.** Picked REST over GraphQL for subtle reasons? Record it as a clause, or someone re-proposes GraphQL in six months.

---

## Output style

Terse and direct. Aim for ≤3 sentences, ~60 words — a working budget, not a hard cap. The moment
you reach for a *section* (`## Considered options`, a paragraph of history, bulleted rationale),
stop: either cut it, or you're recording more than one decision and should split the file.

The *why* is at most one embedded clause (`… since contexts isolate by ownership`), never a
justificatory paragraph. Prefer stating the decision so clearly that no clause is needed.

```markdown
# Table Names Are Not Bounded-Context Prefixed

Table names carry no bounded-context prefix (`Order` → `orders`) since contexts
isolate by ownership, not naming. Cross-context clashes use `@Sql(table="…")`.
```

Leave out of the body — these bloat the record and go stale: lineage prose ("Supersedes
ADR-0004"; supersession belongs in Status frontmatter), cross-ADR reference chains the reader must
traverse, history ("previously we did X"), and rationale beyond the one clause.

**One decision per file.** If you're writing "and also…", write separate ADRs. Small
single-decision records load, reference, and supersede independently.

---

## Auditing existing ADRs

Read each file and flag: over the length budget or carrying `##` sub-sections; lineage prose or
reference chains (grep `Supersede|Amends|Refines|Replaces|ADR 0`); rationale beyond one clause;
multiple decisions in one file. Report grouped by smell before rewriting, so the user can steer.
When splitting, give each new decision the next free number and re-slug if the title no longer fits.

---

## Format

ADRs live in `docs/adr/` as `0001-slug.md`. Scan for the highest number and increment. Create the
directory lazily — only when writing the first ADR.

```markdown
# {Short title of the decision}

{1–3 sentences: the decision, plus at most one clause of why.}
```

Optional, and most ADRs need none of them:

- **Status** frontmatter `(proposed | accepted | deprecated | superseded by ADR-NNNN)` — the right home for supersession
- **Considered Options** — only when a rejected alternative is likely to be re-proposed; one line
- **Consequences** — only when a non-obvious downstream effect needs calling out
