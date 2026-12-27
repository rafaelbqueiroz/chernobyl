import math
import unittest

from scipy.stats import binom
from power import ALPHA, TARGET, TOTALS, cutoff, detectable, power


class TestPower(unittest.TestCase):
    def test_enumeration(self):
        # With 10 events 0, 1, 9 and 10 fall in the two rejection tails.
        self.assertEqual(cutoff(10), 1)
        for rr in (1, 2, 3):
            p = rr / (1 + rr)
            exact = sum(math.comb(10, x)*p**x*(1-p)**(10-x) for x in (0, 1, 9, 10))
            self.assertAlmostEqual(power(10, rr), exact)

    def test_size_and_maximal_tail(self):
        for n in TOTALS + (101,):
            self.assertLessEqual(power(n, 1), ALPHA + 1e-10)
            self.assertGreater(binom.cdf(cutoff(n)+1, n, 0.5), ALPHA/2)

    def test_symmetry(self):
        for n in TOTALS:
            self.assertAlmostEqual(power(n, 1.01), power(n, 1/1.01), places=8)

    def test_threshold(self):
        for n in TOTALS:
            rr = detectable(n)
            self.assertAlmostEqual(power(n, rr), TARGET, places=7)
            self.assertLess(power(n, rr-1e-6), TARGET)

    def test_limits(self):
        self.assertEqual(power(3, 2), 0)
        for args in ((0, 1), (10, -1), (20, float("nan"))):
            with self.assertRaises(ValueError):
                power(*args)
        with self.assertRaises(ValueError):
            detectable(3)
