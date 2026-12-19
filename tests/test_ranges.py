import unittest

from worklog.ranges import worked_minutes

WAW = "Europe/Warsaw"


def w(*lines):
    return worked_minutes(lines, WAW)


class RangesTest(unittest.TestCase):
    def test_same_day(self):
        self.assertEqual(w("2026-12-01 09:00-10:30 a"), {"a": 90})

    def test_next_day(self):
        self.assertEqual(w("2026-12-01 22:15-01:30 a"), {"a": 195})

    def test_equal_raises(self):
        with self.assertRaises(ValueError):
            w("2026-12-01 09:00-09:00 a")

    def test_bad_input(self):
        for line in ["x", "2026-12-01 09:00 a", "2026-12-01 9:00-10:00 a", "2026-12-01 25:00-26:00 a",
                     "2026-13-01 09:00-10:00 a", "2026-12-01 09:00-10:00", "2026-12-01 09:00-10:00 a b"]:
            with self.subTest(line=line), self.assertRaises(ValueError) as cm:
                w(line)
            self.assertIn(line, str(cm.exception))

    def test_date_overflow(self):
        for line in ["9999-12-31 23:00-01:00 a", "0001-01-01 00:00-01:00 a"]:
            with self.subTest(line=line), self.assertRaises(ValueError) as cm:
                w(line)
            self.assertIn(line, str(cm.exception))

    def test_unknown_zone(self):
        with self.assertRaises(ValueError):
            worked_minutes(["2026-12-01 09:00-10:00 a"], "Nowhere/City")

    def test_empty_lines_skipped(self):
        self.assertEqual(w("", "  ", "2026-12-01 09:00-10:00 a"), {"a": 60})

    def test_spring_night(self):
        self.assertEqual(w("2026-03-28 22:00-06:00 a"), {"a": 420})
        self.assertEqual(w("2026-03-29 01:30-03:30 a"), {"a": 60})

    def test_autumn_night(self):
        self.assertEqual(w("2026-10-24 22:00-06:00 a"), {"a": 540})

    def test_gap_raises(self):
        for line in ["2026-03-29 02:30-04:00 a", "2026-03-29 01:00-02:30 a", "2026-03-28 23:00-02:00 a"]:
            with self.subTest(line=line), self.assertRaises(ValueError):
                w(line)

    def test_gap_edges_exist(self):
        self.assertEqual(w("2026-03-29 01:59-03:00 a"), {"a": 1})

    def test_repeated_time_start_first_end_second(self):
        self.assertEqual(w("2026-10-25 02:30-03:00 a"), {"a": 90})
        self.assertEqual(w("2026-10-25 01:30-02:30 a"), {"a": 120})
        self.assertEqual(w("2026-10-25 02:00-03:00 a"), {"a": 120})

    def test_repeated_time_end_next_day_rule(self):
        self.assertEqual(w("2026-10-25 02:30-02:15 a"), {"a": 1485})

    def test_overlap_same_project(self):
        self.assertEqual(w("2026-12-01 09:00-10:00 a", "2026-12-01 09:30-11:00 a",
                           "2026-12-01 10:00-10:30 a", "2026-12-01 12:00-12:10 a"), {"a": 130})

    def test_overlap_across_clock_change(self):
        self.assertEqual(w("2026-10-25 01:00-02:30 a", "2026-10-25 02:00-03:00 a"), {"a": 180})

    def test_different_projects_independent(self):
        self.assertEqual(w("2026-12-01 09:00-10:00 a", "2026-12-01 09:00-10:00 b"), {"a": 60, "b": 60})


if __name__ == "__main__":
    unittest.main()
