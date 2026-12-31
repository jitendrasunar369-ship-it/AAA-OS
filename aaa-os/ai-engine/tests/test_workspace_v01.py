"""Tests for the AAA OS 0.1 safe workspace layer."""
import tempfile
import unittest
from pathlib import Path

from aaa_ai.workspace import apply_organise, health_check, preview_organise, read_activity, undo_organise


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_health_check_reports_workspace(self):
        report = health_check(self.root)
        self.assertIn(report["status"], {"ok", "warning"})
        self.assertEqual(report["workspace"], str(self.root.resolve()))

    def test_preview_does_not_move_files(self):
        (self.root / "notes.txt").write_text("hello")
        plan = preview_organise(self.root)
        self.assertEqual(plan, [{"source": "notes.txt", "destination": "Documents/notes.txt"}])
        self.assertTrue((self.root / "notes.txt").exists())

    def test_organise_and_undo_restore_file(self):
        (self.root / "photo.png").write_bytes(b"image")
        result = apply_organise(self.root)
        self.assertEqual(result["count"], 1)
        self.assertTrue((self.root / "Images/photo.png").exists())
        undo = undo_organise(self.root, result["token"])
        self.assertEqual(undo["restored"], ["photo.png"])
        self.assertTrue((self.root / "photo.png").exists())

    def test_existing_destination_is_not_overwritten(self):
        (self.root / "report.pdf").write_text("source")
        (self.root / "Documents").mkdir()
        (self.root / "Documents/report.pdf").write_text("keep")
        result = apply_organise(self.root)
        self.assertEqual(result["count"], 0)
        self.assertEqual((self.root / "Documents/report.pdf").read_text(), "keep")

    def test_symlink_is_not_organised(self):
        target = self.root / "target.txt"
        target.write_text("safe")
        link = self.root / "alias.txt"
        link.symlink_to(target)
        self.assertEqual(preview_organise(self.root), [{"source": "target.txt", "destination": "Documents/target.txt"}])

    def test_activity_log_records_actions(self):
        health_check(self.root)
        events = read_activity(self.root)
        self.assertEqual(events[-1]["action"], "health_check")

    def test_invalid_undo_token_rejected(self):
        with self.assertRaises(ValueError):
            undo_organise(self.root, "../outside")


if __name__ == "__main__":
    unittest.main()
