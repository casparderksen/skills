---
name: user-docs
description: >
  Rules for the published user documentation in docs/user/. Use when you write or edit published
  user documentation: a docs site, a tutorial, a how-to guide, a reference page, or a concepts
  page. Use when you document configuration, a feature, or a known limitation for users. Use
  when you work in docs/user/ or with MkDocs. Use when a project has no user docs, and the user
  asks to draft, extract, set up, or reverse-engineer them.
---

# User docs

Write in the style of the Google Developer Documentation Style Guide. Never cite specs, plans,
or untracked files.

## Modes

- **`change`**: write or change user docs. Follow this file.
- **`setup`**: no `docs/user/` yet. Follow [`references/setup.md`](references/setup.md).

## Location

The source is in `docs/user/`.

## One Diátaxis type per page

Each page has exactly one type. The section decides the type.

| Section | Type |
|---|---|
| Getting started | Tutorial |
| Concepts | Explanation |
| How-to guides | How-to |
| Reference | Reference |
| Operations (optional) | How-to for operators |
| Comparison (optional) | Explanation |

A how-to page gives the steps for one task. Put background in a Concepts page. Put settings
tables in a Reference page. Link to these pages.

## Page rules

- Make each page self-contained. Do not link into the repository. If the reader needs a reason,
  explain the reason on the page.
- State each fact once. Link to it from other pages.
- Do not number headings.
- Make the link text tell what the target is about. Never use a bare file name as link text.
- Define or link a glossary term at its first use.
- Do not use forward references. In Getting started, introduce each concept before you use it.
- Write only steps that the code, the configuration, or the user confirms. Ask the user for the
  rest.
- Take snippets from real code. Compile each snippet against the current API, or copy it from a
  test.
- Keep the docs consistent with the requirements and the code. Fix the docs without asking.
- When the code and the requirements disagree, ask the user. Until the user answers, document
  what the requirements say. Add no marker to the page. Report the conflict in your answer, with
  the code value and the requirement value.
- If a request fits the rules when you split it over pages, split it, and link the pages. If the
  user explicitly asks for something these rules forbid, follow the user and say which rule you
  broke.
- Put a known limitation on the page of the feature.
- Generate reference pages from code metadata, if the tools allow it.
- After a behavior change, update the page only after the requirement change is applied.

## Toolchain

MkDocs is the default. For its configuration, read
[`references/mkdocs.md`](references/mkdocs.md). The rules above apply to any toolchain.

## Common mistakes

| Mistake | Fix |
|---|---|
| Page in `docs/how-to/` or `docs/` | Put the page in `docs/user/<section>/`. |
| How-to page with a settings table and background | Keep only the steps. Link to the Reference and Concepts pages. |
| Link to an ADR, a source file, or `REQUIREMENTS.md` | Remove the link. Write what the reader needs on the page. |
| Snippet written from memory | Copy the snippet from a test, or compile it against the current API. |
| "See [retry.md](retry.md)" | "See [how retries back off](retry.md)" |
