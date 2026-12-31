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

### Documentation

- [living-docs](documentation/living-docs/SKILL.md) — Keeps documentation, requirements, glossary, and ADRs up to date as trustworthy context, found by progressive disclosure. Provides guidelines to give each fact a single home. Ends every spec with a documentation delta. The first rule in a project's `CLAUDE.md` is "Follow the `living-docs` skill." A `setup` mode reverse-engineers the docs of an existing project with the user, in order from vision to `CLAUDE.md`, and moves old docs to their homes. A `setup-claude-md` mode writes or slims down `CLAUDE.md` alone. The skills that `living-docs` routes to also work standalone.
- [product-vision](documentation/product-vision/SKILL.md) — Writes the product vision in `VISION.md` with a guided interview of the product owner: vision sentence, problem, users, goals, non-goals, ranked quality goals, and external systems, on one page for people. Agents read it only when they draft requirements, and stop when new behavior conflicts with a non-goal. Based on Roman Pichler's [Product Vision Board](https://www.romanpichler.com/tools/product-vision-board/), with the quality goals and the context of [arc42](https://arc42.org/).
- [requirements](documentation/requirements/SKILL.md) — EARS requirements with stable ids in a `REQUIREMENTS.md` per component, in `docs/requirements/` next to the code, test tags (`req:<id>`) for traceability, and a check script for local use and CI. Rule and state tables with one id per row keep complex conditions and state machines traceable. Numbered assumptions record what a component relies on but doesn't check. Requirements link a contract-first API file, such as OpenAPI, instead of restating it, and a rule set, such as a DMN model, for complex business rules. A component with more than 10 functional groups keeps each group in its own file, so agents load only the group they need. A `setup` mode drafts the first requirements of an existing project from its code, tests and docs, with the user confirming each step. Inspired by Adam Bien's [SBCE](https://sbce.dev), but language-agnostic.
- [glossary](documentation/glossary/SKILL.md) — Finds and defines the concepts of the domain in `GLOSSARY.md`, in `docs/glossary/`, with a system glossary for terms shared by all bounded contexts, and flags terms to avoid. A `setup` mode drafts the first glossary of an existing project from its code, docs and requirements, with the user confirming each step. Based on Matt Pocock's [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) skill.
- [adr-for-agents](documentation/adr-for-agents/SKILL.md) — Writes minimal, outcome-focused ADRs intended to be loaded as agent context. A `setup` mode drafts the first ADRs from code, docs and git history, and asks for each reason. Based on Matt Pocock's [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) skill.
- [adr-for-humans](documentation/adr-for-humans/SKILL.md) — Formulates the outcome of a conversation into a structured, human-readable architecture decision record (ADR) using a standardized template.
- [readme-docs](documentation/readme-docs/SKILL.md) — Rules for documents read in the repository: root and module `README.md`, and `docs/internal/`. A `setup` mode drafts missing READMEs and topics from the code.
- [contributing-docs](documentation/contributing-docs/SKILL.md) — Rules for `CONTRIBUTING.md`: prerequisites, contribution workflow, release procedure, and project criteria. A `setup` mode drafts it from build and CI files.
- [user-docs](documentation/user-docs/SKILL.md) — Rules for published user documentation in `docs/user/`: one Diátaxis type per page, self-contained pages, snippets from real code, MkDocs by default. A `setup` mode drafts them from requirements, code and tests.
- [code-of-conduct](documentation/code-of-conduct/SKILL.md) — Sets up `CODE_OF_CONDUCT.md` from a bundled copy of the [Contributor Covenant 3.0](https://www.contributor-covenant.org/version/3/0/) (CC BY-SA 4.0), copied word for word, with a private reporting contact. Reviews an existing code of conduct for placeholders, the contact, the version, changed text, and the link from `CONTRIBUTING.md`.

### Architecture

- [software-design](architecture/software-design/SKILL.md) — Language-agnostic design quality rules for writing and reviewing code: cohesion and coupling, deep modules, SOLID, package principles, readability, testability, and security basics. Each rule names its source principle.
- [hex-architecture](architecture/hex-architecture/SKILL.md) — Rules for hexagonal (ports and adapters) architecture, clean architecture, and DDD: layers, ports, adapters, bounded contexts, aggregates, and domain events.
- [hex-architecture-review](architecture/hex-architecture-review/SKILL.md) — Full architecture review against the `hex-architecture` skill, the language skill, and the ADRs. Produces severity-ranked findings with module and package locations.

### Development

- [java](development/java/SKILL.md) — Modern Java idioms and conventions: records, sealed classes, pattern matching, null safety, streams, immutability, Checkstyle/PMD/SpotBugs compliance. Triggers on any Java code output.
- [java-code-quality-review](development/java-code-quality-review/SKILL.md) — Full design and code quality review of Java projects against the `software-design`, `java`, and `maven` skills, the ADRs, and the glossary. Produces severity-ranked findings with file locations.
- [maven](development/maven/SKILL.md) — Maven build conventions: dependency version management, plugin configuration, required plugins, Testcontainers image pinning, profiles. Triggers on `pom.xml` edits.
- [database-migrations](development/database-migrations/SKILL.md) — Flyway migrations and hand-written DDL: versions, expand-and-contract changes, names, column types, constraints, indexes, and the ORM schema setting, with dialect references for PostgreSQL, Oracle, SQL Server, and MySQL. Triggers on migration files, DDL, and schema configuration.
- [emfatic](development/emfatic/SKILL.md) — Write and review [Emfatic](https://eclipse.dev/emfatic/) models (`.emf`), the textual syntax of EMF Ecore: syntax, type resolution, containment and opposites, and the keys of the `Ecore`, `GenModel`, and `ExtendedMetaData` annotations. Includes a checker script (Python, no dependencies) for syntax errors and for mistakes that Emfatic does not report, such as an empty package or a type that does not resolve. A reference explains how to compile a model with the Emfatic 1.1.0 library in Java. Based on the Emfatic language reference and the sources of Emfatic 1.1.0 and EMF.

### Agent environment

- [sandbox](agent-environment/sandbox/SKILL.md) — How to reduce friction with the Claude Code Bash sandbox: downloads of Maven artifacts and Docker images, branch commands, and how to hand a command to the user. Keep the skill in sync with your Claude Code settings.
- [worktree](agent-environment/worktree/SKILL.md) — How to merge and clean up the branch of a Claude Code worktree session yourself, instead of handing the commands to the user: leave the worktree to merge into the base, fast-forward only, update the branch when the base moved, and remove a locked worktree. Works alone and alongside a workflow that chooses how to finish a branch.

### Recommended companions

These skills do not define a development process. Use them with spec-driven development (SDD)
and test-driven development (TDD):

- **SDD**: Use a framework that treats a spec as the history of one change, not as the source of
  truth. The documentation, the requirements, the glossary, and the ADRs are the source of
  truth for requirements, terms, and decisions. The code is the source of truth for behavior.
  Claude Code plan mode, [superpowers](https://github.com/obra/superpowers), and the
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

## Usage

The agent triggers a skill automatically when a task matches the description of the skill. Each
entry below lists these automatic triggers. The `adr-for-humans` skill and the review skills
never trigger automatically. Invoke them by name. A review skill holds no rules of its own: it
checks the code against the writing skills, for example `software-design` and `java`. These
writing skills trigger automatically when you write code, so their rules apply during coding,
without a review.

### Documentation

- `living-docs`: Triggers only in a project whose `CLAUDE.md` says "Follow the `living-docs`
  skill.", or when you invoke it by name. In such a project, it triggers automatically in these
  cases:
  - You write or apply a spec, design, plan, or change proposal.
  - You decide where a fact, rule, term, decision, or guideline belongs.
  - A spec disagrees with the requirements, the glossary, an ADR, or a README.
  - You add a standing rule or command for agents, or the `CLAUDE.md` is long.

  It has three modes:
  - `change`: The default mode. The agent keeps the docs up to date with each change.
  - `setup`: The agent reverse-engineers the docs of an existing project. It sorts old docs,
    such as an `ARCHITECTURE.md`, by home. Then it goes through vision, glossary, requirements,
    ADRs, user docs, READMEs, `CONTRIBUTING.md`, and `CLAUDE.md`. For each missing document, it
    asks you to start or skip, then runs the `setup` mode of that document's skill. It skips
    documents that exist. You can stop and continue later. At the end, it proposes to delete
    old docs whose content has a home. Ask the agent to set up or reverse-engineer living
    docs.
  - `setup-claude-md`: The agent drafts a `CLAUDE.md` from the repository and asks you about
    what it does not show, or moves each fact of an existing one to its home and rewrites it.
    It shows the draft before it writes. The agent copies the instructions that you add to
    [`assets/CLAUDE.template.md`](documentation/living-docs/assets/CLAUDE.template.md) into
    each root `CLAUDE.md`.
- `product-vision`: Triggers automatically only in a project with a `VISION.md`. There, it
  triggers when you write, change, or review the vision, the goals, the non-goals, the users,
  or the scope. The agent asks one question at a time, proposes an answer with its source, and
  never invents content. It shows the draft before it writes. It has two modes:
  - `change`: The default mode. The agent changes, completes, or reviews `VISION.md`. If a new
    non-goal limits how the product is built or run, the agent proposes a system constraint for
    `REQUIREMENTS.md`.
  - `setup`: The project has no `VISION.md`. The agent drafts the first vision in a guided
    interview, with proposals from the existing docs, and external systems from the code.
    This mode never starts automatically. Ask
    the agent to set up a product vision.
- `requirements`: Triggers automatically only in a project with a `REQUIREMENTS.md`, or whose
  `CLAUDE.md` says to follow `living-docs`. There, it triggers
  when you add, change, or remove behavior, edit a requirements file, tag tests with requirement
  ids, or check traceability. It has two modes:
  - `change`: The default mode. The agent updates the requirements and the test tags for a change
    of behavior.
  - `setup`: The project has no `REQUIREMENTS.md`. The agent drafts the first requirements
    from the code, tests, and docs. It stops for your confirmation of the components, and of
    the requirements of each component. This mode never starts automatically. Ask the agent to
    draft or set up the requirements.

  To run the traceability check yourself, run
  `python3 <skill directory>/scripts/check-requirements.py [<project root>]`. The project root
  defaults to the current directory. The exit code is non-zero when the check has a failing
  finding, for example a requirement without a test. To run the check in CI, see
  [CI integration](docs/internal/ci-integration.md).
- `glossary`: Triggers automatically only in a project with a `GLOSSARY.md`, or whose
  `CLAUDE.md` says to follow `living-docs`. There, it triggers
  when you discuss or name domain terms, edit a glossary file, or use a vague term or a term to
  avoid. It has two modes:
  - `change`: The default mode. The agent adds, changes, or removes terms.
  - `setup`: The project has no `GLOSSARY.md`. The agent drafts the first glossary from the
    code, docs, and requirements. It stops for your confirmation of the bounded contexts, and of
    the terms of each bounded context. This mode never starts automatically. Ask the agent to
    draft or set up the glossary.
- `adr-for-agents`: Triggers automatically when you write, review, audit, or compress ADRs that
  agents load as context, or when another skill records a decision. To audit, ask the agent to
  review the ADRs. It reports the problems before it rewrites a file. Its `setup` mode finds
  decisions in the code, docs, and git history, and asks you for each reason. It stops for
  your confirmation of the list, and of each ADR.
- `adr-for-humans`: Never triggers automatically. Invoke it to write up the outcome of an
  architecture, design, or technology discussion as an ADR.
- `readme-docs`: Triggers automatically when you write or edit a `README.md` or a document in
  `docs/internal/`. Its `setup` mode drafts missing READMEs from the code of each module, and
  proposes `docs/internal/` topics. It stops for your confirmation of the plan, and of each
  document.
- `contributing-docs`: Triggers automatically when you write or edit `CONTRIBUTING.md`, or
  document build commands, a release procedure, or a contribution workflow. Its `setup` mode
  drafts the file from build and CI files, and asks you about the workflow and each command
  that it cannot confirm.
- `user-docs`: Triggers automatically when you write or edit published user docs in
  `docs/user/`, or work with MkDocs. Its `setup` mode drafts the first user docs from
  requirements, code, and tests. It stops for your confirmation of the outline, and of each
  page.
- `code-of-conduct`: Triggers automatically when you add, set up, upgrade, or review a code of
  conduct, edit `CODE_OF_CONDUCT.md`, or prepare a repository for open source contributors. It
  has two modes:
  - Set up: The agent copies the Contributor Covenant 3.0 and fills in the reporting contact
    that you give. Without a private contact, it stops and writes nothing.
  - Review: The agent reports the problems of an existing code of conduct. It changes the file
    only after you approve.

### Architecture

- `software-design`: Triggers automatically when you design, write, refactor, or review code in
  any language.
- `hex-architecture`: Triggers automatically when you design, write, or review code in a project
  with hexagonal architecture, clean architecture, or DDD.
- `hex-architecture-review`: Never triggers automatically. Invoke it in the project root. It
  reviews the whole codebase, then asks if it must write the report to a file. Its rules come
  from `hex-architecture`, which applies automatically when you write code.

### Development

- `java`: Triggers automatically when you design, write, or review Java code, also in specs and
  examples.
- `java-code-quality-review`: Never triggers automatically. Invoke it in the root of a Maven or
  Gradle project. It reviews the whole codebase, then asks if it must write the report to a
  file. Its rules come from `software-design`, `java`, and `maven`, which apply automatically
  when you write code.
- `maven`: Triggers automatically when you edit a `pom.xml`.
- `database-migrations`: Triggers automatically when you write, change, or review a Flyway
  migration (`db/migration/V*.sql`), a `CREATE TABLE`, `ALTER TABLE`, or `CREATE INDEX`
  statement, or the Flyway or ORM schema configuration. It also triggers when a change to an
  entity or a record needs a new table, column, or constraint. The agent finds the production
  DBMS and applies its dialect rules for PostgreSQL, Oracle, SQL Server, or MySQL.
- `emfatic`: Triggers automatically when you write, read, or review a `.emf` file, design an
  Ecore metamodel, or debug an Ecore model that Emfatic generates. It has two modes: write
  and review. A review also debugs a model. It does not change the model unless you ask.

  To run the checker yourself, run
  `python3 <skill directory>/scripts/check-emfatic.py <file.emf | directory> ...`. The exit
  code is non-zero when the checker finds an error.

### Agent environment

- `sandbox`: Triggers automatically when a Bash command fails because of the sandbox, when a
  build reports a missing artifact or image, before a build that downloads dependencies or
  container images, before the agent gives you a command to run, and before the agent renames or
  deletes a git branch. The skill needs these entries in `sandbox.excludedCommands` of your
  Claude Code settings: `mvn dependency:get *`, `git branch -m *`, and `git branch -d *`.
  Maven outside the sandbox loads the project's `.mvn/jvm.config` file, which can run code. To
  approve each download yourself, add `Bash(mvn dependency:get *)` to `permissions.ask`. To
  keep sandboxed commands from writing that file, add `./.mvn` to
  `sandbox.filesystem.denyWrite`.
- `worktree`: Triggers automatically in a Claude Code worktree session when a git command fails
  because of the worktree guard or the sandbox, when the agent merges or cleans up the branch of
  the session, and before the agent gives you a git command. The skill needs these entries in
  `sandbox.excludedCommands` of your Claude Code settings: `git worktree remove *`,
  `git branch -m *`, and `git branch -d *`.

## AI disclosure

This project uses AI tools for research, coding, or documentation. The human author reviews each
release before publication. Snapshots between releases are reviewed by AI, and can change without
prior notice.
