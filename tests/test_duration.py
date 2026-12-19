import unittest

from worklog.duration import format_duration, parse_duration


class ParseDuration(unittest.TestCase):
    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 90)
        self.assertEqual(parse_duration("2h"), 120)
        self.assertEqual(parse_duration("45m"), 45)

    def test_rejects_other_text(self):
        for text in ("", "h", "90", "1.5h", "30m1h", "-5m"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_duration(text)


class FormatDuration(unittest.TestCase):
    def test_leaves_out_empty_parts(self):
        self.assertEqual(format_duration(90), "1h30m")
        self.assertEqual(format_duration(120), "2h")
        self.assertEqual(format_duration(0), "0m")

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            format_duration(-1)
