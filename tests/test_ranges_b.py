import unittest
from zoneinfo import ZoneInfo

from worklog.ranges_b import worked_minutes

WARSAW = "Europe/Warsaw"


class SameDay(unittest.TestCase):
    def test_one_range(self):
        self.assertEqual(worked_minutes(["2026-12-01 08:15-12:00 garden"], WARSAW), {"garden": 225})

    def test_projects_add_up_separately(self):
        lines = ["2026-12-01 08:00-09:00 garden", "2026-12-01 10:00-10:30 garden", "2026-12-01 09:00-09:45 house"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"garden": 90, "house": 45})

    def test_empty_lines_are_skipped(self):
        self.assertEqual(worked_minutes(["", "2026-12-01 08:00-09:00 a\n", "  \n"], WARSAW), {"a": 60})

    def test_no_lines(self):
        self.assertEqual(worked_minutes([], WARSAW), {})

    def test_zone_as_tzinfo(self):
        self.assertEqual(worked_minutes(["2026-12-01 08:00-09:00 a"], ZoneInfo(WARSAW)), {"a": 60})


class NextDay(unittest.TestCase):
    def test_end_before_start_is_next_day(self):
        self.assertEqual(worked_minutes(["2026-12-01 22:15-01:30 garden"], WARSAW), {"garden": 195})

    def test_end_at_midnight(self):
        self.assertEqual(worked_minutes(["2026-12-01 23:00-00:00 a"], WARSAW), {"a": 60})

    def test_equal_times_raise(self):
        with self.assertRaisesRegex(ValueError, "22:15-22:15"):
            worked_minutes(["2026-12-01 22:15-22:15 garden"], WARSAW)


class ClockChanges(unittest.TestCase):
    def test_night_clock_forward(self):
        # 2026-03-29 02:00 CET becomes 03:00 CEST: eight hours on the clock, seven passed.
        self.assertEqual(worked_minutes(["2026-03-28 22:00-06:00 night"], WARSAW), {"night": 420})

    def test_night_clock_back(self):
        # 2026-10-25 03:00 CEST becomes 02:00 CET: eight hours on the clock, nine passed.
        self.assertEqual(worked_minutes(["2026-10-24 22:00-06:00 night"], WARSAW), {"night": 540})

    def test_range_across_the_gap(self):
        self.assertEqual(worked_minutes(["2026-03-29 01:30-03:30 a"], WARSAW), {"a": 60})

    def test_start_in_gap_raises(self):
        with self.assertRaisesRegex(ValueError, "2026-03-29 02:30-04:00"):
            worked_minutes(["2026-03-29 02:30-04:00 a"], WARSAW)

    def test_end_in_gap_raises(self):
        with self.assertRaisesRegex(ValueError, "2026-03-28 23:00-02:00"):
            worked_minutes(["2026-03-28 23:00-02:00 a"], WARSAW)

    def test_doubled_start_is_the_first(self):
        # 02:30 first (CEST) is 00:30 UTC; 03:30 CET is 02:30 UTC.
        self.assertEqual(worked_minutes(["2026-10-25 02:30-03:30 a"], WARSAW), {"a": 120})

    def test_doubled_end_is_the_second(self):
        # 01:30 CEST is 23:30 UTC; 02:30 second (CET) is 01:30 UTC.
        self.assertEqual(worked_minutes(["2026-10-25 01:30-02:30 a"], WARSAW), {"a": 120})

    def test_doubled_start_and_end(self):
        # 02:10 first is 00:10 UTC, 02:50 second is 01:50 UTC.
        self.assertEqual(worked_minutes(["2026-10-25 02:10-02:50 a"], WARSAW), {"a": 100})

    def test_doubled_end_on_next_day(self):
        # 2026-10-24 23:00 CEST is 21:00 UTC; 2026-10-25 02:00 second (CET) is 01:00 UTC.
        self.assertEqual(worked_minutes(["2026-10-24 23:00-02:00 a"], WARSAW), {"a": 240})


class Overlaps(unittest.TestCase):
    def test_overlap_of_one_project_counts_once(self):
        lines = ["2026-12-01 08:00-10:00 a", "2026-12-01 09:00-11:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 180})

    def test_range_inside_another(self):
        lines = ["2026-12-01 08:00-12:00 a", "2026-12-01 09:00-10:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 240})

    def test_same_range_twice(self):
        lines = ["2026-12-01 08:00-09:00 a", "2026-12-01 08:00-09:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 60})

    def test_touching_ranges(self):
        lines = ["2026-12-01 08:00-09:00 a", "2026-12-01 09:00-10:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 120})

    def test_overlap_across_midnight(self):
        lines = ["2026-12-01 22:00-02:00 a", "2026-12-02 01:00-03:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 300})

    def test_overlap_in_doubled_hour(self):
        # 02:00-02:40 ends in the second 02:40 (01:40 UTC); 02:30-03:00 starts in the first 02:30 (00:30 UTC).
        lines = ["2026-10-25 02:00-02:40 a", "2026-10-25 02:30-03:00 a"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 120})

    def test_different_projects_do_not_affect_each_other(self):
        lines = ["2026-12-01 08:00-10:00 a", "2026-12-01 09:00-11:00 b"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 120, "b": 120})


class WrongInput(unittest.TestCase):
    def test_wrong_lines_raise_with_their_text(self):
        for line in [
            "2026-12-01 08:00-09:00",
            "2026-12-01 08:00 a",
            "2026-12-01 8:00-09:00 a",
            "2026-12-01 08:00-09:00 a note",
            "2026-12-01 24:00-01:00 a",
            "2026-12-01 08:60-09:00 a",
            "2026-02-30 08:00-09:00 a",
            "20261201 08:00-09:00 a",
        ]:
            with self.subTest(line=line), self.assertRaisesRegex(ValueError, line):
                worked_minutes([line], WARSAW)

    def test_end_after_the_last_day_raises(self):
        line = "9999-12-31 23:00-01:00 garden"
        with self.assertRaisesRegex(ValueError, line):
            worked_minutes([line], WARSAW)

    def test_start_before_the_first_instant_raises(self):
        # Warsaw was ahead of UTC in year 1, so this start is before 0001-01-01 00:00 UTC.
        line = "0001-01-01 00:00-01:00 garden"
        with self.assertRaisesRegex(ValueError, line):
            worked_minutes([line], WARSAW)

    def test_ranges_at_the_ends_of_the_calendar(self):
        lines = ["9999-12-31 22:00-23:00 a", "0001-01-01 02:00-03:00 b"]
        self.assertEqual(worked_minutes(lines, WARSAW), {"a": 60, "b": 60})

    def test_unknown_zone_raises(self):
        with self.assertRaisesRegex(ValueError, "Nowhere/Town"):
            worked_minutes(["2026-12-01 08:00-09:00 a"], "Nowhere/Town")


if __name__ == "__main__":
    unittest.main()
