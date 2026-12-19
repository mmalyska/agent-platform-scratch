import contextlib
import io
import os
import tempfile
import unittest
from datetime import date

from worklog.__main__ import main
from worklog.entries import longest, parse_lines


class LongestTest(unittest.TestCase):
    def test_clear_longest(self):
        entries = parse_lines(["2026-12-01 a 30m", "2026-12-02 b 1h30m", "2026-12-03 c 1h"])
        self.assertEqual(longest(entries).project, "b")

    def test_equal_takes_first(self):
        entries = parse_lines(["2026-12-01 a 1h", "2026-12-02 b 1h", "2026-12-03 c 30m"])
        result = longest(entries)
        self.assertEqual((result.day, result.project), (date(2026, 12, 1), "a"))

    def test_empty(self):
        with self.assertRaises(ValueError):
            longest([])

    def run_cli(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "log.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                main(["longest", path])
            return out.getvalue()

    def test_cli_output(self):
        out = self.run_cli("2026-12-01 a 30m\n2026-12-02 b 1h30m\n")
        self.assertEqual(out.split()[:2], ["2026-12-02", "b"])
        self.assertIn("1h30m", out)

    def test_cli_empty_file(self):
        with self.assertRaises(ValueError):
            self.run_cli("\n")

    def test_cli_invalid_date_names_the_text(self):
        with self.assertRaises(ValueError) as context:
            self.run_cli("2026-02-30 garden 1h\n")
        self.assertIn("2026-02-30", str(context.exception))


if __name__ == "__main__":
    unittest.main()
