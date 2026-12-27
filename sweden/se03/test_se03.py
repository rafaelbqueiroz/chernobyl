import csv
import unittest
import numpy as np
from scipy.stats import poisson
import simulation as s


def read(name):
    return list(csv.DictReader((s.ROOT / name).read_text().splitlines()))


class Design(unittest.TestCase):
    def test_territory(self):
        rows = read("aligned.csv")
        self.assertEqual(len(rows), 21)
        changes = {
            r["county"]: int(r["aligned_population"]) - int(r["original_population"])
            for r in rows
        }
        self.assertEqual(
            {k: v for k, v in changes.items() if v}, {"03": 13088, "19": -13088}
        )
        self.assertEqual(sum(int(r["aligned_population"]) for r in rows), 8358139)
        for r in rows:
            if r["county"] in ["03", "19"]:
                self.assertEqual(r["lower_kbq_m2"], r["upper_kbq_m2"])

    def test_groups(self):
        byname = {
            r["name"]: float(r["cs137_aesd_kbq_m2"])
            for r in read("../se02/environment/check_2022.csv")
        }
        d = {
            int(r["county"]): byname[r["name"]]
            for r in read("../se02/environment/county.csv")
            if r["county"] not in ("03", "19")
        }
        self.assertEqual(s.HIGH, [k for k, v in d.items() if v >= 10])
        self.assertEqual(s.LOW, [k for k, v in d.items() if v < 3])

    def test_mask(self):
        y, e, a = s.inputs(8)
        self.assertEqual(y.shape, (16, 16))
        b = s.bayes_map(e, a, 8)
        p = s.predict(y[None], e, 8, b)
        y[: s.H, 8:] += 9999
        np.testing.assert_allclose(s.predict(y[None], e, 8, b), p)
        np.testing.assert_allclose(s.predict(e[None], e, 8, b)[0, 0], e[: s.H, 8:])

    def test_inversion(self):
        u = (np.arange(10000) + 0.5) / 10000
        th = s.thresholds(
            np.zeros((1, len(u))), np.array([4.3]), np.ones(len(u)) * 50, u
        )
        self.assertAlmostEqual((th <= 10).mean(), poisson.sf(4, 5), delta=0.0001)

    def test_clock(self):
        x, y, z = [s.clock(16, 48, c) for c in ["continue", "slow", "return"]]
        np.testing.assert_equal(x[:16], z[:16])
        self.assertTrue(x[-1] > y[-1] > x[15] > z[-1] > 0)

    def test_outputs(self):
        power = read("power.csv")
        self.assertEqual(len(power), 120)
        self.assertEqual(len(read("precision.csv")), 240)
        for r in power:
            self.assertFalse(r["window"] == "1986-1995" and r["lag"] == "10")
            p = [float(r["power" + str(g)]) for g in s.GRID]
            self.assertTrue(0 <= min(p) and max(p) <= 1 and sorted(p) == p)
            self.assertLessEqual(float(r["mde80_pct"]), float(r["mde90_pct"]))
        for m in s.METHODS:
            self.assertTrue(
                any(
                    float(r["family_fpr"]) > 0.075
                    for r in read("null.csv")
                    if r["method"] == m
                )
            )
