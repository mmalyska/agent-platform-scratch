import contextlib
import io
import os
import tempfile
import unittest

from worklog.__main__ import main
from worklog.entries import parse_lines, projects


def run(text: str) -> str:
    with tempfile.TemporaryDirectory() as directory:
        path = os.path.join(directory, "log.txt")
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            assert main(["projects", path]) == 0
    return output.getvalue()


class ProjectsTest(unittest.TestCase):
    def test_repeated_projects_once_sorted(self):
        entries = parse_lines(
            ["2026-12-01 house 1h", "2026-12-01 garden 30m", "2026-12-02 house 5m"]
        )
        self.assertEqual(projects(entries), ["garden", "house"])

    def test_empty(self):
        self.assertEqual(projects([]), [])

    def test_command_repeated(self):
        text = "2026-12-01 house 1h\n2026-12-01 garden 30m\n2026-12-02 house 5m\n"
        self.assertEqual(run(text), "garden\nhouse\n")

    def test_command_empty_file_prints_nothing(self):
        self.assertEqual(run(""), "")

    def test_command_only_empty_lines_prints_nothing(self):
        self.assertEqual(run("\n  \n"), "")


if __name__ == "__main__":
    unittest.main()
