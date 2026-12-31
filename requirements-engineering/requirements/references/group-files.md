# Group files

With more than 10 functional groups, put each functional group, also a new one, in a group file
next to `REQUIREMENTS.md`. A link line replaces the group in `REQUIREMENTS.md`:
`- [F2: Calculate elderly reduction](F2-elderly-reduction.md)`. All other sections stay.

- File name: `<group id>-<slug>.md`. The slug is the group title in kebab-case, shortened if long.
- Content: the group heading as title (`# F2: Calculate elderly reduction`), then its statements.
  Use the group file template in [`requirements-template.md`](requirements-template.md).
- Ids and tags do not change. Move all groups in one commit. If the count drops to 10 or fewer,
  keep the group files.
- Each rule for `REQUIREMENTS.md` in [`SKILL.md`](../SKILL.md) applies to its group files.
