---
name: code-of-conduct
description: >
  Sets up CODE_OF_CONDUCT.md with the Contributor Covenant 3.0, and reviews an existing code of
  conduct. Use when the user asks to add, set up, update, upgrade, or review a code of conduct.
  Use when you write or edit CODE_OF_CONDUCT.md. Use when you prepare a repository for open
  source contributors, for example with community health files, and it has no code of conduct.
---

# Code of conduct

`CODE_OF_CONDUCT.md` tells all people in the project how to behave, how to report a violation,
and how moderators repair harm. It is an agreement of the community: a changed word changes the
agreement.

- Copy the text from `assets/contributor-covenant-3.0.md` with a command, for example `cp`. Do
  not write or reword it from memory.
- Change only the two `[NOTE: ...]` placeholders, unless the user asks for more.
- Keep the Attribution section. The license (CC BY-SA 4.0) requires it.
- Get the reporting contact from the user. Do not invent it. Do not take it from git or the code
  without confirmation.

## Set up

If the user did not ask for a code of conduct, propose one and wait for approval.

1. Look for a code of conduct in the root, `.github/`, and `docs/`. Match the file name in any
   case. If one exists, [review](#review) it instead.
2. Get a private contact, for example an email address, alias, or contact form. If the user gave
   one, do not ask again. An issue tracker, discussion, or public chat is not private: a
   reporter can need privacy from the person that they report. If the user has no contact,
   stop. Do not write a file with a placeholder.
3. Keep the enforcement ladder, unless the user gave the project's own enforcement process. Do
   not wait for an answer about it. In the reply, tell the user that they can replace the ladder.
4. Copy the asset to `CODE_OF_CONDUCT.md` in the root. For an upgrade, copy it over the old file,
   in its location.
5. Replace `**[NOTE: describe your means of reporting here.]**` with the contact, for example
   `email [conduct@example.org](mailto:conduct@example.org).`
6. Remove the `**[NOTE: ...]**` paragraph in "Addressing and Repairing Harm". If the project has
   its own process, replace the ladder with it.
7. Make sure that `grep -n '\[NOTE' CODE_OF_CONDUCT.md` finds nothing.
8. Link to the file from `CONTRIBUTING.md` in one sentence, for example "This project follows a
   [code of conduct](CODE_OF_CONDUCT.md)." Use the path of the file, for example
   `.github/CODE_OF_CONDUCT.md` after an upgrade in `.github/`. Do not restate its rules. If `CONTRIBUTING.md` does
   not exist, do not create it. Tell the user.

## Review

Report the findings first. Change the file only after the user approves.

| Problem | Sign | Fix |
|---|---|---|
| Unfilled placeholder | `[NOTE:`, `[INSERT CONTACT METHOD]`, `[INSERT EMAIL ADDRESS]`, or other text in square brackets that instructs the maintainer | Ask the user for the value. |
| Bad contact | No contact; an issue tracker, discussion, or public chat; `example.com`, `example.org`, or a name that is clearly not real | Ask the user for a real, private contact. |
| Old version | The title or Attribution names Contributor Covenant 1.4, 2.0, or 2.1 | Propose 3.0. To upgrade, do the setup steps. Keep the old contact and the old location. |
| Changed text | A 3.0 file differs from the asset (`diff`). The contact and the removed `[NOTE]` paragraph in "Addressing and Repairing Harm" are not changes. | Report each change. Ask if it is intentional. If the user keeps a change, replace "Contributor Covenant 3.0" in the title with the name of the project, for example "Lumen Code of Conduct". |
| Attribution removed | The Attribution section is missing, or a 3.0 file has no license link | Restore it from the asset. |
| More than one copy | Copies in more than one of the root, `.github/`, and `docs/` | Ask the user which copy to keep. |
| No link, or rules restated | `CONTRIBUTING.md` does not link to the file, or repeats its rules | Link in one sentence. Remove the restated rules. |

For another code of conduct, for example the Citizen Code of Conduct, check only the
placeholders, the contact, the copies, and the link. Do not propose the Contributor Covenant,
unless the user asks.
