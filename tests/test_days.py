import contextlib
import io
import os
import tempfile
import unittest
from datetime import date

from worklog.__main__ import main
from worklog.entries import parse_lines, totals_by_day


class TotalsByDayTest(unittest.TestCase):
    def test_out_of_order_days_are_sorted(self):
        entries = parse_lines(["2026-12-03 a 1h", "2026-12-01 a 30m", "2026-12-02 b 10m"])
        self.assertEqual(
            totals_by_day(entries),
            [(date(2026, 12, 1), 30), (date(2026, 12, 2), 10), (date(2026, 12, 3), 60)],
        )

    def test_several_entries_on_one_day(self):
        entries = parse_lines(["2026-12-01 a 1h30m", "2026-12-02 a 5m", "2026-12-01 b 45m"])
        self.assertEqual(totals_by_day(entries), [(date(2026, 12, 1), 135), (date(2026, 12, 2), 5)])

    def test_no_entries(self):
        self.assertEqual(totals_by_day([]), [])


class DaysCommandTest(unittest.TestCase):
    def test_output(self):
        text = "2026-12-02 a 1h\n\n2026-12-01 a 1h30m x\n2026-12-02 b 45m\n"
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "log.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(["days", path]), 0)
        self.assertEqual(out.getvalue(), "2026-12-01 1h30m\n2026-12-02 1h45m\n")


if __name__ == "__main__":
    unittest.main()
