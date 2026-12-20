import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from worklog.__main__ import main


def run(text: str) -> str:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "log.txt"
        path.write_text(text, encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(["projects", str(path)])
    assert code == 0
    return output.getvalue()


class Projects(unittest.TestCase):
    def test_sorted_by_name_with_totals(self):
        text = (
            "2026-12-01 house 45m\n"
            "2026-12-01 garden 1h30m planted\n"
            "2026-12-02 house 1h15m\n"
            "2026-12-03 car 10m\n"
        )
        self.assertEqual(run(text), "car 10m\ngarden 1h30m\nhouse 2h\n")

    def test_file_without_entries(self):
        self.assertEqual(run(""), "")
        self.assertEqual(run("\n\n"), "")

    def test_wrong_line_raises(self):
        with self.assertRaises(ValueError):
            run("2026-12-01 house\n")

    def test_wrong_date_message_has_the_text(self):
        with self.assertRaises(ValueError) as caught:
            run("2026-02-30 house 45m\n")
        self.assertIn("2026-02-30", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
