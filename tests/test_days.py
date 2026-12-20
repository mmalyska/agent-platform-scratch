import contextlib
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

from worklog.__main__ import main
from worklog.entries import parse_lines, totals_per_day


def run_days(text: str) -> str:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "log.txt"
        path.write_text(text, encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(["days", str(path)])
        assert code == 0
    return output.getvalue()


class Days(unittest.TestCase):
    def test_days_out_of_order_come_oldest_first(self):
        entries = parse_lines(["2026-12-03 a 1h", "2026-12-01 a 10m", "2026-12-02 b 5m"])
        self.assertEqual(list(totals_per_day(entries)), [date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 3)])

    def test_several_entries_on_one_day_are_added(self):
        entries = parse_lines(["2026-12-01 a 1h", "2026-12-01 b 45m", "2026-12-01 a 15m"])
        self.assertEqual(totals_per_day(entries), {date(2026, 12, 1): 120})

    def test_no_entries(self):
        self.assertEqual(totals_per_day([]), {})

    def test_command_output(self):
        text = "2026-12-03 a 1h\n\n2026-12-01 a 10m\n2026-12-03 b 30m x\n2026-12-01 c 5m\n"
        self.assertEqual(run_days(text), "2026-12-01 15m\n2026-12-03 1h30m\n")

    def test_command_rejects_wrong_line(self):
        with self.assertRaises(ValueError):
            run_days("2026-12-01 a\n")


if __name__ == "__main__":
    unittest.main()
