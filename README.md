# Agentic engineering skills

My agent skills for engineering and architecture - no vibing.

Part of my automated Claude Code setup in [Dotfiles to automate Mac setup](https://github.com/casparderksen/dotfiles).
The script [install-claude-plugins.sh](https://github.com/casparderksen/dotfiles/blob/main/scripts/bin/install-claude-plugins.sh)
installs curated Claude Code plugins and skills, including the skills in this project.
The skills in this project can also be installed standalone.

## Quickstart

```sh
npx install skills@latest add casparderksen/skills
```

Or to install individual skills:

```sh
npx install skills@latest add casparderksen/skills --skill <skill> ...
```

## Overview

### Context engineering

- [living-docs](context-engineering/living-docs/SKILL.md) — Keeps documentation, requirements, glossary, and ADRs up to date as trustworthy context, found by progressive disclosure. Provides guidelines to give each fact a single home. Ends every spec with a documentation delta. The first rule in a project's `CLAUDE.md` is "Follow the `living-docs` skill."
- [claude-md](context-engineering/claude-md/SKILL.md) — Writes a first `CLAUDE.md` (`new`) or refactors an existing one (`refactor`) into a lean file of rules, commands and links, routing everything else by the routing table of the `living-docs` skill.

### Requirements engineering

- [requirements](requirements-engineering/requirements/SKILL.md) — EARS requirements with stable ids in a `REQUIREMENTS.md` per component, test tags (`req:<id>`) for traceability, and a check script for local use and CI. A `bootstrap` mode drafts the first requirements of an existing project from its code, tests and docs, with the user confirming each step. Inspired by Adam Bien's [SBCE](https://sbce.dev), but language-agnostic.
- [glossary](requirements-engineering/glossary/SKILL.md) — Finds and defines the concepts of the domain in `GLOSSARY.md`, and flags terms to avoid. Based on Matt Pocock's [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) skill.

### Architecture

- [adr-for-agents](architecture/adr-for-agents/SKILL.md) — Writes minimal, outcome-focused ADRs intended to be loaded as agent context. Based on Matt Pocock's [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) skill.
- [adr-for-humans](architecture/adr-for-humans/SKILL.md) — Formulates the outcome of a conversation into a structured, human-readable architecture decision record (ADR) using a standardized template.
- [software-design](architecture/software-design/SKILL.md) — Language-agnostic design quality rules for writing and reviewing code: cohesion and coupling, deep modules, SOLID, package principles, readability, testability, and security basics. Each rule names its source principle.
- [hex-architecture](architecture/hex-architecture/SKILL.md) — Rules for hexagonal (ports and adapters) architecture, clean architecture, and DDD: layers, ports, adapters, bounded contexts, aggregates, and domain events.
- [hex-architecture-review](architecture/hex-architecture-review/SKILL.md) — Full architecture review against the `hex-architecture` skill, the language skill, and the ADRs. Produces severity-ranked findings with module and package locations.

### Documentation

- [repo-docs](documentation/repo-docs/SKILL.md) — Rules for documents read in the repository: root and module `README.md`, `CONTRIBUTING.md`, and `docs/internal/`.
- [user-docs](documentation/user-docs/SKILL.md) — Rules for published user documentation in `docs/user/`: one Diátaxis type per page, self-contained pages, snippets from real code, MkDocs by default.

### Development

- [java](development/java/SKILL.md) — Modern Java idioms and conventions: records, sealed classes, pattern matching, null safety, streams, immutability, Checkstyle/PMD/SpotBugs compliance. Triggers on any Java code output.
- [java-code-quality-review](development/java-code-quality-review/SKILL.md) — Full design and code quality review of Java projects against the `software-design`, `java`, and `maven` skills, the ADRs, and the glossary. Produces severity-ranked findings with file locations.
- [maven](development/maven/SKILL.md) — Maven build conventions: dependency version management, plugin configuration, required plugins, Testcontainers image pinning, profiles. Triggers on `pom.xml` edits.

### Recommended companions

These skills do not define a development process. Use them with spec-driven development (SDD)
and test-driven development (TDD):

- **SDD**: Use a framework that treats a spec as the history of one change, not as the source of
  truth. The documentation, the requirements, the glossary, and the ADRs are the source of
  truth. Claude Code plan mode, [superpowers](https://github.com/obra/superpowers), and the
  [skills of Matt Pocock](https://github.com/mattpocock/skills), for example
  [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) and
  [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me), work
  this way. His
  [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs)
  and [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling)
  skills overlap with these skills. GitHub Spec Kit and OpenSpec keep the spec as the source of
  truth, so they don't work with these skills.
- **TDD**: Write a failing test before the code. For example, superpowers includes a TDD
  workflow.

## AI disclosure

This project uses artificial intelligence tools for research, coding, or documentation. All final content
was reviewed, edited, and validated by the human author before publication.
