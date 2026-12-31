# Folders Name Components, Without Map Files

The folder of each `REQUIREMENTS.md` or `GLOSSARY.md` gives the name of its component or bounded
context, and the requirements check finds the files in `docs/requirements/` folders. No map file
lists them, so that the skills stay small and a component needs no second file to change.
Projects with a `REQUIREMENTS-MAP.md` or `GLOSSARY-MAP.md` delete it: the check ignores it.

## Considered Options

- `REQUIREMENTS-MAP.md` and `GLOSSARY-MAP.md` list the components and bounded contexts — more
  rules, templates, and check code, and a second file to keep current.
- An `obsolete-map` finding until the map is deleted — keeps map code in the check for a
  migration only.
