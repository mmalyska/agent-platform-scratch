import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from worklog.__main__ import main

LINES = """2026-12-01 garden 1h30m planted
2026-12-01 house 45m

2026-12-02 garden 30m
2026-12-03 gardening 5m
"""


def run(*options: str) -> str:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "log.txt"
        path.write_text(LINES, encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            main(["total", str(path), *options])
    return output.getvalue()


class TotalOfProject(unittest.TestCase):
    def test_project_with_several_entries(self):
        self.assertEqual(run("--project", "garden"), "2h\n")

    def test_name_must_match_exactly(self):
        self.assertEqual(run("--project", "Garden"), "0m\n")
        self.assertEqual(run("--project", "gard"), "0m\n")

    def test_unknown_project(self):
        self.assertEqual(run("--project", "boat"), "0m\n")

    def test_without_option_counts_all(self):
        self.assertEqual(run(), "2h50m\n")


if __name__ == "__main__":
    unittest.main()
