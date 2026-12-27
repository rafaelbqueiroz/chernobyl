import csv
import hashlib
import unittest
import numpy as np
import model as m


def table(name):
    return list(csv.reader((m.HERE / name).read_text().splitlines()))[1:]


class Validation(unittest.TestCase):
    def test_window_and_order(self):
        ids, n, p = m.data()
        self.assertEqual(n.shape, (21, 16, 36))
        self.assertTrue(np.all(p > 0))
        rows = table("../baseline.csv")
        self.assertEqual(
            [r[:4] for r in rows],
            [
                [f"{i:02}", str(y), *r[2:4]]
                for i in ids
                for y in range(1970, 1986)
                for r in rows[:36]
            ],
        )
        self.assertEqual(len({tuple(r[2:4]) for r in rows[:36]}), 36)

    def test_hidden_target(self):
        ids, n, p = m.data()
        e = p @ (n[:, :8].sum((0, 1)) / p[:, :8].sum((0, 1)))
        g = m.spatial_map(e, m.adjacency(ids))
        z = n.sum(2)[None] / e
        original = m.predict(z, e, g)
        for k in range(21):
            changed = z.copy()
            changed[:, k, 8:] += 100
            np.testing.assert_allclose(
                m.predict(changed, e, g)[:, :, k], original[:, :, k], atol=1e-11
            )

    def test_constant(self):
        e = np.ones((21, 16))
        g = m.spatial_map(e, m.adjacency(m.data()[0]))
        np.testing.assert_allclose(m.predict(e[None], e, g), 1)

    def test_decision(self):
        rows = [
            r[:2] + [float(x) if x else "" for x in r[2:]]
            for r in table("benchmark.csv")
        ]
        self.assertEqual(m.select(rows), "trend_did")
        for r in rows:
            if r[:2] == ["drift", "trend_did"]:
                r[6] = 0.076
        self.assertIsNone(m.select(rows))

    def test_report(self):
        slopes = table("slopes.csv")
        self.assertEqual(len(slopes), 21)
        self.assertEqual([int(r[0]) for r in slopes if float(r[-1]) < 0.05], [1, 5])
        self.assertEqual(len(table("placebos.csv")), 63)
        self.assertEqual(float(table("global_test.csv")[0][-1]), 0.0003)

    def test_environment_only(self):
        path = m.HERE / "environment/county.csv"
        self.assertEqual(
            hashlib.sha256(path.read_bytes()).hexdigest(),
            "9546e34520566ef11131fa760192e4a495812f0bbd7dbbd1ca351ca00efbb68f",
        )
        rows = table("environment/county.csv")
        self.assertEqual(len({r[0] for r in rows}), 21)
        self.assertTrue(all(len(r) == 3 and float(r[2]) > 0 for r in rows))
        check = dict(table("environment/check_2022.csv"))
        self.assertEqual(len(check), 21)
        for _, name, value in rows:
            self.assertAlmostEqual(float(value), float(check[name]), delta=0.005001)
