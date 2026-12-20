import unittest
from io import StringIO
from apex_replay import read_csv, validate


class ReplayTests(unittest.TestCase):
    def test_gaps_and_flat_prices(self):
        self.assertEqual(len(list(validate([(300, 1, 1, 1, 1), (900, 2, 3, 1, 2)]))), 2)

    def test_reject_bad_data(self):
        for row in [(301, 1, 1, 1, 1), (300, 3, 2, 1, 2), (300, 1, 2, 1, 3),
                    (300, 1, 2, 0, 1), (300, 1, "inf", 1, 1), (300, 1, 2, 1, "nan"),
                    (300, 1), ("bad", 1, 2, 1, 2)]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                list(validate([row]))

    def test_order(self):
        for t in (300, 600):
            with self.assertRaisesRegex(ValueError, "row 2"):
                list(validate([(600, 1, 2, 1, 1), (t, 1, 2, 1, 1)]))

    def test_custom_interval(self):
        self.assertEqual(next(validate([(60, 1, 1, 1, 1)], 60))[0], 60)

    def test_empty_or_bad_header(self):
        for data in ("", "timestamp,open,high,low,close\n", "date,price\n"):
            with self.assertRaises(ValueError):
                list(read_csv(StringIO(data)))

    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            list(validate([], 0))


if __name__ == "__main__":
    unittest.main()
