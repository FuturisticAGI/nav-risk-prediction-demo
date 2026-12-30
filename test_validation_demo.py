import unittest
from validation_demo import ReviewSummary

class ReviewTests(unittest.TestCase):
    def test_synthetic_counts_reconcile(self):
        result = ReviewSummary(7, 15, 3)
        self.assertEqual(result.total, 25)
        self.assertAlmostEqual(result.rates()["investigation_candidate"], 7 / 25)
        self.assertAlmostEqual(sum(result.rates().values()), 1)

    def test_invalid_counts(self):
        for values in [(0,0,0), (-1,2,3), (1.5,2,3), (True,2,3)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                ReviewSummary(*values)

if __name__ == "__main__":
    unittest.main()
