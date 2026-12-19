import unittest

from worklog.billing import billable


class Billable(unittest.TestCase):
    def test_rounds_to_the_nearest_step(self):
        self.assertEqual(billable(4), 0)
        self.assertEqual(billable(15), 20)
        self.assertEqual(billable(16), 20)
