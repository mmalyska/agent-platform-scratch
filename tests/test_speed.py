import time
import unittest
from datetime import date, timedelta

from worklog.entries import parse_lines, total

LIMIT_SECONDS = 0.001
COUNT = 200_000


class Speed(unittest.TestCase):
    def test_total_of_200000_lines(self):
        first = date(2020, 1, 1)
        lines = [
            f"{first + timedelta(days=i % 3000)} project{i % 50} {i % 7}h{i % 60}m note number {i}"
            for i in range(COUNT)
        ]
        self.assertEqual(len(set(lines)), COUNT)
        start = time.perf_counter()
        result = total(parse_lines(lines))
        elapsed = time.perf_counter() - start
        print(f"total(parse_lines(...)) of {COUNT} lines: {elapsed * 1000:.3f} ms (limit 1 ms)")
        self.assertEqual(result, sum((i % 7) * 60 + i % 60 for i in range(COUNT)))
        self.assertLess(elapsed, LIMIT_SECONDS)
