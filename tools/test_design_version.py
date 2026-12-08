"""Regression checks for evidence identities; no KiCad installation required."""

import tempfile
from pathlib import Path
import unittest

from design_version import manifest


class DependencyVersionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.root = self.folder / "root.kicad_sch"
        self.root.write_text('(kicad_sch (sheet (property "Sheetfile" "child.kicad_sch")))')
        self.child = self.folder / "child.kicad_sch"
        self.child.write_text('(kicad_sch (text "first"))')

    def test_child_only_change_changes_version(self):
        before = manifest(self.root)
        self.assertEqual(before, manifest(self.root))
        self.child.write_text('(kicad_sch (text "second"))')
        self.assertNotEqual(before["version"], manifest(self.root)["version"])

    def test_nested_sheet_and_cycle(self):
        self.child.write_text('(kicad_sch (sheet (property "Sheetfile" "nested/leaf.kicad_sch")))')
        nested = self.folder / "nested"
        nested.mkdir()
        leaf = nested / "leaf.kicad_sch"
        leaf.write_text('(kicad_sch (sheet (property "Sheetfile" "${KIPRJMOD}/root.kicad_sch")))')
        self.assertEqual(len(manifest(self.root)["inputs"]), 3)
        before = manifest(self.root)["version"]
        leaf.write_text('(kicad_sch (text "leaf changed"))')
        self.assertNotEqual(before, manifest(self.root)["version"])

    def test_project_settings_change_changes_version(self):
        project = self.root.with_suffix(".kicad_pro")
        project.write_text('{}')
        before = manifest(self.root)["version"]
        project.write_text('{"erc": {}}')
        self.assertNotEqual(before, manifest(self.root)["version"])

    def test_missing_child_fails(self):
        self.child.unlink()
        with self.assertRaises(FileNotFoundError):
            manifest(self.root)

    def test_unresolved_variable_fails(self):
        self.root.write_text('(kicad_sch (sheet (property "Sheetfile" "${UNSET_BENCHMATE_TEST}/x.kicad_sch")))')
        with self.assertRaisesRegex(ValueError, "unresolved"):
            manifest(self.root)

    def test_malformed_schematic_fails(self):
        self.child.write_text('(kicad_sch')
        with self.assertRaises(ValueError):
            manifest(self.root)


if __name__ == "__main__":
    unittest.main()
