#!/usr/bin/env python3
"""Check that every requirement has a tagged test, and that every tag names a requirement.

Run from the repository root: python3 check-requirements.py [root]
Exit code 0 when no failing finding, 1 otherwise. Python 3 standard library only.
"""
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    kind: str
    path: str
    line: int
    message: str


FAILING_KINDS = {
    "gap", "unknown-id", "malformed-id", "prefix-mismatch", "marker-and-tag",
    "duplicate-id", "invalid-component", "duplicate-component", "missing-group-file", "unreadable",
    "empty-scan",
}
# "verified-by" is reported so that marked statements stay visible; it never fails.

REQUIREMENTS_FILE = "REQUIREMENTS.md"
# Directories whose name starts with "." are skipped too: they hold tool state, installed skills, and worktrees.
SKIPPED_DIRS = {"target", "build", "dist", "node_modules", "coverage", "playwright-report", "test-results"}
REQUIREMENT_SECTIONS = {"## functional requirements", "## quality requirements", "## constraints"}

STATEMENT = re.compile(r"^- ([FQC]\d+\.\d+): ")
# A table row whose first cell is an id is a statement too: the lead-in sentence above the table and the row form it.
TABLE_ROW = re.compile(r"^\|\s*([FQC]\d+\.\d+)\s*\|")
# An indented, non-blank line that is not a list item or a heading continues the statement above it.
CONTINUATION = re.compile(r"^\s+(?![-*+]\s|\d+[.)]\s|#)\S")
MARKER = re.compile(r"_\(verified by: (?:inspection|analysis|demonstration)\)_")
COMPONENT_NAME = re.compile(r"^[a-z0-9-]+$")
# A link to a group file replaces a functional group: "- [F2: Calculate reduction](F2-reduction.md)".
GROUP_LINK = re.compile(r"^- \[F\d+: [^\]]*\]\(([^)]+)\)")
TAG = re.compile(r"req:([^\s\"'`)\]]+)")
VALID_TAG = re.compile(r"^(?:([a-z0-9-]+)/)?([FQC]\d+\.\d+)$")


@dataclass(frozen=True)
class _Requirement:
    path: str
    line: int
    marked: bool


def _read_lines(path: Path, relative: str, findings: list):
    """Return the lines of a UTF-8 file, or None after an "unreadable" finding."""
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except (UnicodeDecodeError, OSError) as error:
        findings.append(Finding("unreadable", relative, 0, f"cannot read as UTF-8: {error}"))
        return None


def _component_name(root: Path, path: Path):
    """Return the component name of a requirements file, or None outside docs/requirements.

    <owner>/docs/requirements/REQUIREMENTS.md: the name of <owner>; the repository root: "system".
    <owner>/docs/requirements/<component>/REQUIREMENTS.md: the name of <component>.
    """
    folder = path.parent
    if folder.name == "requirements" and folder.parent.name == "docs":
        owner = folder.parent.parent
        return "system" if owner == root else owner.name
    if folder.parent.name == "requirements" and folder.parent.parent.name == "docs":
        return folder.name
    return None


def _read_components(root: Path, findings: list) -> tuple:
    """Return (prefixed, {component name or None: requirements file path}).

    With one requirements file, ids have no prefix. With several, each id has the component name as prefix.
    """
    found = []
    for path in _walk(root):
        if path.name != REQUIREMENTS_FILE or not path.resolve().is_relative_to(root):
            continue
        name = _component_name(root, path)
        if name is not None:
            found.append((name, path))
    if len(found) <= 1:
        return False, {None: path for _, path in found}
    components = {}
    for name, path in found:
        relative = path.relative_to(root).as_posix()
        is_root_file = path.parent.parent.parent == root and path.parent.name == "requirements"
        if not COMPONENT_NAME.match(name) or (name == "system" and not is_root_file):
            findings.append(Finding("invalid-component", relative, 0, f"{name} is not a valid component name"))
        elif name in components:
            first = components[name].relative_to(root).as_posix()
            findings.append(Finding("duplicate-component", relative, 0, f"{name} is already the name of {first}"))
        else:
            components[name] = path
    return True, components


def _read_requirements(root: Path, components: dict, prefixed: bool, findings: list) -> dict:
    """Return {(component, id): _Requirement} for every statement line in a requirement section."""
    requirements = {}
    for component, path in components.items():
        relative = path.relative_to(root).as_posix()
        lines = _read_lines(path, relative, findings)
        if lines is None:
            continue
        before = len(requirements)
        section = None
        for number, text in enumerate(lines, start=1):
            if text.startswith("## "):
                section = text.rstrip().lower()
                continue
            link = GROUP_LINK.match(text)
            if section == "## functional requirements" and link:
                _read_group_file(root, path.parent / link.group(1), component, requirements, findings,
                                 (relative, number, link.group(1)))
                continue
            if section in REQUIREMENT_SECTIONS:
                _add_statement(component, lines, number, relative, requirements, findings)
        if prefixed and len(requirements) == before:
            findings.append(Finding("empty-scan", relative, 0, f"no requirements found in {component}"))
    return requirements


