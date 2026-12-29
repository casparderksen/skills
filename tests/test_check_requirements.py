import contextlib
import importlib.util
import io
import re
import tempfile
import unittest
from pathlib import Path

CHECK_PY = (
    Path(__file__).resolve().parent.parent
    / "requirements-engineering/requirements/scripts/check-requirements.py"
)
_spec = importlib.util.spec_from_file_location("check", CHECK_PY)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

SINGLE = "# Outbox\n\n## Functional requirements\n\n### F1: Send\n\n- F1.1: When x, the outbox shall y.\n"
MARKED = (
    "# Outbox\n\n## Functional requirements\n\n### F1: Send\n\n"
    "- F1.1: The outbox shall z. _(verified by: inspection)_\n"
)
WITH_GROUP_FILE = SINGLE + "\n- [F2: Calculate reduction](F2-reduction.md)\n"
GROUP_FILE = "# F2: Calculate reduction\n\n- F2.1: When x, the calculation shall y.\n"
SYSTEM = "# System\n\n## Quality requirements\n\n### Q1: Reliability\n\n- Q1.1: The system shall x.\n"


class CheckTest(unittest.TestCase):
    def make_repo(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name, content in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                path.write_bytes(content)
            else:
                path.write_text(content, encoding="utf-8")
        return root

    def findings(self, root):
        return {(f.kind, f.path, f.line) for f in check.check(root)}

    def test_single_component_all_tagged_is_clean(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(check.check(root), [])

    def test_requirements_file_at_repository_root_is_not_read(self):
        root = self.make_repo({"REQUIREMENTS.md": SINGLE, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("empty-scan", ".", 0)})

    def test_gap_for_untagged_statement(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_unknown_tag_id(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": '@Tag("req:F9.9")\n@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("unknown-id", "src/T.java", 1)})

    def test_malformed_tag(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": '@Tag("req:F1")\n@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("malformed-id", "src/T.java", 1)})

    def test_bare_id_in_mapped_repo(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": "# Requirements Map\n\n## Components\n\n- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n",
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:F1.1")\n@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("prefix-mismatch", "src/T.java", 1)})

    def test_prefixed_id_without_map(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": '@Tag("req:outbox/F1.1")\n@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("prefix-mismatch", "src/T.java", 1)})

    def test_marker_without_tag_is_not_failing(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": MARKED, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("verified-by", "docs/requirements/REQUIREMENTS.md", 7)})
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main([str(root)]), 0)

    def test_marker_and_tag_is_error(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": MARKED, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("marker-and-tag", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_marker_on_continuation_line(self):
        wrapped = (
            "# Outbox\n\n## Functional requirements\n\n### F1: Send\n\n"
            "- F1.1: The outbox shall z,\n  and w. _(why: v)_\n  _(verified by: analysis)_\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": wrapped, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("verified-by", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_marker_of_next_statement_does_not_leak(self):
        wrapped = (
            "# Outbox\n\n## Functional requirements\n\n### F1: Send\n\n"
            "- F1.1: The outbox shall z,\n  and w.\n"
            "- F1.2: The outbox shall u. _(verified by: inspection)_\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": wrapped, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 7), ("verified-by", "docs/requirements/REQUIREMENTS.md", 9)})

    def test_wrapped_marker_and_tag_is_error(self):
        wrapped = (
            "# Outbox\n\n## Functional requirements\n\n### F1: Send\n\n"
            "- F1.1: The outbox shall z,\n  and w. _(verified by: demonstration)_\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": wrapped, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("marker-and-tag", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_no_requirements_is_empty_scan(self):
        root = self.make_repo({"src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("empty-scan", ".", 0)})

    def test_no_source_files_is_empty_scan(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE})
        self.assertEqual(self.findings(root), {("empty-scan", ".", 0), ("gap", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_markdown_and_skipped_dirs_not_scanned(self):
        tag = '@Tag("req:F1.1")'
        files = {"docs/requirements/REQUIREMENTS.md": SINGLE, "README.md": tag, "src/T.java": "class T {}"}
        for skipped in (".git", "target", "build", "dist", "node_modules", ".venv"):
            files[f"{skipped}/X.java"] = tag
        root = self.make_repo(files)
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_missing_component_file(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": (
                "# Requirements Map\n\n## Components\n\n"
                "- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n"
                "- [inbox](inbox/docs/requirements/REQUIREMENTS.md): receives\n"
            ),
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("missing-component", "REQUIREMENTS-MAP.md", 6)})

    def test_duplicate_id(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": SINGLE + "- F1.1: When a, the outbox shall b.\n",
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {("duplicate-id", "docs/requirements/REQUIREMENTS.md", 8)})

    def test_table_rows_with_ids_are_requirements(self):
        table = (
            "# Pricing\n\n## Functional requirements\n\n### F1: Price order\n\n"
            "When an order is priced, the pricing shall apply the discount of the matching row:\n\n"
            "| Id | Tier | Discount |\n|---|---|---|\n"
            "| F1.1 | gold | 10 % |\n"
            "|F1.2|standard|0 %|\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": table, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 12)})

    def test_marker_in_table_row(self):
        table = (
            "# Pricing\n\n## Quality requirements\n\n### Q1: Security\n\n"
            "| Id | Role | Access |\n|---|---|---|\n"
            "| Q1.1 | admin | full _(verified by: inspection)_ |\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": table, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("verified-by", "docs/requirements/REQUIREMENTS.md", 9)})

    def test_duplicate_id_in_table_row(self):
        table = SINGLE + "\n| Id | State |\n|---|---|\n| F1.1 | draft |\n"
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": table, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(self.findings(root), {("duplicate-id", "docs/requirements/REQUIREMENTS.md", 11)})

    def test_table_rows_outside_requirement_sections_ignored(self):
        requirements = SINGLE + "\n## Assumptions\n\n- A1: The broker delivers each message at least once.\n\n| F1.7 | x |\n"
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": requirements, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(check.check(root), [])

    def test_ids_outside_statement_lines_ignored(self):
        requirements = (
            "# Outbox\n\n## Interface\n\n- F1.4: not a requirement\n\n"
            "## Functional requirements\n\n### F1: Send\n\n- F1.1: When x, the outbox shall y.\n\n"
            "## References\n\n- [CloudEvents](https://cloudevents.io): event shape (governs F1.3)\n- F1.5: not a requirement\n"
        )
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": requirements, "src/T.java": '@Tag("req:F1.1")'})
        self.assertEqual(check.check(root), [])

    def test_system_component(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": (
                "# Requirements Map\n\n## Components\n\n"
                "- [system](docs/requirements/REQUIREMENTS.md): spans components\n"
                "- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n"
            ),
            "docs/requirements/REQUIREMENTS.md": SYSTEM,
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:system/Q1.1")\n@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(check.check(root), [])

    def test_non_utf8_file_skipped(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:F1.1")',
            "src/bin.dat": b"\xff\xfe",
        })
        self.assertEqual(check.check(root), [])

    def test_map_entry_outside_root_is_missing_component(self):
        outside = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE})
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": (
                "# Requirements Map\n\n## Components\n\n"
                "- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n"
                f"- [other]({outside}/REQUIREMENTS.md): elsewhere\n"
            ),
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("missing-component", "REQUIREMENTS-MAP.md", 6)})

    def test_symlinked_component_outside_root_is_missing_component(self):
        outside = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE})
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": "# Requirements Map\n\n## Components\n\n- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n",
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        (root / "outbox" / "docs" / "requirements").mkdir(parents=True)
        (root / "outbox" / "docs/requirements/REQUIREMENTS.md").symlink_to(outside / "docs/requirements/REQUIREMENTS.md")
        self.assertEqual(self.findings(root), {
            ("missing-component", "REQUIREMENTS-MAP.md", 5), ("empty-scan", ".", 0), ("unknown-id", "src/T.java", 1),
        })

    def test_non_utf8_requirements_file_is_unreadable(self):
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": b"\xff\xfe# Outbox", "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("unreadable", "docs/requirements/REQUIREMENTS.md", 0), ("empty-scan", ".", 0)})

    def test_non_utf8_map_is_unreadable(self):
        root = self.make_repo({"REQUIREMENTS-MAP.md": b"\xff\xfe# Map", "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("unreadable", "REQUIREMENTS-MAP.md", 0), ("empty-scan", ".", 0)})

    def test_section_heading_case_is_ignored(self):
        requirements = SINGLE.replace("## Functional requirements", "## Functional Requirements")
        root = self.make_repo({"docs/requirements/REQUIREMENTS.md": requirements, "src/T.java": "class T {}"})
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_mapped_component_without_statements_is_empty_scan(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": (
                "# Requirements Map\n\n## Components\n\n"
                "- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n"
                "- [inbox](inbox/docs/requirements/REQUIREMENTS.md): receives\n"
            ),
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "inbox/docs/requirements/REQUIREMENTS.md": "# Inbox\n",
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("empty-scan", "inbox/docs/requirements/REQUIREMENTS.md", 0)})

    def test_root_file_not_in_map_is_missing_component(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": "# Requirements Map\n\n## Components\n\n- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n",
            "docs/requirements/REQUIREMENTS.md": SYSTEM,
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("missing-component", "REQUIREMENTS-MAP.md", 0)})

    def test_duplicate_component_name(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": (
                "# Requirements Map\n\n## Components\n\n"
                "- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n"
                "- [outbox](inbox/docs/requirements/REQUIREMENTS.md): receives\n"
            ),
            "outbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "inbox/docs/requirements/REQUIREMENTS.md": SINGLE,
            "src/T.java": '@Tag("req:outbox/F1.1")',
        })
        self.assertEqual(self.findings(root), {("duplicate-component", "REQUIREMENTS-MAP.md", 6)})

    def test_dot_and_report_dirs_not_scanned(self):
        tag = '@Tag("req:F1.1")'
        files = {"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": "class T {}"}
        for skipped in (".claude/worktrees/b/src", ".agents/skills/requirements", "playwright-report", "test-results", "coverage"):
            files[f"{skipped}/X.java"] = tag
        root = self.make_repo(files)
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/REQUIREMENTS.md", 7)})

    def test_group_file_statements_are_requirements(self):
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": "# Requirements Map\n\n## Components\n\n- [outbox](outbox/docs/requirements/REQUIREMENTS.md): sends\n",
            "outbox/docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "outbox/docs/requirements/F2-reduction.md": GROUP_FILE,
            "src/T.java": '@Tag("req:outbox/F1.1")\n@Tag("req:outbox/F2.1")',
        })
        self.assertEqual(check.check(root), [])

    def test_gap_in_group_file(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "docs/requirements/F2-reduction.md": GROUP_FILE,
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {("gap", "docs/requirements/F2-reduction.md", 3)})

    def test_missing_group_file(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {("missing-group-file", "docs/requirements/REQUIREMENTS.md", 9)})

    def test_duplicate_id_across_group_file(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "docs/requirements/F2-reduction.md": GROUP_FILE + "- F1.1: When a, the calculation shall b.\n",
            "src/T.java": '@Tag("req:F1.1")\n@Tag("req:F2.1")',
        })
        self.assertEqual(self.findings(root), {("duplicate-id", "docs/requirements/F2-reduction.md", 4)})

    def test_group_link_outside_repository_is_missing_group_file(self):
        outside = self.make_repo({"F2-reduction.md": GROUP_FILE})
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": SINGLE + f"\n- [F2: Calculate reduction]({outside}/F2-reduction.md)\n",
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {("missing-group-file", "docs/requirements/REQUIREMENTS.md", 9)})

    def test_marker_and_table_row_in_group_file(self):
        group = (
            "# F2: Calculate reduction\n\n- F2.1: The calculation shall z. _(verified by: analysis)_\n\n"
            "| Id | Tier | Reduction |\n|---|---|---|\n| F2.2 | gold | 10 % |\n"
        )
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "docs/requirements/F2-reduction.md": group,
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {
            ("verified-by", "docs/requirements/F2-reduction.md", 3), ("gap", "docs/requirements/F2-reduction.md", 7),
        })

    def test_group_link_outside_functional_requirements_is_not_followed(self):
        requirements = SINGLE + "\n## Quality requirements\n\n- [F2: Calculate reduction](F2-reduction.md)\n"
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": requirements,
            "docs/requirements/F2-reduction.md": GROUP_FILE,
            "src/T.java": '@Tag("req:F1.1")\n@Tag("req:F2.1")',
        })
        self.assertEqual(self.findings(root), {("unknown-id", "src/T.java", 2)})

    def test_component_with_only_group_files_in_module_subfolder(self):
        index = "# Outbox\n\n## Functional requirements\n\n- [F2: Calculate reduction](F2-reduction.md)\n"
        root = self.make_repo({
            "REQUIREMENTS-MAP.md": "# Requirements Map\n\n## Components\n\n- [outbox](docs/requirements/outbox/REQUIREMENTS.md): sends\n",
            "docs/requirements/outbox/REQUIREMENTS.md": index,
            "docs/requirements/outbox/F2-reduction.md": GROUP_FILE,
            "src/T.java": '@Tag("req:outbox/F2.1")',
        })
        self.assertEqual(check.check(root), [])

    def test_non_utf8_group_file_is_unreadable(self):
        root = self.make_repo({
            "docs/requirements/REQUIREMENTS.md": WITH_GROUP_FILE,
            "docs/requirements/F2-reduction.md": b"\xff\xfe# F2",
            "src/T.java": '@Tag("req:F1.1")',
        })
        self.assertEqual(self.findings(root), {("unreadable", "docs/requirements/F2-reduction.md", 0)})

    def test_main_exit_codes(self):
        clean = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": '@Tag("req:F1.1")'})
        gap = self.make_repo({"docs/requirements/REQUIREMENTS.md": SINGLE, "src/T.java": "class T {}"})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check.main([str(clean)]), 0)
        self.assertRegex(out.getvalue().splitlines()[-1], r"^\d+ requirements, \d+ tags, \d+ findings$")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check.main([str(gap)]), 1)
        lines = out.getvalue().splitlines()
        self.assertTrue(re.match(r"^gap: docs/requirements/REQUIREMENTS\.md:7: ", lines[0]), lines[0])
        self.assertEqual(lines[-1], "1 requirements, 0 tags, 1 findings")


if __name__ == "__main__":
    unittest.main()
