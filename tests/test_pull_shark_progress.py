import contextlib
import io
import unittest
from unittest.mock import patch

from scripts import pull_shark_progress as progress


class ProgressTests(unittest.TestCase):
    def test_tier_boundaries(self):
        self.assertEqual(progress.estimate(0), ("none", "base", 2))
        self.assertEqual(progress.estimate(2), ("base", "bronze", 14))
        self.assertEqual(progress.estimate(16), ("bronze", "silver", 112))
        self.assertEqual(progress.estimate(128), ("silver", "gold", 896))
        self.assertEqual(progress.estimate(1024), ("gold", None, 0))

    @patch.object(progress, "gh_json")
    def test_default_user_and_incomplete_results(self, gh_json):
        gh_json.side_effect = [{"login": "example"}, {"total_count": 25, "incomplete_results": True}]
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(progress.main([]), 0)
        self.assertIn("@example: 25", output.getvalue())
        self.assertIn("Estimated PRs to silver: 103", output.getvalue())
        self.assertIn("incomplete search results", output.getvalue())

    def test_rejects_invalid_login(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            progress.main(["not a login"])

    @patch.object(progress, "gh_json", side_effect=FileNotFoundError("gh"))
    def test_missing_cli(self, _gh_json):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(progress.main([]), 1)


if __name__ == "__main__":
    unittest.main()
