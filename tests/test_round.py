import unittest

from worklog.duration import round_to


class RoundToTest(unittest.TestCase):
    def test_rounds_down(self):
        self.assertEqual(round_to(4, 10), 0)

    def test_rounds_up(self):
        self.assertEqual(round_to(16, 10), 20)

    def test_halfway_rounds_up(self):
        self.assertEqual(round_to(15, 10), 20)
        self.assertEqual(round_to(25, 10), 30)
        self.assertEqual(round_to(5, 10), 10)

    def test_exact_multiple(self):
        self.assertEqual(round_to(30, 10), 30)

    def test_step_below_one(self):
        with self.assertRaises(ValueError):
            round_to(10, 0)
        with self.assertRaises(ValueError):
            round_to(10, -5)

    def test_negative_minutes(self):
        with self.assertRaises(ValueError):
            round_to(-1, 10)

    def test_error_text_has_the_value(self):
        with self.assertRaises(ValueError) as ctx:
            round_to(-7, 10)
        self.assertIn("-7", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            round_to(10, 0)
        self.assertIn("0", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
