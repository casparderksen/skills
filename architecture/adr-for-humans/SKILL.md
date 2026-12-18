---
name: adr-for-humans
description: >
  Write a structured, human-readable ADR from a conversation with the user. Use on direct user
  requests: "write this up as an ADR", "capture this decision", "create an ADR", "document
  this", "let's record this", or "should we write this up?". Use on each request to summarize or
  save the outcome of an architecture, design, or technology discussion. If you are not sure,
  use this skill. It is better to offer and let the user decline than to miss a real decision.
  Do NOT use when the audience of the ADR is agents. Use adr-for-agents for that.
---

# ADR for humans

Write the outcome of a conversation as an architecture decision record (ADR), from the template
of this skill.

## Workflow

### Step 0: Check for decision content

First, examine the conversation for signs of a decision: a question that was resolved, options
that were compared, or a choice that was made. If there is no decision, stop and say:

> "I don't see a decision discussed yet. Describe the decision you want to record, and I'll
> write the ADR."

Do not go to Step 1 until there is content to extract.

### Step 1: Extract decision content from the conversation

Read the conversation history. Find the elements that are already present:

| Element | Where to look |
|---|---|
| **Decision topic** | The technology, architecture, or design question that the conversation resolved |
| **Context & problem** | The requirements, constraints, or conditions that made the decision necessary |
| **Decision drivers** | The explicit or implicit criteria for the evaluation, for example cost, team skill, standards, or performance |
| **Considered Options** | All alternatives that the conversation discussed, also briefly or informally |
| **Chosen option** | The selected option, and the reasons for it |
| **Positive consequences** | The benefits, improvements, or new capabilities that the decision gives |
| **Negative consequences** | The trade-offs, costs, risks, or obligations that the decision adds |
| **Constraints** | The hard rules that the implementation must obey |
| **References** | The standards, tools, articles, or documents that the conversation cited |

Record the gaps: elements that are missing, vague, or incomplete. Step 2 closes these gaps.

### Step 2: Interview the user to make the decision clear

Before you write, get a clear basis for the ADR. At the end of this step, these goals are met:

- **Problem**: the problem is clear. You know which question the decision answers, and why it is
  important.
- **Drivers**: there are 2–4 different criteria for the decision, each with a name.
- **Options**: there are 2–4 concrete alternatives, including the chosen option.
- **Constraints**: you know all the hard rules.

If a goal is not possible, for example because the constraints are not known yet, write "not yet
identified". Then continue. Do not stop.

#### Sub-step 2a: Find related decisions

Before you ask the user a question, search the existing ADRs in `docs/decisions/` and
`docs/adr/`. Keep the matches. During the
interview, show the relevant matches to the user as possible related decisions.

#### Sub-step 2b: Show what you have, then fill the gaps

First, show the user what you extracted from the conversation, also if it is not complete. The
user can then correct concrete content, not an empty page.

Then work on the gaps. For each gap:

1. **Open gaps** (for example, "which problem caused this?"): ask one specific question. Do not
   ask several open questions at the same time.

2. **Gaps with a list of answers** (drivers, options, constraints): show a list of candidates
   from domain knowledge and common practice for this type of decision. Tell the user that these
   are candidates. Ask the user which candidates apply, which to remove, and what to add. Facts
   about the project (context, history, existing constraints) must come from the user. Do not
   treat a candidate as confirmed until the user answers.

3. **Related decisions**: show the ADRs from 2a that seem relevant. Ask the user to confirm
   which ADRs are related.

Continue until all four goals are met, or the user agrees that they are not known. The user owns
the decision. If the user is not sure about a point, help the user to think it through. Do not
decide for the user.

### Step 3: Find the ADR number

Save human ADRs in `docs/decisions/`. Find the highest number in that folder, and add one. Start
at `0001`.

Confirm with one question: "I'll save this as ADR-0005 in `docs/decisions/` — correct?"

The default status is `Proposed`. Change the status only if the user tells you to.

### Step 4: Fill in the template

Load [`references/adr-template.md`](references/adr-template.md) from the directory of this skill.
Fill in each section. Replace each `{placeholder}` with content from the conversation. Obey these
rules:

- **Management summary**: write 2–4 sentences without technical terms. Tell *what was decided*
  and *why it is important*. Do not use acronyms or implementation details. This section is for
  stakeholders who are not engineers.
- **Context**: summarize the situation and the requirements as bullet points. Then write the
  central question as a plain sentence.
- **Decision Drivers**: extract the drivers. Give each driver a name and one sentence that tells
  why it is important. Find the drivers in the conversation, also if the user did not name them.
- **Considered Options**: list all options from the conversation. Mark the chosen option with
  *(chosen)*.
- **Decision Outcome**: state the chosen option. Then tell in 1–3 paragraphs why it was chosen
  and how it satisfies the drivers.
- **Positive / Negative Consequences**: use the exact bullet format from the template. Be
  concrete and specific. Do not write general statements, for example "improves quality".
- **Pros and Cons per Option**: include each option. Mark the heading of the chosen option with
  *(chosen)*. Each option has at least one "Good, because" bullet and one "Bad, because" bullet.
- **Architecture Summary**: if the conversation described a diagram or a structure, draw it as
  ASCII art in a code block. If not, write a short summary in text, without a code block.
- **Key Constraints**: give each constraint a number and a bold label. Tell what is required and
  what is prohibited. Include only the constraints that the conversation explicitly set.
- **Related Decisions**: link to the other ADRs that the conversation mentioned. If you do not
  know a number, use `ADR-XXXX`.
- **References**: list the standards, tools, and documents that the conversation mentioned. If
  you know a URL, use Markdown link syntax.

### Step 5: Review with the user

Ask the user: "Would you like to review this section-by-section (default) or see the whole
document at once?"

- **Section-by-section** (default): show each section in the order of the template. Wait for
  feedback. Apply the changes. Then go to the next section. After the user approves a section,
  do not change it again, unless the user asks.
- **Whole document**: show the full draft. Get all feedback in one round. Apply all changes.
  Confirm the result.

### Step 6: Output the ADR

Check that each section has content, no placeholder remains, and each rule of Step 4 holds.

Show the complete ADR as a Markdown code block in the chat. Then save it to `docs/decisions/`
as `ADR-{number}-{kebab-case-title}.md`, for example
`ADR-0001-bi-temporal-fact-storage.md`.
