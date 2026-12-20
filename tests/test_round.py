import unittest

from worklog.duration import round_to


class RoundTo(unittest.TestCase):
    def test_step_of_ten(self):
        for minutes, expected in ((4, 0), (15, 20), (16, 20), (25, 30)):
            with self.subTest(minutes=minutes):
                self.assertEqual(round_to(minutes, 10), expected)

    def test_rounds_down_below_the_middle(self):
        self.assertEqual(round_to(14, 10), 10)

    def test_exact_multiple_and_zero(self):
        self.assertEqual(round_to(30, 10), 30)
        self.assertEqual(round_to(0, 10), 0)

    def test_step_of_one_changes_nothing(self):
        self.assertEqual(round_to(7, 1), 7)

    def test_rejects_step_below_one(self):
        for step in (0, -5):
            with self.subTest(step=step), self.assertRaises(ValueError):
                round_to(10, step)

    def test_rejects_negative_minutes(self):
        with self.assertRaises(ValueError):
            round_to(-1, 10)


if __name__ == "__main__":
    unittest.main()
