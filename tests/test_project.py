import contextlib
import io
import os
import tempfile
import unittest

from worklog.__main__ import main

TEXT = """2026-12-01 garden 1h30m planted
2026-12-01 house 45m

2026-12-02 garden 30m
"""


class ProjectTotalTest(unittest.TestCase):
    def run_main(self, *extra: str) -> str:
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "log.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write(TEXT)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(main(["total", path, *extra]), 0)
        return output.getvalue().strip()

    def test_project_with_several_entries(self):
        self.assertEqual(self.run_main("--project", "garden"), "2h")

    def test_unknown_project(self):
        self.assertEqual(self.run_main("--project", "boat"), "0m")

    def test_name_must_match_exactly(self):
        self.assertEqual(self.run_main("--project", "Garden"), "0m")
        self.assertEqual(self.run_main("--project", "gard"), "0m")

    def test_without_option_totals_all(self):
        self.assertEqual(self.run_main(), "2h45m")


if __name__ == "__main__":
    unittest.main()
