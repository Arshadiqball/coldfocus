import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import warmfocus

class WarmFocusTests(unittest.TestCase):
    def test_focus_warms_last_model(self):
        warmer = warmfocus.Warmer()
        warmer.note_use("app", "small")
        warmer.note_use("app", "coder")
        self.assertEqual(warmer.focus("app"), "coder")
        self.assertEqual(warmer.warm, "coder")

    def test_unknown_project_warms_nothing(self):
        self.assertIsNone(warmfocus.Warmer().focus("missing"))

    def test_projects_stay_separate(self):
        warmer = warmfocus.Warmer()
        warmer.note_use("app", "coder")
        warmer.note_use("notes", "writer")
        self.assertEqual(warmer.focus("notes"), "writer")

    def test_blank_model_rejected(self):
        with self.assertRaises(ValueError):
            warmfocus.Warmer().note_use("app", " ")

if __name__ == "__main__":
    unittest.main()
