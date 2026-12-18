# Agent skills

The skills of this repository, and the documents that agents and people read about them. A
skill defines its own terms. This glossary holds only the terms that no skill defines.

## Language

### Skills

**Skill**:
A folder in the Agent Skills format with a `SKILL.md` file. It gives an agent the rules or the
procedure for one kind of task.

**Trigger condition**:
A part of the description of a **skill** that tells the agent when to load the **skill**, or
when not to load it.

**Hard rule**:
A rule in a **skill** that the agent always obeys, written as a direct instruction.

**Writing skill**:
A **skill** that gives the rules to write code, for example `software-design`,
`hex-architecture`, or `java`.

**Language skill**:
A **writing skill** for one programming language, for example `java`.

**Review skill**:
A **skill** that defines only a review procedure. It reviews code against the **writing skills**
and the ADRs.

**Eval**:
A test prompt that an agent runs once with a **skill** and once without it. The difference
between the two outputs shows the effect of the **skill**.

### Documents

**Agent docs**:
The documents that agents read, for example **skills**, `CLAUDE.md`, `GLOSSARY.md`, and ADRs for
agents.
_Avoid_: documentation for agents, documents for agents, text for agents

**Human docs**:
The documents that people read, for example `README.md` and `CONTRIBUTING.md`.
_Avoid_: documentation for people, documents for humans, text for people
