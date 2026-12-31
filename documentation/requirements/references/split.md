# Split a component

To split one component into several, do these steps in one commit:

1. Move the statements to the `REQUIREMENTS.md` of each new component, where **Components and
   placement** in [`SKILL.md`](../SKILL.md) says. Keep their numbers.
2. Keep the system-scope statements in the root file, or delete it if there are none.
3. Add the prefix to each `req:` tag.
4. If `CLAUDE.md` links the moved `REQUIREMENTS.md`, link the `docs/requirements/` folders.
