import contextlib
import io
import unittest
from datetime import date
from pathlib import Path

from worklog.__main__ import main
from worklog.entries import Entry, parse_line, parse_lines, total

SAMPLE = Path(__file__).parent.parent / "samples" / "december.txt"


class Entries(unittest.TestCase):
    def test_line_with_note(self):
        self.assertEqual(
            parse_line("2026-12-01 garden 1h30m planted the hedge\n"),
            Entry(date(2026, 12, 1), "garden", 90, "planted the hedge"),
        )

    def test_line_without_note(self):
        self.assertEqual(parse_line("2026-12-01 house 45m"), Entry(date(2026, 12, 1), "house", 45))

    def test_rejects_short_line(self):
        with self.assertRaises(ValueError):
            parse_line("2026-12-01 house")

    def test_total_skips_empty_lines(self):
        self.assertEqual(total(parse_lines(["2026-12-01 a 1h", "", "2026-12-02 b 5m"])), 65)


class CommandLine(unittest.TestCase):
    def test_total(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["total", str(SAMPLE)]), 0)
        self.assertEqual(output.getvalue(), "4h35m\n")