def _read_group_file(root: Path, target: Path, component, requirements: dict, findings: list, link: tuple):
    """Add the statements of a group file. The whole file is one functional group."""
    relative, number, text = link
    path = target.resolve()
    if not path.is_relative_to(root) or not path.is_file():
        findings.append(Finding("missing-group-file", relative, number, f"{text} does not exist in the repository"))
        return
    group_relative = path.relative_to(root).as_posix()
    lines = _read_lines(path, group_relative, findings)
    if lines is None:
        return
    for group_number in range(1, len(lines) + 1):
        _add_statement(component, lines, group_number, group_relative, requirements, findings)


def _add_statement(component, lines: list, number: int, relative: str, requirements: dict, findings: list):
    """Add the statement that starts on line number, if there is one."""
    text = lines[number - 1]
    statement = STATEMENT.match(text) or TABLE_ROW.match(text)
    if not statement:
        return
    key = (component, statement.group(1))
    if key in requirements:
        findings.append(Finding("duplicate-id", relative, number, f"{_label(key)} is already defined"))
        return
    statement_lines = [text]
    for continuation in lines[number:] if text.startswith("- ") else []:
        if not CONTINUATION.match(continuation):
            break
        statement_lines.append(continuation)
    requirements[key] = _Requirement(relative, number, bool(MARKER.search("\n".join(statement_lines))))


def _walk(root: Path):
    for directory, subdirectories, files in os.walk(root):
        subdirectories[:] = sorted(d for d in subdirectories if d not in SKIPPED_DIRS and not d.startswith("."))
        for name in sorted(files):
            yield Path(directory) / name


def _source_files(root: Path):
    return (path for path in _walk(root) if not path.name.endswith(".md"))


def _label(key: tuple) -> str:
    component, identifier = key
    return identifier if component is None else f"{component}/{identifier}"


def _scan(root: Path):
    """Return (number of files scanned, list of (path, line, token))."""
    scanned, tags = 0, []
    for path in _source_files(root):
        try:
            text = path.read_bytes().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        relative = path.relative_to(root).as_posix()
        for number, line in enumerate(text.splitlines(), start=1):
            for match in TAG.finditer(line):
                tags.append((relative, number, match.group(1)))
    return scanned, tags


def _check(root: Path) -> tuple:
    root = root.resolve()
    findings = []
    prefixed, components = _read_components(root, findings)
    requirements = _read_requirements(root, components, prefixed, findings)
    scanned, tags = _scan(root)
    if not requirements:
        findings.append(Finding("empty-scan", ".", 0, "no requirements found"))
    if scanned == 0:
        findings.append(Finding("empty-scan", ".", 0, "no source files scanned"))

    tagged = set()
    for path, number, token in tags:
        valid = VALID_TAG.match(token)
        if not valid:
            findings.append(Finding("malformed-id", path, number, f"req:{token} is not a requirement id"))
            continue
        component, identifier = valid.groups()
        if prefixed and component is None:
            findings.append(Finding("prefix-mismatch", path, number, f"req:{token} needs a component prefix"))
            continue
        if not prefixed and component is not None:
            findings.append(Finding("prefix-mismatch", path, number, f"req:{token} has a prefix but there is only one {REQUIREMENTS_FILE}"))
            continue
        key = (component, identifier)
        if key not in requirements:
            findings.append(Finding("unknown-id", path, number, f"req:{token} names no requirement"))
            continue
        tagged.add(key)

    for key, requirement in requirements.items():
        if requirement.marked and key in tagged:
            findings.append(Finding("marker-and-tag", requirement.path, requirement.line,
                                    f"{_label(key)} has a verification marker and a test tag"))
        elif requirement.marked:
            findings.append(Finding("verified-by", requirement.path, requirement.line,
                                    f"{_label(key)} is verified without a test"))
        elif key not in tagged:
            findings.append(Finding("gap", requirement.path, requirement.line, f"{_label(key)} has no tagged test"))

    findings.sort(key=lambda f: (f.path, f.line, f.kind))
    return findings, len(requirements), len(tags)


def check(root: Path) -> list[Finding]:
    return _check(Path(root))[0]


def main(argv: list[str]) -> int:
    root = Path(argv[0]) if argv else Path(".")
    findings, requirement_count, tag_count = _check(root)
    for finding in findings:
        print(f"{finding.kind}: {finding.path}:{finding.line}: {finding.message}")
    print(f"{requirement_count} requirements, {tag_count} tags, {len(findings)} findings")
    return 1 if any(f.kind in FAILING_KINDS for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
